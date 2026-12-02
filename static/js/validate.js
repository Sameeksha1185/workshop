// Workshop Portal - mobile menu and simple form checks.
// The server checks everything again, this just gives quick feedback.

// ----- Mobile menu -----
var menuButton = document.getElementById('menu-btn');
var navLinks = document.getElementById('nav-links');
if (menuButton) {
    menuButton.addEventListener('click', function () {
        navLinks.classList.toggle('open');
    });
}

// ----- Helpers to show and clear error messages -----
function clearError(input) {
    var old = input.parentNode.querySelector('.js-error');
    if (old) { old.remove(); }
    input.classList.remove('input-error');
}

function showError(input, message) {
    clearError(input);
    var p = document.createElement('p');
    p.className = 'js-error';
    p.textContent = message;
    input.parentNode.appendChild(p);
    input.classList.add('input-error');
}

// Returns true when the field has a value, otherwise shows an error
function checkRequired(id, label) {
    var input = document.getElementById(id);
    if (!input) { return true; }
    clearError(input);
    if (input.value.trim() === '') {
        showError(input, label + ' is required.');
        return false;
    }
    return true;
}

// ----- Workshop form -----
var workshopForm = document.getElementById('workshop-form');
if (workshopForm) {
    workshopForm.addEventListener('submit', function (event) {
        var ok = true;

        // 1. required fields
        ok = checkRequired('id_title', 'Title') && ok;
        ok = checkRequired('id_speaker_name', 'Speaker name') && ok;
        ok = checkRequired('id_speaker_email', 'Speaker email') && ok;
        ok = checkRequired('id_session_date', 'Start date') && ok;
        ok = checkRequired('id_end_date', 'End date') && ok;
        ok = checkRequired('id_venue', 'Venue') && ok;
        ok = checkRequired('id_seat_limit', 'Seat limit') && ok;
        ok = checkRequired('id_description', 'Description') && ok;

        // 2. email format
        var email = document.getElementById('id_speaker_email');
        if (email.value.trim() !== '' && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email.value)) {
            showError(email, 'Enter a valid email address.');
            ok = false;
        }

        // 3. seat limit must be positive
        var seats = document.getElementById('id_seat_limit');
        if (seats.value !== '' && Number(seats.value) < 1) {
            showError(seats, 'Seat limit must be at least 1.');
            ok = false;
        }

        // 4. date rules
        var start = document.getElementById('id_session_date');
        var end = document.getElementById('id_end_date');
        if (start.value !== '' && end.value !== '') {
            var startTime = new Date(start.value);
            var endTime = new Date(end.value);
            var hours = (endTime - startTime) / (1000 * 60 * 60);
            if (endTime <= startTime) {
                showError(end, 'End time must be after the start time.');
                ok = false;
            } else if (hours > 8) {
                showError(end, 'A workshop can be at most 8 hours long.');
                ok = false;
            }
            if (workshopForm.dataset.new === 'yes' && startTime < new Date()) {
                showError(start, 'The session date cannot be in the past.');
                ok = false;
            }
        }

        if (!ok) { event.preventDefault(); }   // stop the form from being sent
    });
}

// ----- Image upload check (runs when a file is chosen) -----
var fileInputs = document.querySelectorAll('input[type="file"]');
fileInputs.forEach(function (input) {
    input.addEventListener('change', function () {
        clearError(input);
        var file = input.files[0];
        if (!file) { return; }

        var name = file.name.toLowerCase();
        var allowed = ['.jpg', '.jpeg', '.png', '.webp'];
        var okType = allowed.some(function (ext) { return name.endsWith(ext); });

        if (!okType) {
            showError(input, 'Only JPG, PNG or WEBP images are allowed.');
            input.value = '';
        } else if (file.size > 2 * 1024 * 1024) {
            showError(input, 'Image is too large. Maximum size is 2 MB.');
            input.value = '';
        }
    });
});
