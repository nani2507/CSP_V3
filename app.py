from flask import Flask, render_template, request
import os
import json

from pathlib import Path
import shutil

from datetime import datetime

from flask import redirect, url_for

from ai_generator import (
    generate_complaint,
    translate_to_english,
    generate_subject,
    english_to_telugu,
    translate_subject,
)

from speech import speech_to_text

from flask import send_file
from flask import send_from_directory

from pdf_generator import (
    generate_telugu_pdf,
    generate_english_pdf
)

from database import (
    init_db,
    save_complaint,
    get_complaints,
    get_complaint_by_id,
    update_audio_path,
    get_statistics
)

app = Flask(__name__)

init_db()

UPLOAD_FOLDER = "audio"

latest_english = ""


def load_station():

    if not os.path.exists("station_config.json"):

        return {

            "station_name": "Police Station",

            "place": "Place",

            "district": "District",

            "station_name_telugu": "పోలీస్ స్టేషన్",

            "place_telugu": "ప్రదేశం",

            "district_telugu": "జిల్లా"
        }

    with open(
        "station_config.json",
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


@app.route("/")
def dashboard():

    complaints = get_complaints()

    total_cases, today_cases, month_cases = get_statistics()

    return render_template(
        "dashboard.html",
        complaints=complaints,
        total_cases=total_cases,
        today_cases=today_cases,
        month_cases=month_cases
    )


@app.route("/record")
def record():

    return render_template(
        "record.html"
    )


@app.route("/settings")
def settings():

    station = load_station()

    return render_template(
        "settings.html",
        station=station
    )


@app.route("/save_settings", methods=["POST"])
def save_settings():

    station_name = request.form["station_name"]

    place = request.form["place"]

    district = request.form["district"]

    station_name_telugu = english_to_telugu(
        station_name
    )

    place_telugu = english_to_telugu(
        place
    )

    district_telugu = english_to_telugu(
        district
    )

    data = {

        "station_name": station_name,

        "place": place,

        "district": district,

        "station_name_telugu":
        station_name_telugu,

        "place_telugu":
        place_telugu,

        "district_telugu":
        district_telugu
    }

    with open(
        "station_config.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            ensure_ascii=False,
            indent=4
        )

    return redirect(url_for("dashboard"))


@app.route("/process", methods=["POST"])
def process():

    global latest_english

    complainant_name = request.form["complainant_name"]

    phone_number = request.form["phone_number"]

    complainant_name_telugu = english_to_telugu(
        complainant_name
    )

    if "audio" in request.files and request.files["audio"].filename != "":

        audio = request.files["audio"]

    else:

        audio = request.files["recorded_audio"]


    filename = audio.filename

    if filename == "":

        filename = "recorded.webm"


    path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    audio.save(path)

    registered_on = datetime.now().strftime(
    "%d-%m-%Y %I:%M %p"
    )

    try:

        text = speech_to_text(path)

        # print("\n===== RAW WHISPER TRANSCRIPTION =====")
        # print(text)
        # print("=====================================\n")

        complaint = generate_complaint(
            text,
            complainant_name_telugu
        )
        english = translate_to_english(
            complaint,
            complainant_name
        )

        # print("ENGLISH OUTPUT:", repr(english))

        latest_english = english
        subject = generate_subject(complaint)


    except Exception as e:

        # print(e)

        return render_template(

            "error.html",

        message="Unable to process the audio. Please upload a valid audio file or record again."

        )

    complaint_id = save_complaint(

        registered_on,

        complainant_name,

        complainant_name_telugu,

        phone_number,

        subject,

        filename,

        complaint,

        english
    )

    latest_id = complaint_id

    # -----------------------------
    # Create Case Record Folder
    # -----------------------------

    today = datetime.now()

    year = today.strftime("%Y")

    month = today.strftime("%B")      # June, July, August...

    date = today.strftime("%d-%m-%Y")

    case_folder_name = (
        f"C{complaint_id:03d}_"
        f"{complainant_name.replace(' ', '_')}_"
        f"{date}"
    )

    case_folder = Path(
        "case_records",
        year,
        month,
        case_folder_name
    )

    case_folder.mkdir(
        parents=True,
        exist_ok=True
    )
    extension = os.path.splitext(filename)[1]

    audio_name = f"Complaint_Audio{extension}"

    audio_destination = case_folder / audio_name

    shutil.copy2(
        path,
        str(audio_destination)
    )

    update_audio_path(
        complaint_id,
        str(audio_destination).replace("\\", "/")
    )

    # # ----------------------------------
    # # Move Audio into Case Folder
    # # ----------------------------------

    # extension = os.path.splitext(filename)[1]

    # new_audio_name = f"Original_Audio{extension}"

    # new_audio_path = case_folder / new_audio_name

    # shutil.copy2(
    #     path,
    #     str(new_audio_path)
    # )
    
    os.makedirs("generated", exist_ok=True)

    telugu_pdf = case_folder / "Complaint_Telugu.pdf"

    generate_telugu_pdf(
        str(telugu_pdf),
        complaint_id
    )

    english_pdf = case_folder / "Complaint_English.pdf"
    
    generate_english_pdf(
        str(english_pdf),
        complaint_id
    )



    station = load_station()

    # if os.path.exists(path):
    #     os.remove(path)
        
    return render_template(

        "result.html",

        complaint_id=latest_id,

        speech=text,

        complaint=complaint,

        subject=subject,

        complainant_name=complainant_name_telugu,

        phone_number=phone_number,

        station_name=station["station_name"],

        place=station["place"],

        district=station["district"],

        station_name_telugu=station["station_name_telugu"],

        place_telugu=station["place_telugu"],

        district_telugu=station["district_telugu"],

        current_date=datetime.now().strftime(
            "%d-%m-%Y"
        ),
        case_name=case_folder_name
    )

@app.route("/english")
def english_page():

    return render_template(
        "english.html",
        english=latest_english
    )

@app.route("/view_telugu/<int:complaint_id>")
def view_telugu(complaint_id):

    complaint = get_complaint_by_id(
        complaint_id
    )

    station = load_station()

    # Create Case Name
    date = datetime.strptime(
        complaint[1],
        "%d-%m-%Y %I:%M %p"
    ).strftime("%d-%m-%Y")

    case_name = (
        f"C{complaint[0]:03d}_"
        f"{complaint[2].replace(' ', '_')}_"
        f"{date}"
    )

    return render_template(

        "result.html",

        complaint=complaint[7],

        subject=complaint[5],

        complainant_name=complaint[3],

        phone_number=complaint[4],

        station_name=station["station_name"],

        place=station["place"],

        district=station["district"],

        station_name_telugu=station["station_name_telugu"],

        place_telugu=station["place_telugu"],

        district_telugu=station["district_telugu"],

        current_date=datetime.now().strftime("%d-%m-%Y"),

        complaint_id=complaint_id,

        case_name=case_name
    )

@app.route("/view_english/<int:complaint_id>")
def view_english(complaint_id):

    complaint = get_complaint_by_id(
        complaint_id
    )

    station = load_station()

    # Create Case Name
    date = datetime.strptime(
        complaint[1],
        "%d-%m-%Y %I:%M %p"
    ).strftime("%d-%m-%Y")

    case_name = (
        f"C{complaint[0]:03d}_"
        f"{complaint[2].replace(' ', '_')}_"
        f"{date}"
    )

    return render_template(

        "english.html",

        english=complaint[8],

        subject=translate_subject(
            complaint[5]
        ),

        complainant_name=complaint[2],

        phone_number=complaint[4],

        current_date=datetime.now().strftime(
            "%d-%m-%Y"
        ),

        station_name=station["station_name"],

        place=station["place"],

        district=station["district"],

        case_name=case_name
    )

from pathlib import Path
from flask import send_file

@app.route("/case_audio/<path:filepath>")
def serve_case_audio(filepath):

    filepath = Path(filepath)

    return send_file(filepath)

if __name__ == "__main__":

    app.run(debug=False)