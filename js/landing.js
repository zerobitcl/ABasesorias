(function () {
  var matter = document.body.getAttribute("data-matter") || "una asesoría legal";
  var msg = "Hola, deseo reservar una asesoría por " + matter + " en Copiapó.\n\n" +
    "Entiendo que, por responsabilidad ética profesional, no se resuelven dudas por chat ni por llamada telefónica. " +
    "La asesoría legal tiene un costo asociado, el cual dependerá de la materia.\n\n" +
    "Solicito coordinar mi atención.";
  var link = "https://wa.me/56950353026?text=" + encodeURIComponent(msg);
  document.querySelectorAll(".js-wa").forEach(function (el) { el.href = link; });

  var year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());

  var toggle = document.getElementById("nav-toggle");
  var nav = document.getElementById("nav-menu");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  var box = document.getElementById("accept-terms");
  var btn = document.getElementById("btn-wa-reserva");
  var field = document.querySelector(".checkbox-field");
  if (!box || !btn) return;
  box.addEventListener("change", function () {
    var on = box.checked;
    btn.classList.toggle("is-disabled", !on);
    btn.classList.toggle("is-ready", on);
    btn.setAttribute("aria-disabled", on ? "false" : "true");
    if (on) btn.removeAttribute("tabindex");
    else btn.setAttribute("tabindex", "-1");
    if (field) field.classList.remove("has-error");
  });
  btn.addEventListener("click", function (e) {
    if (box.checked) return;
    e.preventDefault();
    if (!field) return;
    field.classList.remove("has-error");
    void field.offsetWidth;
    field.classList.add("has-error");
  });
})();
