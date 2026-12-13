(function () {
  "use strict";

  const STORAGE_SETTINGS = "ab_cotizador_settings_v1";
  const STORAGE_DRAFTS = "ab_cotizador_drafts_v1";
  const STORAGE_FOLIO = "ab_cotizador_folio_seq_v1";
  const SESSION_UNLOCK = "ab_cotizador_unlocked_v1";

  const PARTNERS = {
    marcelo: {
      name: "Marcelo Arévalo Inarejo",
      role: "Abogado · Socio Fundador"
    },
    constanza: {
      name: "Constanza Bolados Thomas",
      role: "Gestión de Causas · Socia Fundadora"
    },
    ambos: {
      name: "Marcelo Arévalo Inarejo & Constanza Bolados Thomas",
      role: "Socios Fundadores · Dirección Jurídica y Gestión"
    }
  };

  // Valores base en UF referenciales (100% editables al agregar)
  const CATALOG = [
    { group: "Asesoría Inicial", title: "Asesoría Jurídica Estratégica y Revisión de Antecedentes", desc: "Reunión presencial en oficina o videollamada, análisis de documentos, viabilidad jurídica y diseño de hoja de ruta.", uf: 2.5 },
    { group: "Derecho Penal", title: "Defensa Penal en Juzgado de Garantía (Etapa de Investigación)", desc: "Patrocinio y poder, revisión de carpeta investigativa, audiencias de formalización, medidas cautelares y salidas alternativas.", uf: 35 },
    { group: "Derecho Penal", title: "Representación en Procedimiento Simplificado o Abreviado", desc: "Preparación de defensa técnica, negociación con Fiscalía y comparecencia en audiencia de resolución.", uf: 25 },
    { group: "Derecho Penal", title: "Defensa o Querella en Juicio Oral (TOP)", desc: "Preparación de prueba, audiencia de preparación de juicio oral (APJO) y litigación completa ante Tribunal de Juicio Oral en lo Penal.", uf: 65 },
    { group: "Derecho Penal", title: "Redacción, Interposición y Tramitación de Querella Criminal", desc: "Estudio penal, redacción de querella, control de admisibilidad y solicitud de diligencias ante el Ministerio Público.", uf: 30 },
    { group: "Derecho Penal", title: "Recurso de Apelación o Nulidad ante Corte de Apelaciones", desc: "Estudio de sentencia o resolución, redacción de recurso fundado y alegato ante la Iltma. Corte de Apelaciones de Copiapó.", uf: 28 },
    { group: "Derecho de Familia", title: "Divorcio de Mutuo Acuerdo (con acuerdo completo y suficiente)", desc: "Redacción de acuerdo regulador, patrocinio, ingreso ante Juzgado de Familia y comparecencia en audiencia.", uf: 18 },
    { group: "Derecho de Familia", title: "Divorcio Unilateral / Compensación Económica", desc: "Demanda o defensa en divorcio unilateral, preparación probatoria de cese de convivencia y discusión de compensación económica.", uf: 32 },
    { group: "Derecho de Familia", title: "Demanda, Aumento, Rebaja o Cese de Pensión de Alimentos", desc: "Representación integral ante Juzgado de Familia, solicitud de alimentos provisorios, audiencia preparatoria y de juicio.", uf: 22 },
    { group: "Derecho de Familia", title: "Cobro de Pensión de Alimentos y Apremios", desc: "Liquidación de deuda, solicitud de retención, inscripción en Registro Nacional de Deudores y apremios legales.", uf: 15 },
    { group: "Derecho de Familia", title: "Cuidado Personal y Relación Directa y Regular (Visitas)", desc: "Tramitación judicial completa ante Juzgado de Familia en resguardo del interés superior del niño, niña o adolescente.", uf: 26 },
    { group: "Derecho de Familia", title: "Causa VIF o Medida de Protección Urgente", desc: "Solicitud o defensa en medidas cautelares urgentes y representación en audiencias ante Juzgado de Familia.", uf: 24 },
    { group: "Civil, Laboral y Sucesorio", title: "Juicio Civil Ordinario o de Indemnización de Perjuicios", desc: "Estudio de antecedentes, redacción de demanda o contestación y tramitación de primera instancia ante Juzgado Civil.", uf: 40 },
    { group: "Civil, Laboral y Sucesorio", title: "Juicio Ejecutivo / Cobranza Judicial o Defensa de Tercerías", desc: "Tramitación ejecutiva, oposición de excepciones, embargos y gestión de cumplimiento.", uf: 24 },
    { group: "Civil, Laboral y Sucesorio", title: "Demanda o Defensa Laboral (Despido Injustificado / Tutela)", desc: "Comparecencia administrativa y litigación completa en Juzgado de Letras del Trabajo.", uf: 28 },
    { group: "Civil, Laboral y Sucesorio", title: "Posesión Efectiva / Partición de Herencia", desc: "Estudio de títulos y herederos, tramitación administrativa o judicial y planificación sucesoria.", uf: 25 },
    { group: "Civil, Laboral y Sucesorio", title: "Redacción o Revisión de Contrato / Escritura Pública", desc: "Análisis de riesgos, redacción técnica a medida y coordinación notarial.", uf: 10 }
  ];

  const DEFAULT_SETTINGS = {
    bankHolder: "Arévalo & Bolados Asesorías Legales Limitada",
    bankRut: "Por configurar en Ajustes",
    bankName: "Por configurar",
    bankType: "Cuenta Corriente",
    bankNumber: "Por configurar",
    bankEmail: "contacto@abasesoriaslegales.cl",
    pinEnabled: true,
    pinCode: "2026"
  };

  let settings = loadSettings();
  let state = createDefaultState();

  function loadSettings() {
    try {
      const raw = localStorage.getItem(STORAGE_SETTINGS);
      return raw ? Object.assign({}, DEFAULT_SETTINGS, JSON.parse(raw)) : Object.assign({}, DEFAULT_SETTINGS);
    } catch (_) {
      return Object.assign({}, DEFAULT_SETTINGS);
    }
  }

  function saveSettings() {
    localStorage.setItem(STORAGE_SETTINGS, JSON.stringify(settings));
  }

  function nextFolio() {
    const year = new Date().getFullYear();
    const current = parseInt(localStorage.getItem(STORAGE_FOLIO) || "0", 10) + 1;
    localStorage.setItem(STORAGE_FOLIO, String(current));
    return `AB-${year}-${String(current).padStart(3, "0")}`;
  }

  function todayISO() {
    const d = new Date();
    const off = d.getTimezoneOffset();
    const local = new Date(d.getTime() - off * 60000);
    return local.toISOString().slice(0, 10);
  }

  function createDefaultState() {
    return {
      id: "draft_" + Date.now(),
      folio: `AB-${new Date().getFullYear()}-${String(parseInt(localStorage.getItem(STORAGE_FOLIO) || "0", 10) + 1).padStart(3, "0")}`,
      date: todayISO(),
      validity: 15,
      partner: "marcelo",
      clientName: "",
      clientRut: "",
      clientContact: "",
      caseArea: "Derecho Penal",
      caseCourt: "Juzgado de Garantía de Copiapó",
      caseRol: "",
      caseSummary: "Patrocinio, poder y representación jurídica estratégica en las etapas detalladas en la presente propuesta.",
      currencyMode: "UF_CLP",
      ufValue: 38500,
      ufDateLabel: "",
      taxMode: "exempt",
      discountPct: 0,
      items: [
        {
          title: "Asesoría Jurídica Estratégica y Estudio de Antecedentes",
          desc: "Análisis integral de antecedentes, estrategia procesal y preparación de defensa.",
          qty: 1,
          unit: 2.5
        },
        {
          title: "Patrocinio, Poder y Tramitación Judicial",
          desc: "Representación completa ante el tribunal competente en Copiapó durante la etapa contratada.",
          qty: 1,
          unit: 25
        }
      ],
      milestones: [
        { label: "Al aprobar la propuesta y otorgar patrocinio y poder", pct: 50 },
        { label: "Previo a audiencia de juicio o cierre de etapa", pct: 50 }
      ],
      clExpenses: true,
      clMeans: true,
      clConfidentiality: true,
      clBank: true,
      notes: ""
    };
  }

  // Helpers de formato
  function isUFPrimary(mode) {
    return mode === "UF_CLP" || mode === "UF_ONLY";
  }

  function fmtCLP(amount) {
    return "$" + Math.round(amount).toLocaleString("es-CL");
  }

  function fmtUF(amount) {
    const rounded = Math.round(amount * 100) / 100;
    const str = rounded.toLocaleString("es-CL", {
      minimumFractionDigits: Number.isInteger(rounded) ? 0 : 2,
      maximumFractionDigits: 2
    });
    return `${str} UF`;
  }

  function formatMoneyPair(primaryVal) {
    const ufVal = state.ufValue > 0 ? state.ufValue : 38500;
    switch (state.currencyMode) {
      case "UF_CLP":
        return { main: fmtUF(primaryVal), alt: `≈ ${fmtCLP(primaryVal * ufVal)}` };
      case "CLP_UF":
        return { main: fmtCLP(primaryVal), alt: `≈ ${fmtUF(primaryVal / ufVal)}` };
      case "UF_ONLY":
        return { main: fmtUF(primaryVal), alt: "" };
      case "CLP_ONLY":
        return { main: fmtCLP(primaryVal), alt: "" };
      default:
        return { main: fmtUF(primaryVal), alt: "" };
    }
  }

  function formatDateCL(iso) {
    if (!iso) return "—";
    const parts = iso.split("-");
    if (parts.length !== 3) return iso;
    return `${parts[2]}/${parts[1]}/${parts[0]}`;
  }

  function calcTotals() {
    const subtotal = state.items.reduce((acc, it) => acc + (Number(it.qty) || 0) * (Number(it.unit) || 0), 0);
    const discPct = Math.min(100, Math.max(0, Number(state.discountPct) || 0));
    const discount = subtotal * (discPct / 100);
    const net = Math.max(0, subtotal - discount);
    const iva = state.taxMode === "iva" ? net * 0.19 : 0;
    const total = net + iva;
    return { subtotal, discPct, discount, net, iva, total };
  }

  // Elementos DOM
  const $ = (id) => document.getElementById(id);

  function showToast(msg) {
    const t = $("toast");
    t.textContent = msg;
    t.hidden = false;
    clearTimeout(showToast._timer);
    showToast._timer = setTimeout(() => { t.hidden = true; }, 2800);
  }

  // PIN Gate
  function initPinGate() {
    const gate = $("pin-gate");
    const unlocked = sessionStorage.getItem(SESSION_UNLOCK) === "1";
    if (!settings.pinEnabled || unlocked) {
      gate.hidden = true;
      return;
    }
    gate.hidden = false;
    $("pin-input").focus();
  }

  $("pin-form").addEventListener("submit", (e) => {
    e.preventDefault();
    const val = $("pin-input").value.trim();
    if (val === String(settings.pinCode)) {
      sessionStorage.setItem(SESSION_UNLOCK, "1");
      $("pin-gate").hidden = true;
      $("pin-error").hidden = true;
      $("pin-input").value = "";
    } else {
      $("pin-error").hidden = false;
      $("pin-input").select();
    }
  });

  // Poblar catálogo
  function buildCatalog() {
    const sel = $("catalog-select");
    sel.innerHTML = "";
    const groups = {};
    CATALOG.forEach((item, idx) => {
      if (!groups[item.group]) groups[item.group] = [];
      groups[item.group].push({ item, idx });
    });
    Object.keys(groups).forEach((g) => {
      const og = document.createElement("optgroup");
      og.label = g;
      groups[g].forEach(({ item, idx }) => {
        const opt = document.createElement("option");
        opt.value = String(idx);
        opt.textContent = `${item.title} (${item.uf} UF ref.)`;
        og.appendChild(opt);
      });
      sel.appendChild(og);
    });
  }

  // Sincronizar inputs del editor con el estado
  function syncEditorFromState() {
    $("doc-folio").value = state.folio;
    $("doc-date").value = state.date;
    $("doc-validity").value = state.validity;
    $("doc-partner").value = state.partner;
    $("client-name").value = state.clientName;
    $("client-rut").value = state.clientRut;
    $("client-contact").value = state.clientContact;
    $("case-area").value = state.caseArea;
    $("case-court").value = state.caseCourt;
    $("case-rol").value = state.caseRol;
    $("case-summary").value = state.caseSummary;
    $("currency-mode").value = state.currencyMode;
    $("uf-value").value = state.ufValue;
    $("tax-mode").value = state.taxMode;
    $("discount-pct").value = state.discountPct;
    $("cl-expenses").checked = state.clExpenses;
    $("cl-means").checked = state.clMeans;
    $("cl-confidentiality").checked = state.clConfidentiality;
    $("cl-bank").checked = state.clBank;
    $("doc-notes").value = state.notes;
    renderItemsEditor();
    renderMilestonesEditor();
    renderPreview();
  }

  function renderItemsEditor() {
    const wrap = $("items-list");
    wrap.innerHTML = "";
    const unitLabel = isUFPrimary(state.currencyMode) ? "UF" : "CLP";
    state.items.forEach((item, idx) => {
      const div = document.createElement("div");
      div.className = "item-editor";
      div.innerHTML = `
        <div class="item-editor-top">
          <input type="text" data-k="title" placeholder="Nombre de la etapa o servicio" />
          <button type="button" class="btn-icon" data-del="${idx}" title="Eliminar ítem">&times;</button>
        </div>
        <textarea rows="2" data-k="desc" placeholder="Alcance procesal o descripción breve"></textarea>
        <div class="item-editor-nums">
          <input type="number" data-k="qty" min="1" step="1" title="Cantidad" placeholder="Cant." />
          <input type="number" data-k="unit" min="0" step="${isUFPrimary(state.currencyMode) ? "0.5" : "10000"}" title="Valor unitario (${unitLabel})" placeholder="Valor (${unitLabel})" />
        </div>
      `;
      div.querySelector('[data-k="title"]').value = item.title;
      div.querySelector('[data-k="desc"]').value = item.desc;
      div.querySelector('[data-k="qty"]').value = item.qty;
      div.querySelector('[data-k="unit"]').value = item.unit;

      div.addEventListener("input", (e) => {
        const k = e.target.getAttribute("data-k");
        if (!k) return;
        state.items[idx][k] = (k === "qty" || k === "unit") ? parseFloat(e.target.value || "0") : e.target.value;
        renderPreview();
      });
      div.querySelector("[data-del]").addEventListener("click", () => {
        state.items.splice(idx, 1);
        renderItemsEditor();
        renderPreview();
      });
      wrap.appendChild(div);
    });
  }

  function renderMilestonesEditor() {
    const wrap = $("milestones-list");
    wrap.innerHTML = "";
    let sum = 0;
    state.milestones.forEach((m, idx) => {
      sum += Number(m.pct) || 0;
      const row = document.createElement("div");
      row.className = "milestone-row";
      row.innerHTML = `
        <input type="text" data-mk="label" placeholder="Descripción del hito" />
        <input type="number" data-mk="pct" min="0" max="100" step="1" title="Porcentaje" />
        <button type="button" class="btn-icon" data-mdel="${idx}" title="Quitar hito">&times;</button>
      `;
      row.querySelector('[data-mk="label"]').value = m.label;
      row.querySelector('[data-mk="pct"]').value = m.pct;
      row.addEventListener("input", (e) => {
        const k = e.target.getAttribute("data-mk");
        if (!k) return;
        state.milestones[idx][k] = k === "pct" ? parseFloat(e.target.value || "0") : e.target.value;
        updateMilestoneSum();
        renderPreview();
      });
      row.querySelector("[data-mdel]").addEventListener("click", () => {
        state.milestones.splice(idx, 1);
        renderMilestonesEditor();
        renderPreview();
      });
      wrap.appendChild(row);
    });
    updateMilestoneSum();
  }

  function updateMilestoneSum() {
    const sum = Math.round(state.milestones.reduce((a, b) => a + (Number(b.pct) || 0), 0) * 10) / 10;
    const el = $("milestone-sum");
    el.textContent = `Suma: ${sum}%`;
    el.classList.toggle("is-warn", sum !== 100 && state.milestones.length > 0);
  }

  // Render vista previa Carta
  function renderPreview() {
    $("pv-folio").textContent = state.folio || "Sin folio";
    $("pv-date").textContent = formatDateCL(state.date);
    $("pv-validity").textContent = `${state.validity || 15} días corridos`;

    $("pv-client-name").textContent = state.clientName.trim() || "Cliente por definir";
    $("pv-client-rut").textContent = state.clientRut.trim() ? `RUT: ${state.clientRut.trim()}` : "";
    $("pv-client-contact").textContent = state.clientContact.trim();

    $("pv-case-area").textContent = state.caseArea;
    $("pv-case-court").textContent = state.caseCourt.trim();
    $("pv-case-rol").textContent = state.caseRol.trim() ? `Referencia: ${state.caseRol.trim()}` : "";

    const hasSummary = state.caseSummary.trim().length > 0;
    $("pv-summary-wrap").hidden = !hasSummary;
    $("pv-case-summary").textContent = state.caseSummary.trim();

    // Tabla de ítems
    const tbody = $("pv-items-body");
    tbody.innerHTML = "";
    if (state.items.length === 0) {
      const tr = document.createElement("tr");
      tr.innerHTML = `<td colspan="4" style="text-align:center;color:#64748B;padding:18px;">Agregue al menos una etapa o servicio jurídico.</td>`;
      tbody.appendChild(tr);
    } else {
      state.items.forEach((it) => {
        const sub = (Number(it.qty) || 0) * (Number(it.unit) || 0);
        const uFmt = formatMoneyPair(Number(it.unit) || 0);
        const sFmt = formatMoneyPair(sub);
        const tr = document.createElement("tr");
        const tdDesc = document.createElement("td");
        tdDesc.className = "col-desc";
        const spanT = document.createElement("span");
        spanT.className = "item-title-pv";
        spanT.textContent = it.title || "Etapa jurídica";
        tdDesc.appendChild(spanT);
        if (it.desc && it.desc.trim()) {
          const spanD = document.createElement("span");
          spanD.className = "item-desc-pv";
          spanD.textContent = it.desc.trim();
          tdDesc.appendChild(spanD);
        }

        const tdQty = document.createElement("td");
        tdQty.className = "col-qty";
        tdQty.textContent = String(it.qty || 1);

        const tdUnit = document.createElement("td");
        tdUnit.className = "col-unit";
        tdUnit.textContent = uFmt.main;

        const tdSub = document.createElement("td");
        tdSub.className = "col-sub";
        tdSub.innerHTML = `<strong>${sFmt.main}</strong>${sFmt.alt ? `<span class="sub-alt">${sFmt.alt}</span>` : ""}`;

        tr.append(tdDesc, tdQty, tdUnit, tdSub);
        tbody.appendChild(tr);
      });
    }

    // Totales
    const totals = calcTotals();
    const subFmt = formatMoneyPair(totals.subtotal);
    const totFmt = formatMoneyPair(totals.total);

    $("pv-subtotal").textContent = subFmt.main;
    $("pv-discount-row").hidden = totals.discPct <= 0;
    if (totals.discPct > 0) {
      $("pv-discount-label").textContent = `Descuento (${totals.discPct}%)`;
      $("pv-discount-val").textContent = `− ${formatMoneyPair(totals.discount).main}`;
    }

    $("pv-iva-row").hidden = state.taxMode !== "iva";
    if (state.taxMode === "iva") {
      $("pv-iva-val").textContent = formatMoneyPair(totals.iva).main;
    }

    $("pv-total-main").textContent = totFmt.main;
    $("pv-total-alt").textContent = totFmt.alt;

    if (state.currencyMode !== "CLP_ONLY") {
      const ufRef = `Valor UF referencial: ${fmtCLP(state.ufValue)}${state.ufDateLabel ? ` (${state.ufDateLabel})` : ""}. Los pagos pactados en UF se liquidarán según el valor oficial de la UF al día del pago efectivo.`;
      $("pv-uf-note").textContent = ufRef;
    } else {
      $("pv-uf-note").textContent = "Valores expresados en Pesos Chilenos (CLP).";
    }
    $("pv-tax-note").textContent = state.taxMode === "iva"
      ? "Valores afectos a Impuesto al Valor Agregado (IVA 19%)."
      : "Honorarios profesionales exentos de IVA conforme a la normativa tributaria vigente.";

    // Hitos de pago
    const mWrap = $("pv-milestones-wrap");
    const mBody = $("pv-milestones-body");
    mBody.innerHTML = "";
    mWrap.hidden = state.milestones.length === 0;
    state.milestones.forEach((m) => {
      const amt = totals.total * ((Number(m.pct) || 0) / 100);
      const amtFmt = formatMoneyPair(amt);
      const tr = document.createElement("tr");
      const td1 = document.createElement("td");
      td1.textContent = m.label || "Hito de pago";
      const td2 = document.createElement("td");
      td2.className = "num";
      td2.textContent = `${m.pct || 0}%`;
      const td3 = document.createElement("td");
      td3.className = "num";
      td3.innerHTML = `<strong>${amtFmt.main}</strong>${amtFmt.alt ? ` <span style="color:#5A677A;font-weight:400;">(${amtFmt.alt})</span>` : ""}`;
      tr.append(td1, td2, td3);
      mBody.appendChild(tr);
    });

    // Cláusulas
    const clList = $("pv-clauses-list");
    clList.innerHTML = "";
    const clauses = [];
    if (state.clExpenses) {
      clauses.push("Gastos procesales no incluidos: receptores judiciales, notificaciones, derechos notariales, peritajes, certificados y traslados fuera de Copiapó son de cargo exclusivo del cliente.");
    }
    if (state.clMeans) {
      clauses.push("Naturaleza del servicio: la representación jurídica constituye una obligación de medios y diligencia técnica; por ética profesional no se garantizan resultados judiciales determinados.");
    }
    if (state.clConfidentiality) {
      clauses.push("Secreto profesional: toda la información y antecedentes proporcionados quedan resguardados bajo estricta confidencialidad.");
    }
    clauses.push(`Vigencia e inicio: esta propuesta tiene una validez de ${state.validity || 15} días corridos. La gestión judicial comienza una vez aprobada y acreditado el pago inicial.`);

    clauses.forEach((c) => {
      const li = document.createElement("li");
      li.textContent = c;
      clList.appendChild(li);
    });

    const hasNotes = state.notes.trim().length > 0;
    $("pv-notes").hidden = !hasNotes;
    $("pv-notes").textContent = state.notes.trim();

    // Datos bancarios
    const bWrap = $("pv-bank-wrap");
    bWrap.hidden = !state.clBank;
    if (state.clBank) {
      $("pv-bank-content").innerHTML = `
        <div><span>Titular</span><strong>${escapeHtml(settings.bankHolder)}</strong></div>
        <div><span>RUT</span><strong>${escapeHtml(settings.bankRut)}</strong></div>
        <div><span>Banco</span><strong>${escapeHtml(settings.bankName)}</strong></div>
        <div><span>Tipo de Cuenta</span><strong>${escapeHtml(settings.bankType)}</strong></div>
        <div><span>N° de Cuenta</span><strong>${escapeHtml(settings.bankNumber)}</strong></div>
        <div><span>Comprobante a</span><strong>${escapeHtml(settings.bankEmail)}</strong></div>
      `;
    }

    // Firma
    const partner = PARTNERS[state.partner] || PARTNERS.marcelo;
    $("pv-partner-name").textContent = partner.name;
    $("pv-partner-role").textContent = partner.role;
  }

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  // Cambio de moneda convirtiendo automáticamente los montos de ítems
  $("currency-mode").addEventListener("change", (e) => {
    const prevUF = isUFPrimary(state.currencyMode);
    const nextMode = e.target.value;
    const nextUF = isUFPrimary(nextMode);
    const ufVal = state.ufValue > 0 ? state.ufValue : 38500;

    if (prevUF !== nextUF) {
      state.items = state.items.map((it) => {
        const converted = nextUF
          ? Math.round((it.unit / ufVal) * 100) / 100
          : Math.round((it.unit * ufVal) / 1000) * 1000;
        return Object.assign({}, it, { unit: converted });
      });
    }
    state.currencyMode = nextMode;
    renderItemsEditor();
    renderPreview();
  });

  // Consulta UF en vivo (mindicador.cl)
  $("btn-fetch-uf").addEventListener("click", async () => {
    const btn = $("btn-fetch-uf");
    const status = $("uf-status");
    btn.disabled = true;
    btn.textContent = "...";
    try {
      const res = await fetch("https://mindicador.cl/api/uf");
      if (!res.ok) throw new Error("HTTP " + res.status);
      const data = await res.json();
      const first = data && data.serie && data.serie[0];
      if (!first || !first.valor) throw new Error("Sin datos");
      state.ufValue = Math.round(first.valor * 100) / 100;
      const dStr = first.fecha ? formatDateCL(first.fecha.slice(0, 10)) : "hoy";
      state.ufDateLabel = dStr;
      $("uf-value").value = state.ufValue;
      status.textContent = `UF actualizada al ${dStr}: ${fmtCLP(state.ufValue)}.`;
      renderPreview();
      showToast(`Valor UF actualizado (${fmtCLP(state.ufValue)})`);
    } catch (_) {
      status.textContent = "No se pudo consultar en línea. Puede ingresar el valor UF manualmente.";
      showToast("Error al consultar UF en línea; ingrese el valor manualmente.");
    } finally {
      btn.disabled = false;
      btn.textContent = "UF hoy";
    }
  });

  // Enlaces directos de campos
  const bindings = [
    ["doc-folio", "folio"],
    ["doc-date", "date"],
    ["doc-validity", "validity", "num"],
    ["doc-partner", "partner"],
    ["client-name", "clientName"],
    ["client-rut", "clientRut"],
    ["client-contact", "clientContact"],
    ["case-area", "caseArea"],
    ["case-court", "caseCourt"],
    ["case-rol", "caseRol"],
    ["case-summary", "caseSummary"],
    ["uf-value", "ufValue", "num"],
    ["tax-mode", "taxMode"],
    ["discount-pct", "discountPct", "num"],
    ["cl-expenses", "clExpenses", "bool"],
    ["cl-means", "clMeans", "bool"],
    ["cl-confidentiality", "clConfidentiality", "bool"],
    ["cl-bank", "clBank", "bool"],
    ["doc-notes", "notes"]
  ];

  bindings.forEach(([id, key, type]) => {
    const el = $(id);
    const ev = (type === "bool" || el.tagName === "SELECT") ? "change" : "input";
    el.addEventListener(ev, () => {
      if (type === "bool") state[key] = el.checked;
      else if (type === "num") state[key] = parseFloat(el.value || "0");
      else state[key] = el.value;
      renderPreview();
    });
  });

  // Agregar desde catálogo o ítem libre
  $("btn-add-catalog").addEventListener("click", () => {
    const idx = parseInt($("catalog-select").value, 10);
    const tpl = CATALOG[idx];
    if (!tpl) return;
    const ufVal = state.ufValue > 0 ? state.ufValue : 38500;
    const unit = isUFPrimary(state.currencyMode)
      ? tpl.uf
      : Math.round((tpl.uf * ufVal) / 10000) * 10000;
    state.items.push({ title: tpl.title, desc: tpl.desc, qty: 1, unit });
    renderItemsEditor();
    renderPreview();
  });

  $("btn-add-custom").addEventListener("click", () => {
    state.items.push({
      title: "",
      desc: "",
      qty: 1,
      unit: isUFPrimary(state.currencyMode) ? 10 : 350000
    });
    renderItemsEditor();
    renderPreview();
  });

  // Presets de hitos
  document.querySelectorAll(".pill[data-preset]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const p = btn.getAttribute("data-preset");
      if (p === "100") {
        state.milestones = [{ label: "100% al aprobar la propuesta y otorgar patrocinio y poder", pct: 100 }];
      } else if (p === "50-50") {
        state.milestones = [
          { label: "Al aprobar la propuesta y otorgar patrocinio y poder", pct: 50 },
          { label: "Previo a audiencia de juicio o cierre de etapa", pct: 50 }
        ];
      } else if (p === "40-30-30") {
        state.milestones = [
          { label: "Al otorgar patrocinio y poder (inicio de gestión)", pct: 40 },
          { label: "Previo a audiencia preparatoria", pct: 30 },
          { label: "Previo a audiencia de juicio o sentencia", pct: 30 }
        ];
      } else if (p === "3-cuotas") {
        state.milestones = [
          { label: "Cuota 1 — Al inicio de la gestión", pct: 34 },
          { label: "Cuota 2 — A los 30 días", pct: 33 },
          { label: "Cuota 3 — A los 60 días", pct: 33 }
        ];
      } else if (p === "6-cuotas") {
        state.milestones = [
          { label: "Cuota 1 — Al inicio de la gestión", pct: 20 },
          { label: "Cuota 2 — Mes 2", pct: 16 },
          { label: "Cuota 3 — Mes 3", pct: 16 },
          { label: "Cuota 4 — Mes 4", pct: 16 },
          { label: "Cuota 5 — Mes 5", pct: 16 },
          { label: "Cuota 6 — Mes 6", pct: 16 }
        ];
      }
      renderMilestonesEditor();
      renderPreview();
    });
  });

  $("btn-add-milestone").addEventListener("click", () => {
    state.milestones.push({ label: "Nuevo hito de pago", pct: 0 });
    renderMilestonesEditor();
    renderPreview();
  });

  // Imprimir / Exportar PDF
  $("btn-print").addEventListener("click", () => {
    const prevTitle = document.title;
    const cleanClient = (state.clientName || "Cliente").replace(/[^\w\s-]/g, "").trim().replace(/\s+/g, "_");
    document.title = `Propuesta_Honorarios_${state.folio}_${cleanClient}`;
    window.print();
    setTimeout(() => { document.title = prevTitle; }, 400);
  });

  // Copiar resumen formal para WhatsApp / Correo
  $("btn-copy-summary").addEventListener("click", async () => {
    const totals = calcTotals();
    const totFmt = formatMoneyPair(totals.total);
    const lines = [
      `Estimado/a ${state.clientName.trim() || "cliente"}:`,
      "",
      `Junto con saludar, remito la Propuesta de Honorarios Profesionales N° ${state.folio} de Arévalo & Bolados Estudio Jurídico, correspondiente a materia de ${state.caseArea}${state.caseCourt ? ` (${state.caseCourt})` : ""}.`,
      "",
      `• Total honorarios: ${totFmt.main}${totFmt.alt ? ` (${totFmt.alt})` : ""}`,
      `• Régimen: ${state.taxMode === "iva" ? "Afecto a IVA (19%)" : "Honorarios exentos de IVA"}`,
      `• Vigencia de la propuesta: ${state.validity || 15} días corridos`,
      "",
      "Adjunto el documento formal en PDF con el detalle de etapas, hitos de pago y condiciones profesionales.",
      "",
      "Atentamente,",
      `${(PARTNERS[state.partner] || PARTNERS.marcelo).name}`,
      "Arévalo & Bolados · Estudio Jurídico Copiapó"
    ];
    try {
      await navigator.clipboard.writeText(lines.join("\n"));
      showToast("Resumen formal copiado al portapapeles.");
    } catch (_) {
      showToast("No se pudo copiar automáticamente.");
    }
  });

  // Borradores (localStorage)
  function getDrafts() {
    try {
      return JSON.parse(localStorage.getItem(STORAGE_DRAFTS) || "[]");
    } catch (_) {
      return [];
    }
  }

  function setDrafts(list) {
    localStorage.setItem(STORAGE_DRAFTS, JSON.stringify(list));
    $("draft-count").textContent = String(list.length);
  }

  $("btn-save-draft").addEventListener("click", () => {
    const drafts = getDrafts();
    const copy = JSON.parse(JSON.stringify(state));
    copy.savedAt = new Date().toLocaleString("es-CL");
    const idx = drafts.findIndex((d) => d.id === copy.id);
    if (idx >= 0) drafts[idx] = copy;
    else drafts.unshift(copy);
    setDrafts(drafts);
    $("save-feedback").textContent = "Guardado ✓";
    setTimeout(() => { $("save-feedback").textContent = ""; }, 2200);
    showToast(`Propuesta ${copy.folio} guardada en borradores.`);
  });

  $("btn-new").addEventListener("click", () => {
    state = createDefaultState();
    state.folio = nextFolio();
    syncEditorFromState();
    showToast(`Nueva propuesta iniciada (${state.folio}).`);
  });

  function renderDraftsModal() {
    const drafts = getDrafts();
    const list = $("drafts-list");
    list.innerHTML = "";
    if (drafts.length === 0) {
      list.innerHTML = `<p style="color:#5A677A;font-size:13px;">Aún no hay propuestas guardadas en este navegador.</p>`;
      return;
    }
    drafts.forEach((d, idx) => {
      const row = document.createElement("div");
      row.className = "draft-item";
      row.innerHTML = `
        <div class="draft-meta">
          <strong>${escapeHtml(d.folio)} — ${escapeHtml(d.clientName || "Sin cliente")}</strong>
          <span>${escapeHtml(d.caseArea)} · Guardado: ${escapeHtml(d.savedAt || d.date)}</span>
        </div>
        <div class="draft-actions">
          <button type="button" class="btn btn-navy" data-load="${idx}">Abrir</button>
          <button type="button" class="btn btn-subtle" data-rm="${idx}">Eliminar</button>
        </div>
      `;
      row.querySelector("[data-load]").addEventListener("click", () => {
        state = Object.assign(createDefaultState(), JSON.parse(JSON.stringify(d)));
        syncEditorFromState();
        $("modal-drafts").hidden = true;
        showToast(`Propuesta ${state.folio} cargada.`);
      });
      row.querySelector("[data-rm]").addEventListener("click", () => {
        drafts.splice(idx, 1);
        setDrafts(drafts);
        renderDraftsModal();
      });
      list.appendChild(row);
    });
  }

  $("btn-drafts").addEventListener("click", () => {
    renderDraftsModal();
    $("modal-drafts").hidden = false;
  });

  $("btn-export-json").addEventListener("click", () => {
    const blob = new Blob([JSON.stringify(getDrafts(), null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `respaldo_cotizaciones_AB_${todayISO()}.json`;
    a.click();
    URL.revokeObjectURL(a.href);
  });

  $("input-import-json").addEventListener("change", (e) => {
    const file = e.target.files && e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const parsed = JSON.parse(String(reader.result));
        if (!Array.isArray(parsed)) throw new Error("Formato inválido");
        setDrafts(parsed);
        renderDraftsModal();
        showToast(`Se importaron ${parsed.length} borradores.`);
      } catch (_) {
        showToast("El archivo JSON no tiene un formato válido.");
      }
    };
    reader.readAsText(file);
  });

  // Ajustes
  $("btn-settings").addEventListener("click", () => {
    $("set-bank-holder").value = settings.bankHolder;
    $("set-bank-rut").value = settings.bankRut;
    $("set-bank-name").value = settings.bankName;
    $("set-bank-type").value = settings.bankType;
    $("set-bank-number").value = settings.bankNumber;
    $("set-bank-email").value = settings.bankEmail;
    $("set-pin-enabled").checked = settings.pinEnabled;
    $("set-pin-code").value = settings.pinCode;
    $("modal-settings").hidden = false;
  });

  $("btn-save-settings").addEventListener("click", () => {
    settings.bankHolder = $("set-bank-holder").value.trim() || DEFAULT_SETTINGS.bankHolder;
    settings.bankRut = $("set-bank-rut").value.trim();
    settings.bankName = $("set-bank-name").value.trim();
    settings.bankType = $("set-bank-type").value.trim();
    settings.bankNumber = $("set-bank-number").value.trim();
    settings.bankEmail = $("set-bank-email").value.trim();
    settings.pinEnabled = $("set-pin-enabled").checked;
    const newPin = $("set-pin-code").value.trim();
    if (newPin.length >= 4) settings.pinCode = newPin;
    saveSettings();
    $("modal-settings").hidden = true;
    renderPreview();
    showToast("Configuración guardada en este navegador.");
  });

  // Cerrar modales
  document.querySelectorAll("[data-close]").forEach((btn) => {
    btn.addEventListener("click", () => {
      $(btn.getAttribute("data-close")).hidden = true;
    });
  });

  // Inicialización
  buildCatalog();
  $("draft-count").textContent = String(getDrafts().length);
  syncEditorFromState();
  initPinGate();
})();
