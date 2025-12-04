from js import document
from pyscript import display

club_data = { # dictionary with the information about all clubs | each key is a club name | the value is another dictionary containing the details
    "Social Science Club": {
        "Description": "Discuss, debate, and explore the most pressing social issues prevalent today.",
        "Meeting Time": "Every Tuesday and Thursday, 3:00 - 4:00 PM",
        "Location": "Room 409",
        "Advisor": "Mr. Roberto Lim",
        "Members": "21"
    },
    "Communication Arts Club": {
        "Description": "Document school events and show off your school pride!",
        "Meeting Time": "Every Wednesday and Friday, 3:00 - 4:00 PM",
        "Location": "Room 409",
        "Advisor": "Ms. Yannis Fernandez",
        "Members": "23"
    },
    "Science Club": {
        "Description": "Explore what makes our very own world through scientific understanding.",
        "Meeting Time": "Every Tuesday and Friday, 3:00 PM - 5:00 PM; 2:00 PM - 3;00 PM",
        "Location": "Room 308",
        "Advisor": "Ms. Jameelyn Maramag",
        "Members": "18"
    },
    "Marching Band": {
        "Description": "Show off your musical talents alongside the OBMC Marching Band!",
        "Meeting Time": "Every Monday to Wednesday, 3:00 PM - 4:30 PM",
        "Location": "Band Room",
        "Advisor": "Mr. Emilio Alumno",
        "Members": "42"
    },
    "Glee Club": {
        "Description": "Learn to perform and sing along with the OBMC Glee Club! No experience needed.",
        "Meeting Time": "Every Monday and Friday, 3:00 PM - 4:30 PM",
        "Location": "High School Music Room",
        "Advisor": "Mr. Denver Martin",
        "Members": "28"
    },
    "COCC": {
        "Description": "Cadet Officers Candidate Course; trains students in discipline, leadership, and military drills.",
        "Meeting Time": "Every Wednesday, 2:30 PM - 4:30 PM",
        "Location": "Quadrangle, 4th Floor, or Teatro Preciosa",
        "Advisor": "SSgt Jemima David, PA (Res)",
        "Members": "24"
    }
}

def show_club_info(*args, **kwargs):# main function that runs when the user clicks the button | reads the selected club, pulls data from club_data, displays it on the page

    document.getElementById("club_output").innerHTML = "" # clears previous output each time the button is clicked

    club_select = document.getElementById("club_selector") # gets the value from the dropdown
    selected_club_name = club_select.value

    if selected_club_name and selected_club_name != "Select a club": # checks if a club was selected

        info = club_data.get(selected_club_name) # retrieves the dictionary of info for selected club

        # builds HTML block that shows on the web page and uses f-strings to put the correct club information
        output_html = f"""
        <div class="card p-3" style="border: 2px solid #007bff;"> 
            <h4 class="text-center" style="color: #007bff;">{selected_club_name}</h4>
            <hr>
            <p><strong>Description:</strong> {info['Description']}</p>
            <p><strong>Meeting Time:</strong> {info['Meeting Time']}</p>
            <p><strong>Location:</strong> {info['Location']}</p>
            <p><strong>Advisor:</strong> {info['Advisor']}</p>
            <p><strong>Number of Members:</strong> {info['Members']}</p>
        </div>
        """
        display(output_html, target="club_output") # displays club info inside id="club_output".

    else:
        display( # nothing selected = error message
            "<p class='text-danger text-center'>⚠️ Please select a club before clicking the button.</p>",
            target="club_output"
        )
