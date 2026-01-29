document.addEventListener("DOMContentLoaded", (event) => {
    let create_machine_form = document.querySelector('form[action="/create-machine"]');
    let create_machine_button = document.querySelector('#create');
    let aForm = false;

    console.log(event, "We are ready to add a new machine!");
    create_machine_button.addEventListener("click", (event) => {
       aForm = true;
       console.log("Create machine");
       create_machine_form.style.display = 'block';
       event.target.style.display = 'none';
    });

    create_machine_form.addEventListener("submit", (event) => {
       event.preventDefault();
        const data = Object.fromEntries(new FormData(event.target).entries());
        fetch('/machines', {
            method: "POST",
            body: JSON.stringify(data),
            headers: {'Content-Type': 'application/json'}
        }).then((response) => {
            if(response.status === 418) {
                alert("machine name is already in use!");
            }
        });
    });

    document.addEventListener("keydown", (event) => {
        if(event.key === "Escape" && aForm === true) {
            create_machine_form.style.display = 'none';
            create_machine_button.style.display = 'block';
            aForm = false;
        }
    })
})