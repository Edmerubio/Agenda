document.addEventListener('DOMContentLoaded', function() {
    const calendarEl = document.getElementById('calendario-visual');
    const dataElement = document.getElementById('data-citas');
    let diasConCitas = JSON.parse(dataElement.textContent || '[]');

    const eventos = diasConCitas.map(fecha => ({
        start: fecha,
        display: 'background',
        color: '#4ade80'
    }));

    const calendar = new FullCalendar.Calendar(calendarEl, {
        initialView: 'dayGridMonth',
        locale: 'es',
        firstDay: 1,
        height: 'auto', // ESTO HACE QUE NO SE ENCIME EN EL TEXTO
        headerToolbar: {
            left: 'prev,next',
            center: 'title',
            right: 'today'
        },
        events: eventos,
        dateClick: function(info) {
            window.location.href = `?fecha=${info.dateStr}`;
        }
    });

    calendar.render();
});