document.addEventListener("DOMContentLoaded", () => {
  const modalEl = document.getElementById("whatsappEnquiryModal");
  const form = document.getElementById("whatsappEnquiryForm");
  if (!modalEl || !form) return;

  const endpoint = form.getAttribute("data-endpoint");
  const errorBox = document.getElementById("waFormError");
  const successBox = document.getElementById("waFormSuccess");
  const savedLeadCodeEl = document.getElementById("waSavedLeadCode");
  const successMsgEl = document.getElementById("waSuccessMessage");
  const openNowBtn = document.getElementById("waOpenNowBtn");
  const tokenInput = document.getElementById("waSubmissionToken");
  const sourceUrlInput = document.getElementById("waSourcePageUrl");
  const sourceTitleInput = document.getElementById("waSourcePageTitle");
  const serviceIdInput = document.getElementById("waServiceId");
  const productIdInput = document.getElementById("waProductId");
  const capacityKwInput = document.getElementById("waCapacityKw");
  const submitBtn = document.getElementById("waSubmitBtn");
  const btnLabel = submitBtn.querySelector(".wa-btn-label");
  const btnSpinner = submitBtn.querySelector(".wa-btn-spinner");

  const nameInput = document.getElementById("waCustomerName");
  const phoneInput = document.getElementById("waPhone");
  const requirementSelect = document.getElementById("waRequirement");

  let i18n = {};
  try {
    const raw = document.getElementById("waModalI18nData");
    if (raw) i18n = JSON.parse(raw.textContent || "{}");
  } catch (_) {}
  const activeLang = form.getAttribute("data-lang") || i18n.lang || window.SOLAR_LANG || "en";
  const t = (key, fallback) => (i18n && i18n[key]) || fallback;

  let isSubmitting = false;

  function makeToken() {
    if (window.crypto && typeof window.crypto.randomUUID === "function") {
      return window.crypto.randomUUID();
    }
    return `wa-${Date.now()}-${Math.random().toString(36).slice(2, 12)}`;
  }

  function normalizeIndianPhoneClient(raw) {
    let digits = String(raw || "").replace(/\D/g, "");
    if (digits.length === 12 && digits.startsWith("91")) {
      digits = digits.slice(2);
    } else if (digits.length === 11 && digits.startsWith("0")) {
      digits = digits.slice(1);
    }
    if (digits.length === 10 && /^[6-9]/.test(digits)) {
      return digits;
    }
    return "";
  }

  function clearErrors() {
    errorBox.classList.add("d-none");
    errorBox.textContent = "";
    form.querySelectorAll(".is-invalid").forEach((el) => el.classList.remove("is-invalid"));
    form.querySelectorAll("[data-error-for]").forEach((el) => {
      el.textContent = "";
    });
  }

  function showFieldError(fieldName, text) {
    const input = form.querySelector(`[name="${fieldName}"]`);
    const fb = form.querySelector(`[data-error-for="${fieldName}"]`);
    if (input) input.classList.add("is-invalid");
    if (fb) fb.textContent = text;
  }

  function setLoading(loading) {
    isSubmitting = loading;
    submitBtn.disabled = loading;
    if (btnLabel) btnLabel.classList.toggle("d-none", loading);
    if (btnSpinner) btnSpinner.classList.toggle("d-none", !loading);
  }

  function resetToFormState() {
    clearErrors();
    successBox.classList.add("d-none");
    form.classList.remove("d-none");
    setLoading(false);
  }

  function getCsrfToken() {
    const input = form.querySelector('[name="csrfmiddlewaretoken"]');
    if (input && input.value) return input.value;
    const match = document.cookie.match(/(?:^|;\s*)csrftoken=([^;]+)/);
    return match ? decodeURIComponent(match[1]) : "";
  }

  function openModalForTrigger(trigger) {
    const mainNav = document.getElementById("mainNav");
    if (mainNav && mainNav.classList.contains("show") && window.bootstrap) {
      window.bootstrap.Collapse.getOrCreateInstance(mainNav, { toggle: false }).hide();
    }

    resetToFormState();
    tokenInput.value = makeToken();
    sourceUrlInput.value = window.location.href;
    sourceTitleInput.value = (document.title || "").slice(0, 200);
    serviceIdInput.value = trigger.getAttribute("data-wa-service-id") || "";
    productIdInput.value = trigger.getAttribute("data-wa-product-id") || "";
    capacityKwInput.value = trigger.getAttribute("data-wa-capacity") || "";

    const preReq = trigger.getAttribute("data-wa-requirement") || "";
    if (requirementSelect) {
      const hasOption = Array.from(requirementSelect.options).some((opt) => opt.value === preReq);
      requirementSelect.value = hasOption ? preReq : "";
    }

    if (window.bootstrap) {
      window.bootstrap.Modal.getOrCreateInstance(modalEl).show();
    }
  }

  modalEl.addEventListener("shown.bs.modal", () => {
    if (!form.classList.contains("d-none") && nameInput) {
      nameInput.focus();
    }
  });

  document.addEventListener("click", (e) => {
    const trigger = e.target.closest("[data-wa-enquiry]");
    if (!trigger || !window.bootstrap) return;
    e.preventDefault();
    openModalForTrigger(trigger);
  });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (isSubmitting) return;

    clearErrors();

    const nameVal = (nameInput.value || "").trim();
    const normalizedPhone = normalizeIndianPhoneClient(phoneInput.value);
    const reqVal = requirementSelect ? requirementSelect.value : "";

    let hasClientError = false;
    if (nameVal.length < 2) {
      showFieldError("customer_name", t("err_name", "Please enter your name."));
      hasClientError = true;
    }
    if (!normalizedPhone) {
      showFieldError("phone", t("err_phone", "Enter a valid 10-digit Indian mobile number."));
      hasClientError = true;
    }
    if (hasClientError) {
      errorBox.textContent = `${t("err_name", "Please enter your name.")} ${t("err_phone", "Enter a valid 10-digit Indian mobile number.")}`;
      errorBox.classList.remove("d-none");
      return;
    }

    const payload = {
      customer_name: nameVal,
      phone: normalizedPhone,
      requirement: reqVal,
      language: activeLang,
      source_page_url: sourceUrlInput.value || window.location.href,
      source_page_title: sourceTitleInput.value || (document.title || "").slice(0, 200),
      interested_service: serviceIdInput.value || "",
      interested_product: productIdInput.value || "",
      required_capacity_kw: capacityKwInput.value || "",
      submission_token: tokenInput.value || makeToken(),
      website: form.querySelector('[name="website"]')?.value || "",
    };

    tokenInput.value = payload.submission_token;
    setLoading(true);

    try {
      const response = await fetch(endpoint, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": getCsrfToken(),
          "X-Solar-Lang": activeLang,
          Accept: "application/json",
        },
        body: JSON.stringify(payload),
        credentials: "same-origin",
      });

      const data = await response.json().catch(() => ({}));

      if (!response.ok || !data.ok || !data.whatsapp_url || !data.lead_code) {
        if (data.errors && typeof data.errors === "object") {
          Object.entries(data.errors).forEach(([field, errs]) => {
            if (Array.isArray(errs) && errs.length) {
              showFieldError(field, errs[0]);
            }
          });
        }
        errorBox.textContent =
          data.error || t("err_save", "Could not save your enquiry. Please try again.");
        errorBox.classList.remove("d-none");
        setLoading(false);
        return;
      }

      savedLeadCodeEl.textContent = data.lead_code;
      if (data.message) successMsgEl.textContent = data.message;
      openNowBtn.setAttribute("href", data.whatsapp_url);
      form.classList.add("d-none");
      successBox.classList.remove("d-none");
      setLoading(false);

      form.reset();
      tokenInput.value = "";

      window.open(data.whatsapp_url, "_blank", "noopener");
    } catch (_) {
      errorBox.textContent = t(
        "err_network",
        "Network error while saving your enquiry. Please check your connection and retry."
      );
      errorBox.classList.remove("d-none");
      setLoading(false);
    }
  });
});
