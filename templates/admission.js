class AAForm extends HTMLElement {
  constructor() {
      super();
  }

  connectedCallback() {
      fetch("/admission")
          .then(response => response.text())
          .then(html => {
              // Create a wrapper div to hold the loaded HTML
              const wrapper = document.createElement("div");
              wrapper.innerHTML = html;

              // Generate a unique ID for each form
              const uniqueId = "admissionForm-" + Math.random().toString(36).substr(2, 9);
              const form = wrapper.querySelector("form");

              if (form) {
                  form.id = uniqueId; // Assign unique ID to each form
              }

              // Inject the modified form into this instance of <aa-form>
              this.appendChild(wrapper);

              // Attach event listeners for the specific form
              this.setupForm(uniqueId);
          })
          .catch(error => console.error("Error loading form:", error));
  }

  setupForm(formId) {
      const form = document.getElementById(formId);
      if (!form) return;

      // Handle form submission via AJAX
      form.addEventListener("submit", function (e) {
          e.preventDefault();
          const formData = new FormData(form);

          fetch("https://api.web3forms.com/submit", {
              method: "POST",
              body: formData,
          })
          .then(response => response.json())
          .then(data => {
              form.querySelectorAll("input, textarea, select, button").forEach(el => {
                  el.disabled = true;
              });
              const submitBtn = form.querySelector("button[type='submit']");
              if (submitBtn) {
                  submitBtn.textContent = "Submitted";
                  submitBtn.style.backgroundColor = "gray";
              }
          })
          .catch(error => console.error("Error:", error));
      });

      // Fix the Course dropdown issue
      this.setupDropdown(form);
  }

  setupDropdown(form) {
      const courseSelect = form.querySelector("#course");
      const programsSelect = form.querySelector("#programs");
      const programsContainer = form.querySelector("#programs-container");

      if (!courseSelect || !programsSelect || !programsContainer) return;

      courseSelect.addEventListener("change", function () {
          const course = this.value;
          programsSelect.innerHTML = '<option value="">--Select Program--</option>';

          if (!course || course === "phd") {
              programsContainer.style.display = "none";
              return;
          }

          programsContainer.style.display = "block";

          let options = [];

          if (course === 'btech') {
              options = [
                {value: 'Civil Engineering', text: 'Civil Engineering'},
                {value: 'Computer Science & Engineering', text: 'Computer Science & Engineering'},
                {value: 'Computer Science & Engineering (Artificial Intelligence)', text: 'Computer Science & Engineering (Artificial Intelligence)'},
                {value: 'Computer Science and Engineering (Data Science)', text: 'Computer Science and Engineering (Data Science)'},
                {value: 'Electronics & Biomedical Engineering', text: 'Electronics & Biomedical Engineering'},
                {value: 'Electronics & Communication Engineering', text: 'Electronics & Communication Engineering'},
                {value: 'Electrical & Electronics Engineering', text: 'Electrical & Electronics Engineering'},
                {value: 'Mechanical Engineering', text: 'Mechanical Engineering'},
                {value: 'Robotics and Automation', text: 'Robotics and Automation'}
              ];
            } else if (course === 'mtech') {
              options = [
                {value: 'M Tech in Computer Science and Engineering', text: 'M Tech in Computer Science and Engineering'},
                {value: 'M Tech in Power Electronics and Power Systems', text: 'M Tech in Power Electronics and Power Systems'},
                {value: 'M Tech in VLSI and Embedded Systems', text: 'M Tech in VLSI and Embedded Systems'},
                {value: 'M Tech in Communication Engineering', text: 'M Tech in Communication Engineering'}
              ];
            } else if (course === 'mba') {
              options = [
                {value: 'Finance', text: 'Finance'},
                {value: 'Human Resource Management', text: 'Human Resource Management'},
                {value: 'Marketing', text: 'Marketing'},
                {value: 'Operations', text: 'Operations'}
              ];
            } else if (course === 'mca') {
              options = [
                {value: 'Master of Computer Application (2 years)', text: 'Master of Computer Application (2 years)'}
              ];
            }

          options.forEach(opt => {
              const option = document.createElement("option");
              option.value = opt.value;
              option.textContent = opt.text;
              programsSelect.appendChild(option);
          });
      });
  }
}

customElements.define("aa-form", AAForm);
