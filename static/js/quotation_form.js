document.addEventListener("DOMContentLoaded", () => {
  const dataEl = document.getElementById("catalog-data");
  const catalog = dataEl ? JSON.parse(dataEl.textContent || "{}") : { products: [], services: [] };
  const productsById = {};
  (catalog.products || []).forEach((p) => { productsById[String(p.id)] = p; });
  const servicesById = {};
  (catalog.services || []).forEach((s) => { servicesById[String(s.id)] = s; });

  const container = document.getElementById("quotation-items-body");
  const totalFormsInput = document.getElementById("id_items-TOTAL_FORMS");
  const addBtn = document.getElementById("add-item-row");
  const emptyTpl = document.getElementById("empty-item-template");
  const taxModeSelect = document.getElementById("id_tax_mode");
  const defaultGst = dataEl ? (dataEl.dataset.defaultGst || "13.80") : "13.80";

  function toNum(val) {
    const n = parseFloat(val);
    return Number.isFinite(n) ? n : 0;
  }

  function formatINR(num) {
    return "₹" + num.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  }

  function recalc() {
    if (!container) return;
    const taxMode = taxModeSelect ? taxModeSelect.value : "exclusive";
    let subtotal = 0;
    let itemDisc = 0;
    let taxableSum = 0;
    let gstSum = 0;

    container.querySelectorAll("tr.item-row").forEach((row) => {
      const delCheck = row.querySelector('input[type="checkbox"][name$="-DELETE"]');
      if (delCheck && delCheck.checked) {
        row.style.opacity = "0.4";
        return;
      }
      row.style.opacity = "1";

      const qty = Math.max(0, toNum(row.querySelector('[name$="-quantity"]')?.value));
      const price = Math.max(0, toNum(row.querySelector('[name$="-unit_price"]')?.value));
      const discType = row.querySelector('[name$="-discount_type"]')?.value || "flat";
      const discVal = Math.max(0, toNum(row.querySelector('[name$="-discount_value"]')?.value));
      const gstRate = Math.max(0, Math.min(100, toNum(row.querySelector('[name$="-gst_rate"]')?.value)));

      const gross = qty * price;
      const discAmt = discType === "percent" ? gross * Math.min(discVal, 100) / 100 : Math.min(gross, discVal);
      const netAfter = Math.max(0, gross - discAmt);

      let taxable, gstAmt, lineTotal;
      if (taxMode === "inclusive" && gstRate > 0) {
        taxable = netAfter / (1 + gstRate / 100);
        gstAmt = netAfter - taxable;
        lineTotal = netAfter;
      } else {
        taxable = netAfter;
        gstAmt = taxable * gstRate / 100;
        lineTotal = taxable + gstAmt;
      }

      const lineTotalCell = row.querySelector(".line-total-preview");
      if (lineTotalCell) lineTotalCell.textContent = formatINR(lineTotal);

      subtotal += gross;
      itemDisc += discAmt;
      taxableSum += taxable;
      gstSum += gstAmt;
    });

    const addDisc = Math.max(0, toNum(document.getElementById("id_additional_discount")?.value));
    const addCharges = Math.max(0, toNum(document.getElementById("id_additional_charges")?.value));
    const transCharges = Math.max(0, toNum(document.getElementById("id_transportation_charges")?.value));
    const advance = Math.max(0, toNum(document.getElementById("id_advance_payment")?.value));

    const effAddDisc = Math.min(addDisc, taxableSum);
    const ratio = taxableSum > 0 ? (taxableSum - effAddDisc) / taxableSum : 1;
    const adjTaxable = taxableSum * ratio;
    const adjGst = gstSum * ratio;
    const grandTotal = adjTaxable + adjGst + addCharges + transCharges;
    const balance = Math.max(0, grandTotal - advance);

    const set = (id, v) => { const el = document.getElementById(id); if (el) el.textContent = formatINR(v); };
    set("sum-subtotal", subtotal);
    set("sum-item-discount", itemDisc);
    set("sum-add-discount", effAddDisc);
    set("sum-taxable", adjTaxable);
    set("sum-gst", adjGst);
    set("sum-grand-total", grandTotal);
    set("sum-balance", balance);
  }

  function bindRow(row) {
    const prodSelect = row.querySelector('[name$="-product"]');
    const servSelect = row.querySelector('[name$="-service"]');
    if (prodSelect) {
      prodSelect.addEventListener("change", () => {
        const p = productsById[prodSelect.value];
        if (!p) return;
        const setVal = (suffix, val) => {
          const el = row.querySelector(`[name$="${suffix}"]`);
          if (el && val !== null && val !== undefined && val !== "") el.value = val;
        };
        setVal("-item_name", p.name);
        setVal("-category", p.category__name || "");
        setVal("-brand", p.brand || "");
        setVal("-model_number", p.model_number || "");
        if (p.unit) setVal("-unit", p.unit);
        if (p.price) setVal("-unit_price", p.price);
        if (p.default_gst_rate) setVal("-gst_rate", p.default_gst_rate);
        recalc();
      });
    }
    if (servSelect) {
      servSelect.addEventListener("change", () => {
        const s = servicesById[servSelect.value];
        if (!s) return;
        const nameEl = row.querySelector('[name$="-item_name"]');
        const catEl = row.querySelector('[name$="-category"]');
        const descEl = row.querySelector('[name$="-description"]');
        if (nameEl) nameEl.value = s.title;
        if (catEl && s.category__name) catEl.value = s.category__name;
        if (descEl && s.short_description) descEl.value = s.short_description;
        recalc();
      });
    }
    row.querySelectorAll("input, select").forEach((inp) => {
      inp.addEventListener("input", recalc);
      inp.addEventListener("change", recalc);
    });
  }

  if (container) {
    container.querySelectorAll("tr.item-row").forEach(bindRow);
  }

  if (addBtn && emptyTpl && totalFormsInput && container) {
    addBtn.addEventListener("click", () => {
      const idx = parseInt(totalFormsInput.value, 10);
      const html = emptyTpl.innerHTML.replace(/__prefix__/g, String(idx));
      const wrap = document.createElement("tbody");
      wrap.innerHTML = html.trim();
      const newRow = wrap.querySelector("tr");
      if (newRow) {
        const gstInp = newRow.querySelector('[name$="-gst_rate"]');
        if (gstInp && !gstInp.value) gstInp.value = defaultGst;
        container.appendChild(newRow);
        totalFormsInput.value = String(idx + 1);
        bindRow(newRow);
        recalc();
      }
    });
  }

  ["id_tax_mode", "id_additional_discount", "id_additional_charges", "id_transportation_charges", "id_advance_payment"].forEach((id) => {
    const el = document.getElementById(id);
    if (el) {
      el.addEventListener("input", recalc);
      el.addEventListener("change", recalc);
    }
  });

  recalc();
});
