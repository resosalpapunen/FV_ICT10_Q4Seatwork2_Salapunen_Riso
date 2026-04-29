from pyscript import document

CONSTANT_CLASSMATES = [
    {"name": "Jake Andes", "grade": "Grade 10 - Topaz", "subject": "Mathematics"},
    {"name": "Fil Ayala", "grade": "Grade 10 - Topaz", "subject": "P.E."},
    {"name": "Kurt Tenorio", "grade": "Grade 10 - Topaz", "subject": "English"},
    {"name": "Mike Jared DeJesus", "grade": "Grade 10 - Topaz", "subject": "History"},
    {"name": "Alexander Tacan", "grade": "Grade 10 - Topaz", "subject": "Science"},
] # constant classmates list

added_classmates = []


def get_form_input(): # function to retrieve and clean form input values
    """Retrieve and clean form input values."""
    return {
        "name": document.getElementById("name").value.strip(),
        "grade": document.getElementById("grade").value.strip(),
        "subject": document.getElementById("subject").value.strip(),
    }

 
def is_valid_input(classmate_data): # function to check if all required fields are filled
    """Check if all required fields are filled."""
    return all(classmate_data.values())


def clear_form_fields(): 
    """Clear all form input fields."""
    for field_id in ["name", "grade", "subject"]:
        document.getElementById(field_id).value = ""


def update_output_message(message): # function to update the output message display
    """Update the output message display."""
    document.getElementById("output").innerHTML = message


def generate_classmate_html(classmates): # function to generate HTML for displaying classmates list
    """Generate HTML for displaying classmates list."""
    html = "<h3>Classmates List:</h3>"
    html += "<div style='text-align:left; display:inline-block;'>"
    
    for classmate in classmates:
        html += (
            f"<p>Hi! I'm {classmate['name']} from "
            f"{classmate['grade']}, and my favorite subject is "
            f"{classmate['subject']}.</p>"
        )
    
    html += "</div>"
    return html


def show_classmates(event): # function to display all classmates (constant and added) in the list   
    """Display all classmates (constant and added) in the list."""
    all_classmates = CONSTANT_CLASSMATES + added_classmates
    html = generate_classmate_html(all_classmates)
    document.getElementById("classmate-list").innerHTML = html


def add_classmate(event): # function to handle adding a new classmate from form input
    """Handle adding a new classmate from form input."""
    classmate_data = get_form_input()
    
    if is_valid_input(classmate_data):
        added_classmates.append(classmate_data)
        update_output_message(f"Successfully added {classmate_data['name']} to the list! 😁")
        clear_form_fields()
        show_classmates(None)
    else:
        update_output_message("Please fill in all fields.")