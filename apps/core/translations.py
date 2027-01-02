"""
Centralized English (default) & natural Hindi (हिंदी) translation catalog
for the Solar Heights public website, forms, Quick WhatsApp modal, emails, and PDFs.

Zero external binary (gettext/msgfmt) dependencies — works identically on
Windows local dev and Linux Render production.
"""

SUPPORTED_LANGUAGES = ("en", "hi")
LANGUAGE_NAMES = {
    "en": "English",
    "hi": "हिंदी",
}

TRANSLATIONS: dict[str, dict[str, str]] = {
    # ---- Navigation & Chrome ----
    "nav_home": {"en": "Home", "hi": "होम"},
    "nav_about": {"en": "About", "hi": "हमारे बारे में"},
    "nav_services": {"en": "Services", "hi": "सेवाएँ"},
    "nav_products": {"en": "Products", "hi": "उत्पाद"},
    "nav_projects": {"en": "Projects", "hi": "प्रोजेक्ट्स"},
    "nav_calculator": {"en": "Calculator", "hi": "कैलकुलेटर"},
    "nav_subsidy": {"en": "Subsidy", "hi": "सब्सिडी"},
    "nav_testimonials": {"en": "Testimonials", "hi": "ग्राहक अनुभव"},
    "nav_contact": {"en": "Contact", "hi": "संपर्क करें"},
    "nav_quote": {"en": "Get a Quote", "hi": "कोटेशन लें"},
    "nav_whatsapp": {"en": "WhatsApp", "hi": "व्हाट्सएप"},
    "nav_help": {"en": "Help & User Guide", "hi": "सहायता एवं गाइड"},
    "nav_staff_login": {"en": "Staff Login", "hi": "स्टाफ लॉगिन"},
    "nav_privacy": {"en": "Privacy Policy", "hi": "गोपनीयता नीति"},
    "nav_terms": {"en": "Terms & Conditions", "hi": "नियम एवं शर्तें"},
    "nav_disclaimer": {"en": "Disclaimer", "hi": "अस्वीकरण"},

    # ---- Footer ----
    "footer_quick_links": {"en": "Quick Links", "hi": "त्वरित लिंक"},
    "footer_legal": {"en": "Legal", "hi": "कानूनी जानकारी"},
    "footer_contact": {"en": "Contact Information", "hi": "संपर्क जानकारी"},
    "footer_chat_wa": {"en": "Chat on WhatsApp", "hi": "व्हाट्सएप पर बात करें"},
    "footer_disclaimer": {
        "en": "Subsidy eligibility & savings estimates are subject to actual site conditions and official government rules.",
        "hi": "सब्सिडी की पात्रता और बचत का अनुमान वास्तविक साइट की स्थिति और सरकारी नियमों के अधीन है।",
    },
    "footer_rights": {"en": "All rights reserved.", "hi": "सर्वाधिकार सुरक्षित।"},

    # ---- Common Buttons & Labels ----
    "btn_learn_more": {"en": "Learn More", "hi": "और जानें"},
    "btn_view_details": {"en": "View Details", "hi": "विवरण देखें"},
    "btn_view_project": {"en": "View Project", "hi": "प्रोजेक्ट देखें"},
    "btn_view_all_services": {"en": "View All Services", "hi": "सभी सेवाएँ देखें"},
    "btn_view_all_products": {"en": "View All Products", "hi": "सभी उत्पाद देखें"},
    "btn_view_all_projects": {"en": "View All Projects", "hi": "सभी प्रोजेक्ट्स देखें"},
    "btn_details": {"en": "Details", "hi": "विवरण"},
    "btn_enquire": {"en": "Enquire", "hi": "पूछताछ करें"},
    "btn_wa_enquiry": {"en": "WhatsApp Enquiry", "hi": "व्हाट्सएप पूछताछ"},
    "btn_wa_us": {"en": "WhatsApp Us", "hi": "व्हाट्सएप करें"},
    "btn_request_quote": {"en": "Request Quote", "hi": "कोटेशन मांगें"},
    "btn_request_consultation": {"en": "Request a Consultation", "hi": "निःशुल्क परामर्श लें"},
    "btn_filter": {"en": "Filter", "hi": "फ़िल्टर करें"},
    "btn_reset": {"en": "Reset", "hi": "रीसेट"},
    "btn_all": {"en": "All", "hi": "सभी"},
    "btn_call": {"en": "Call", "hi": "कॉल करें"},
    "btn_close": {"en": "Close", "hi": "बंद करें"},
    "btn_cancel": {"en": "Cancel", "hi": "रद्द करें"},
    "btn_prev": {"en": "Prev", "hi": "पिछला"},
    "btn_next": {"en": "Next", "hi": "अगला"},
    "btn_open_map": {"en": "Open Map", "hi": "मैप खोलें"},
    "request_price": {"en": "Request Price", "hi": "कीमत जानें"},
    "request_best_price": {"en": "Request Best Price", "hi": "सर्वोत्तम कीमत जानें"},
    "service_coverage": {"en": "Service Coverage", "hi": "सेवा क्षेत्र"},
    "optional": {"en": "Optional", "hi": "वैकल्पिक"},
    "zoom": {"en": "Zoom", "hi": "ज़ूम"},

    # ---- Homepage Sections ----
    "home_hero_title": {
        "en": "Power Your Future with Reliable Solar Energy",
        "hi": "विश्वसनीय सौर ऊर्जा से अपने भविष्य को रोशन करें",
    },
    "home_hero_subtitle": {
        "en": "Tailored residential, commercial, and industrial solar solutions in Dholana, Barnagar Road, Madhya Pradesh.",
        "hi": "ढोलना, बड़नगर रोड एवं आसपास के क्षेत्रों में घर, व्यापार और उद्योग के लिए भरोसेमंद सोलर समाधान।",
    },
    "home_hero_content": {
        "en": "Explore practical solar systems designed to help reduce electricity expenses with transparent consultation and professional support.",
        "hi": "बिजली बिल कम करने के लिए डिज़ाइन किए गए आधुनिक सोलर सिस्टम, पारदर्शी सलाह और पेशेवर सेवा के साथ।",
    },
    "home_eyebrow_segments": {"en": "Customer Segments", "hi": "सोलर समाधान"},
    "home_segments_title": {"en": "Solar Solutions for Every Energy Need", "hi": "हर ऊर्जा ज़रूरत के लिए सोलर समाधान"},
    "home_segments_sub": {
        "en": "Choose a system tailored for your home, business, or industrial facility.",
        "hi": "अपने घर, दुकान, ऑफिस या फैक्ट्री के लिए सही सोलर सिस्टम चुनें।",
    },
    "seg_res_title": {"en": "Residential Solar", "hi": "घरेलू सोलर (Residential)"},
    "seg_res_desc": {
        "en": "Rooftop solar systems tailored for homes to offset household electricity bills with clean, quiet generation.",
        "hi": "घर की छत के लिए सोलर सिस्टम, जो साफ और शांत ऊर्जा के साथ आपका मासिक बिजली बिल कम करता है।",
    },
    "seg_res_cta": {"en": "Request Home Quote", "hi": "घरेलू कोटेशन लें"},
    "seg_com_title": {"en": "Commercial Solar", "hi": "व्यावसायिक सोलर (Commercial)"},
    "seg_com_desc": {
        "en": "Reliable daytime power generation for shops, offices, schools, hospitals, and commercial complexes.",
        "hi": "दुकानों, ऑफिस, स्कूलों, अस्पतालों और कमर्शियल भवनों के लिए दिन के समय विश्वसनीय बिजली उत्पादन।",
    },
    "seg_com_cta": {"en": "Request Commercial Quote", "hi": "व्यावसायिक कोटेशन लें"},
    "seg_ind_title": {"en": "Industrial Solar", "hi": "औद्योगिक सोलर (Industrial)"},
    "seg_ind_desc": {
        "en": "High-capacity solar systems planned for factories, cold storages, warehouses, and industrial energy loads.",
        "hi": "फैक्ट्रियों, कोल्ड स्टोरेज, गोदामों और बड़े उद्योगों के लिए उच्च क्षमता वाले सोलर पावर प्लांट।",
    },
    "seg_ind_cta": {"en": "Request Industrial Quote", "hi": "औद्योगिक कोटेशन लें"},
    "home_eyebrow_about": {"en": "About Us", "hi": "हमारे बारे में"},
    "home_eyebrow_services": {"en": "What We Offer", "hi": "हमारी सेवाएँ"},
    "home_eyebrow_products": {"en": "Product Catalog", "hi": "उत्पाद सूची"},
    "home_eyebrow_approach": {"en": "Our Approach", "hi": "हमारी कार्यशैली"},
    "home_eyebrow_portfolio": {"en": "Portfolio", "hi": "पूर्ण कार्य"},
    "home_eyebrow_why_solar": {"en": "Why Solar", "hi": "सोलर क्यों चुनें"},
    "home_eyebrow_schemes": {"en": "Government Schemes", "hi": "सरकारी योजनाएँ"},
    "home_eyebrow_feedback": {"en": "Customer Feedback", "hi": "ग्राहकों के विचार"},
    "home_eyebrow_faq": {"en": "Questions", "hi": "अक्सर पूछे जाने वाले प्रश्न"},
    "home_hero_calc_cta": {"en": "Solar Calculator", "hi": "सोलर कैलकुलेटर"},

    # ---- About Us ----
    "about_banner_title": {"en": "About", "hi": "हमारे बारे में —"},
    "about_eyebrow": {"en": "Who We Are", "hi": "हम कौन हैं"},
    "about_intro_heading": {"en": "Company Introduction", "hi": "कंपनी का परिचय"},
    "about_mission": {"en": "Our Mission", "hi": "हमारा मिशन"},
    "about_vision": {"en": "Our Vision", "hi": "हमारा विज़न"},
    "about_values": {"en": "Our Values", "hi": "हमारे मूल्य"},
    "about_expertise": {"en": "Business Expertise", "hi": "हमारी विशेषज्ञता"},

    # ---- Services ----
    "services_title": {"en": "Our Solar Services", "hi": "हमारी सोलर सेवाएँ"},
    "services_sub": {
        "en": "Comprehensive solar installation, system options, consultation, and maintenance services.",
        "hi": "सोलर इंस्टॉलेशन, सिस्टम विकल्प, परामर्श और रखरखाव की संपूर्ण सेवाएँ।",
    },
    "services_all": {"en": "All Services", "hi": "सभी सेवाएँ"},
    "services_empty": {"en": "No services published yet.", "hi": "अभी कोई सेवा प्रकाशित नहीं हुई है।"},
    "service_overview": {"en": "Service Overview", "hi": "सेवा का विवरण"},
    "service_highlights": {"en": "Key Highlights", "hi": "प्रमुख विशेषताएँ"},
    "service_enquire_box": {"en": "Enquire About This Service", "hi": "इस सेवा के बारे में पूछें"},
    "service_other": {"en": "Other Services", "hi": "अन्य सेवाएँ"},

    # ---- Products ----
    "products_title": {"en": "Solar Products Catalog", "hi": "सोलर उत्पाद सूची"},
    "products_sub": {
        "en": "Solar panels, inverters, batteries, mounting structures, cables, and accessories.",
        "hi": "सोलर पैनल, इन्वर्टर, बैटरी, माउंटिंग स्ट्रक्चर, केबल और सभी सोलर एक्सेसरीज़।",
    },
    "products_search_ph": {"en": "Search name, brand or model...", "hi": "नाम, ब्रांड या मॉडल खोजें..."},
    "products_all_cats": {"en": "All Categories", "hi": "सभी श्रेणियाँ"},
    "products_empty": {"en": "No matching products found.", "hi": "कोई मिलता-जुलता उत्पाद नहीं मिला।"},
    "product_warranty": {"en": "Warranty", "hi": "वारंटी"},
    "product_specs": {"en": "Technical Specifications", "hi": "तकनीकी विनिर्देश"},
    "avail_in_stock": {"en": "In Stock", "hi": "उपलब्ध (इन स्टॉक)"},
    "avail_available_on_order": {"en": "Available on Order", "hi": "ऑर्डर पर उपलब्ध"},
    "avail_out_of_stock": {"en": "Out of Stock", "hi": "स्टॉक समाप्त"},
    "avail_contact_for_availability": {"en": "Contact for Availability", "hi": "उपलब्धता के लिए संपर्क करें"},
    "product_model": {"en": "Model", "hi": "मॉडल"},

    # ---- Projects ----
    "projects_title": {"en": "Completed Solar Projects", "hi": "पूर्ण सोलर प्रोजेक्ट्स"},
    "projects_sub": {
        "en": "Explore our completed residential, commercial, and industrial solar installations.",
        "hi": "हमारे द्वारा पूरे किए गए घरेलू, व्यावसायिक और औद्योगिक सोलर प्लांट देखें।",
    },
    "projects_empty": {"en": "No projects uploaded yet.", "hi": "अभी कोई प्रोजेक्ट अपलोड नहीं हुआ है।"},
    "projects_no_images": {"en": "No images uploaded for this project yet.", "hi": "इस प्रोजेक्ट की अभी कोई फ़ोटो अपलोड नहीं हुई है।"},
    "project_location": {"en": "Location", "hi": "स्थान"},
    "project_capacity": {"en": "Capacity", "hi": "क्षमता"},
    "project_inst_type": {"en": "Installation Type", "hi": "इंस्टॉलेशन प्रकार"},
    "project_completion": {"en": "Completion", "hi": "पूर्ण होने की तिथि"},
    "project_similar_wa": {"en": "Enquire About Similar System", "hi": "ऐसे ही सिस्टम की जानकारी लें"},
    "cat_residential": {"en": "Residential", "hi": "घरेलू"},
    "cat_commercial": {"en": "Commercial", "hi": "व्यावसायिक"},
    "cat_industrial": {"en": "Industrial", "hi": "औद्योगिक"},
    "cat_agricultural": {"en": "Agricultural", "hi": "कृषि"},
    "cat_other": {"en": "Other", "hi": "अन्य"},
    "inst_on_grid": {"en": "On-Grid", "hi": "ऑन-ग्रिड"},
    "inst_off_grid": {"en": "Off-Grid", "hi": "ऑफ-ग्रिड"},
    "inst_hybrid": {"en": "Hybrid", "hi": "हाइब्रिड"},
    "inst_rooftop": {"en": "Rooftop", "hi": "रूफटॉप"},
    "inst_ground_mounted": {"en": "Ground Mounted", "hi": "ग्राउंड माउंटेड"},

    # ---- Testimonials ----
    "testimonials_title": {"en": "Customer Testimonials", "hi": "ग्राहकों के अनुभव"},
    "testimonials_sub": {
        "en": "Verified feedback approved by our team.",
        "hi": "हमारी टीम द्वारा सत्यापित ग्राहकों की वास्तविक प्रतिक्रिया।",
    },
    "testimonials_empty": {
        "en": "No approved testimonials published yet.",
        "hi": "अभी कोई सत्यापित ग्राहक प्रतिक्रिया प्रकाशित नहीं हुई है।",
    },

    # ---- Solar Calculator ----
    "calc_title": {"en": "Solar Savings Calculator", "hi": "सोलर बचत कैलकुलेटर"},
    "calc_sub": {
        "en": "Estimate recommended solar system size, generation, cost, savings, and payback period.",
        "hi": "अपने बिजली बिल के अनुसार सही सोलर सिस्टम क्षमता, उत्पादन, अनुमानित लागत और बचत जानें।",
    },
    "calc_input_heading": {"en": "Enter Electricity Details", "hi": "अपनी बिजली का विवरण दर्ज करें"},
    "calc_bill_label": {"en": "Monthly Electricity Bill (₹)", "hi": "मासिक बिजली बिल (₹)"},
    "calc_bill_help": {
        "en": "Enter either monthly bill OR monthly consumption units.",
        "hi": "मासिक बिजली बिल या मासिक यूनिट में से कोई एक दर्ज करें।",
    },
    "calc_units_label": {"en": "Monthly Consumption (Units/kWh)", "hi": "मासिक बिजली खपत (यूनिट/kWh)"},
    "calc_tariff_label": {"en": "Electricity Tariff (₹/Unit)", "hi": "बिजली दर (₹ प्रति यूनिट)"},
    "calc_category_label": {"en": "Customer Category", "hi": "ग्राहक श्रेणी"},
    "calc_system_type_label": {"en": "Solar System Type", "hi": "सोलर सिस्टम प्रकार"},
    "calc_location_label": {"en": "City / Town (Optional)", "hi": "शहर / गाँव (वैकल्पिक)"},
    "calc_submit": {"en": "Calculate Solar Estimate", "hi": "सोलर अनुमान निकालें"},
    "calc_result_heading": {"en": "Estimated Solar Recommendation", "hi": "अनुमानित सोलर सुझाव"},
    "calc_system_badge": {"en": "System", "hi": "सिस्टम"},
    "calc_rec_cap": {"en": "Recommended Capacity", "hi": "सुझाई गई क्षमता"},
    "calc_panels": {"en": "Approx. Panels", "hi": "अनुमानित पैनल"},
    "calc_monthly_gen": {"en": "Est. Monthly Units (kWh)", "hi": "अनुमानित मासिक उत्पादन (यूनिट)"},
    "calc_est_cost": {"en": "Est. Installation Cost", "hi": "अनुमानित इंस्टॉलेशन लागत"},
    "calc_monthly_sav": {"en": "Est. Monthly Savings", "hi": "अनुमानित मासिक बचत"},
    "calc_annual_sav": {"en": "Est. Annual Net Savings", "hi": "अनुमानित वार्षिक बचत"},
    "calc_payback": {"en": "Approx. Payback Period", "hi": "अनुमानित वापसी अवधि (Payback)"},
    "calc_years": {"en": "Years", "hi": "वर्ष"},
    "calc_roof_area": {"en": "Approx. Shade-Free Roof Area", "hi": "आवश्यक छाया-रहित छत क्षेत्र"},
    "calc_sqft": {"en": "sq. ft.", "hi": "वर्ग फुट"},
    "calc_get_quote": {"en": "Get Official Quotation", "hi": "आधिकारिक कोटेशन लें"},
    "calc_discuss_wa": {"en": "Discuss on WhatsApp", "hi": "व्हाट्सएप पर चर्चा करें"},
    "calc_empty_heading": {"en": "See Your Estimated Solar Savings", "hi": "अपनी अनुमानित सोलर बचत देखें"},
    "calc_empty_desc": {
        "en": "Enter your monthly electricity bill or unit consumption on the left to calculate a tailored system estimate using our backend calculation engine.",
        "hi": "अपना मासिक बिजली बिल या यूनिट खपत दर्ज करें और अपने लिए उपयुक्त सोलर सिस्टम का अनुमान देखें।",
    },
    "calc_empty_note": {
        "en": "All assumptions are managed transparently by the administrator.",
        "hi": "सभी गणना मानक व्यवस्थापक द्वारा पारदर्शी रूप से नियंत्रित किए जाते हैं।",
    },
    "calc_subsidy_separate": {"en": "Estimated Subsidy (Separate)", "hi": "अनुमानित सब्सिडी (अलग से)"},
    "calc_subsidy_not_eligible": {
        "en": "Estimated PM Surya Ghar CFA: Not Eligible (₹0.00)",
        "hi": "पीएम सूर्य घर सब्सिडी (CFA): पात्र नहीं (₹0.00)",
    },
    "calc_subsidy_important": {
        "en": "Subsidy is an estimate only (NOT a guarantee) and is NOT deducted from the estimated installation cost, savings, or payback shown above.",
        "hi": "सब्सिडी केवल एक अनुमान है (गारंटी नहीं) और इसे ऊपर दी गई अनुमानित लागत, बचत या वापसी अवधि में से नहीं घटाया गया है।",
    },
    "calc_official_portal": {"en": "Official Portal", "hi": "आधिकारिक पोर्टल"},
    "calc_assumptions_lbl": {"en": "Calculation Assumptions", "hi": "गणना के आधार"},
    "calc_pending_verify": {"en": "Pending Verification", "hi": "सत्यापन लंबित"},
    "calc_last_verified": {"en": "Last verified", "hi": "अंतिम सत्यापन"},

    # ---- PM Surya Ghar Subsidy Page ----
    "sub_page_title": {
        "en": "PM Surya Ghar Subsidy & Official Government Resources",
        "hi": "पीएम सूर्य घर सब्सिडी एवं आधिकारिक सरकारी पोर्टल",
    },
    "sub_notice": {"en": "Important Notice", "hi": "महत्वपूर्ण सूचना"},
    "sub_slabs_label": {"en": "Configured Residential CFA Slabs", "hi": "घरेलू सब्सिडी स्लैब (CFA)"},
    "sub_no_com_ind": {
        "en": "No PM Surya Ghar CFA applies to commercial or industrial customers.",
        "hi": "व्यावसायिक या औद्योगिक कनेक्शन पर पीएम सूर्य घर सब्सिडी लागू नहीं होती।",
    },
    "sub_last_verified_lbl": {"en": "Scheme Information Last Verified", "hi": "योजना जानकारी का अंतिम सत्यापन"},
    "sub_pending_admin": {"en": "Pending Admin Verification", "hi": "एडमिन सत्यापन लंबित"},
    "sub_official_resources": {"en": "Official Government Resources", "hi": "आधिकारिक सरकारी पोर्टल एवं लिंक"},
    "sub_safety_warning": {
        "en": "Never share government portal passwords, OTPs, or login credentials with anyone. Always log in directly on official .gov.in websites.",
        "hi": "किसी भी व्यक्ति को अपने सरकारी पोर्टल का पासवर्ड, OTP या लॉगिन जानकारी कभी न दें। हमेशा आधिकारिक .gov.in वेबसाइट पर ही लॉगिन करें।",
    },
    "sub_eligibility": {"en": "Eligibility & Guidelines", "hi": "पात्रता एवं दिशा-निर्देश"},
    "sub_documents": {"en": "Documents Commonly Required", "hi": "आवश्यक दस्तावेज़"},
    "sub_request_guidance": {"en": "Request Subsidy Guidance", "hi": "सब्सिडी मार्गदर्शन लें"},

    # ---- Contact Us ----
    "contact_title": {"en": "Contact Us", "hi": "संपर्क करें"},
    "contact_sub": {
        "en": "for solar enquiries, site visits, or support.",
        "hi": "— सोलर पूछताछ, साइट विज़िट या सहायता के लिए संपर्क करें।",
    },
    "contact_details_heading": {"en": "Business Details", "hi": "व्यापार का विवरण"},
    "contact_address": {"en": "Address", "hi": "पता"},
    "contact_phone": {"en": "Phone", "hi": "फ़ोन"},
    "contact_email": {"en": "Email", "hi": "ईमेल"},
    "contact_hours": {"en": "Business Hours", "hi": "कार्य समय"},
    "contact_wa_btn": {"en": "Message Us on WhatsApp", "hi": "व्हाट्सएप पर संदेश भेजें"},
    "contact_location": {"en": "Our Location", "hi": "हमारा स्थान"},
    "contact_form_heading": {"en": "Send Us a Message", "hi": "हमें संदेश भेजें"},
    "contact_form_sub": {
        "en": "Fill out the form below and our team will respond promptly.",
        "hi": "नीचे दिया गया फ़ॉर्म भरें, हमारी टीम जल्द ही आपसे संपर्क करेगी।",
    },
    "contact_submit": {"en": "Submit Enquiry", "hi": "पूछताछ भेजें"},
    "contact_success": {
        "en": "Thank you! Your message has been submitted. Our team will contact you soon.",
        "hi": "धन्यवाद! आपका संदेश सफलतापूर्वक प्राप्त हो गया है। हमारी टीम शीघ्र आपसे संपर्क करेगी।",
    },
    "contact_rate_limit": {
        "en": "Too many submissions in a short time. Please try again shortly.",
        "hi": "कम समय में बहुत अधिक अनुरोध भेजे गए हैं। कृपया थोड़ी देर बाद प्रयास करें।",
    },

    # ---- Get a Quote ----
    "quote_title": {"en": "Request a Solar Quotation", "hi": "सोलर कोटेशन का अनुरोध करें"},
    "quote_sub": {
        "en": "Share your electricity usage and property details for a customized solar proposal.",
        "hi": "अपने बिजली बिल और स्थान का विवरण साझा करें और उपयुक्त सोलर कोटेशन प्राप्त करें।",
    },
    "quote_submit": {"en": "Submit Quotation Request", "hi": "कोटेशन अनुरोध भेजें"},
    "quote_wa_btn": {"en": "Quick Quote on WhatsApp", "hi": "व्हाट्सएप पर तुरंत कोटेशन"},
    "quote_success": {
        "en": "Thank you! Your quotation request has been received. We will contact you shortly.",
        "hi": "धन्यवाद! आपका कोटेशन अनुरोध प्राप्त हो गया है। हम शीघ्र ही आपसे संपर्क करेंगे।",
    },

    # ---- Shared Form Labels & Placeholders ----
    "lbl_full_name": {"en": "Full Name", "hi": "पूरा नाम"},
    "lbl_phone": {"en": "Phone Number", "hi": "फ़ोन नंबर"},
    "lbl_mobile_wa": {"en": "Mobile / WhatsApp Number", "hi": "मोबाइल / व्हाट्सएप नंबर"},
    "lbl_email_opt": {"en": "Email (Optional)", "hi": "ईमेल (वैकल्पिक)"},
    "lbl_subject": {"en": "Subject", "hi": "विषय"},
    "lbl_message": {"en": "Message", "hi": "संदेश"},
    "lbl_city": {"en": "City / Village", "hi": "शहर / गाँव"},
    "lbl_category": {"en": "Customer Category", "hi": "ग्राहक श्रेणी"},
    "lbl_service": {"en": "Interested Service", "hi": "इच्छित सेवा"},
    "lbl_monthly_bill": {"en": "Monthly Bill (₹)", "hi": "मासिक बिजली बिल (₹)"},
    "lbl_monthly_usage": {"en": "Monthly Usage (Units/kWh)", "hi": "मासिक खपत (यूनिट/kWh)"},
    "lbl_capacity_kw": {"en": "Required Capacity (kW)", "hi": "आवश्यक क्षमता (kW)"},
    "lbl_address_opt": {"en": "Installation Address (Optional)", "hi": "इंस्टॉलेशन पता (वैकल्पिक)"},
    "lbl_additional_msg": {"en": "Additional Details / Message", "hi": "अतिरिक्त विवरण / संदेश"},
    "ph_full_name": {"en": "Your Full Name", "hi": "आपका पूरा नाम"},
    "ph_phone": {"en": "10-digit Mobile Number", "hi": "10 अंकों का मोबाइल नंबर"},
    "ph_email": {"en": "Email Address (Optional)", "hi": "ईमेल पता (वैकल्पिक)"},
    "ph_subject": {"en": "How can we help?", "hi": "हम आपकी क्या मदद कर सकते हैं?"},
    "ph_message": {"en": "Write your enquiry details...", "hi": "अपनी पूछताछ का विवरण लिखें..."},
    "ph_city": {"en": "City / Village", "hi": "शहर / गाँव"},
    "ph_address": {"en": "Installation Address (Optional)", "hi": "इंस्टॉलेशन पता (वैकल्पिक)"},
    "ph_quote_msg": {
        "en": "Any roof details, backup requirements, or questions...",
        "hi": "छत का विवरण, बैकअप आवश्यकता या कोई प्रश्न...",
    },

    # ---- Quick WhatsApp Enquiry Modal ----
    "wa_modal_title": {"en": "Quick WhatsApp Enquiry", "hi": "त्वरित व्हाट्सएप पूछताछ"},
    "wa_modal_desc": {
        "en": "Share your basic details and connect with our solar expert on WhatsApp.",
        "hi": "अपनी बुनियादी जानकारी दें और व्हाट्सएप पर हमारे सोलर विशेषज्ञ से जुड़ें।",
    },
    "wa_lbl_name": {"en": "Customer Name", "hi": "ग्राहक का नाम"},
    "wa_ph_name": {"en": "Enter your full name", "hi": "अपना पूरा नाम लिखें"},
    "wa_lbl_mobile": {"en": "Mobile Number", "hi": "मोबाइल नंबर"},
    "wa_ph_mobile": {"en": "10-digit Indian mobile number", "hi": "10 अंकों का मोबाइल नंबर"},
    "wa_lbl_req": {"en": "Requirement (Optional)", "hi": "आवश्यकता (वैकल्पिक)"},
    "wa_req_ph": {"en": "Select Requirement", "hi": "आवश्यकता चुनें"},
    "wa_req_residential": {"en": "Residential Solar", "hi": "घरेलू सोलर"},
    "wa_req_commercial": {"en": "Commercial Solar", "hi": "व्यावसायिक सोलर"},
    "wa_req_industrial": {"en": "Industrial Solar", "hi": "औद्योगिक सोलर"},
    "wa_req_panel": {"en": "Solar Panel", "hi": "सोलर पैनल"},
    "wa_req_installation": {"en": "Solar Installation", "hi": "सोलर इंस्टॉलेशन"},
    "wa_req_maintenance": {"en": "Solar Maintenance", "hi": "सोलर मेंटेनेंस"},
    "wa_req_calculator": {"en": "Solar Calculator Enquiry", "hi": "सोलर कैलकुलेटर पूछताछ"},
    "wa_req_other": {"en": "Other", "hi": "अन्य"},
    "wa_submit": {"en": "Continue to WhatsApp", "hi": "व्हाट्सएप पर आगे बढ़ें"},
    "wa_saving": {"en": "Saving Enquiry...", "hi": "पूछताछ सहेजी जा रही है..."},
    "wa_safe_note": {"en": "Saved securely before opening WhatsApp.", "hi": "व्हाट्सएप खुलने से पहले आपकी पूछताछ सुरक्षित सहेजी जाती है।"},
    "wa_saved_heading": {"en": "Enquiry saved!", "hi": "पूछताछ सहेज ली गई!"},
    "wa_saved_lead_id": {"en": "Lead ID", "hi": "लीड आईडी"},
    "wa_success_redirect": {
        "en": "Opening WhatsApp with your details. Please tap Send inside WhatsApp.",
        "hi": "आपके विवरण के साथ व्हाट्सएप खुल रहा है। कृपया व्हाट्सएप में Send दबाएँ।",
    },
    "wa_default_greeting": {
        "en": "Hello, I would like to enquire about solar solutions.",
        "hi": "नमस्ते, मैं सोलर समाधान के बारे में जानकारी लेना चाहता/चाहती हूँ।",
    },
    "wa_open_now": {"en": "Open WhatsApp Now", "hi": "अभी व्हाट्सएप खोलें"},
    "wa_err_name": {"en": "Please enter your name.", "hi": "कृपया अपना नाम लिखें।"},
    "wa_err_phone": {"en": "Enter a valid 10-digit Indian mobile number.", "hi": "कृपया सही 10 अंकों का भारतीय मोबाइल नंबर दर्ज करें।"},
    "wa_err_form": {
        "en": "Please enter a valid name and 10-digit mobile number.",
        "hi": "कृपया सही नाम और 10 अंकों का मोबाइल नंबर दर्ज करें।",
    },
    "wa_err_network": {
        "en": "Network error while saving your enquiry. Please check your connection and retry.",
        "hi": "नेटवर्क त्रुटि के कारण पूछताछ सहेजी नहीं जा सकी। कृपया कनेक्शन जांचें और पुनः प्रयास करें।",
    },
    "wa_err_generic": {
        "en": "Could not save your enquiry. Please try again.",
        "hi": "आपकी पूछताछ सहेजी नहीं जा सकी। कृपया पुनः प्रयास करें।",
    },
    "err_403_title": {"en": "Access Denied", "hi": "पहुंच की अनुमति नहीं है"},
    "err_403_desc": {
        "en": "You do not have permission to view this page.",
        "hi": "आपके पास इस पृष्ठ को देखने की अनुमति नहीं है।",
    },
    "err_500_title": {"en": "Something Went Wrong", "hi": "कुछ तकनीकी समस्या हुई"},
    "err_500_desc": {
        "en": "An unexpected error occurred on our server. Please try again shortly.",
        "hi": "सर्वर पर एक अस्थायी त्रुटि हुई है। कृपया थोड़ी देर बाद पुनः प्रयास करें।",
    },
    "home_why_title": {"en": "Why Choose Us", "hi": "हमें क्यों चुनें"},
    "home_benefits_title": {"en": "Benefits of Solar Energy", "hi": "सौर ऊर्जा के लाभ"},
    "home_subsidy_title": {"en": "Government Subsidy Assistance", "hi": "सरकारी सब्सिडी सहायता"},
    "home_testimonials_title": {"en": "What Our Customers Say", "hi": "हमारे ग्राहक क्या कहते हैं"},
    "home_faqs_title": {"en": "Frequently Asked Questions", "hi": "अक्सर पूछे जाने वाले प्रश्न"},
    "home_cta_title": {"en": "Ready to Switch to Clean Solar Energy?", "hi": "क्या आप स्वच्छ सौर ऊर्जा अपनाने के लिए तैयार हैं?"},
    "home_cta_sub": {
        "en": "Contact our team today for a free consultation and customized solar quotation.",
        "hi": "निःशुल्क परामर्श और अपने अनुकूल सोलर कोटेशन के लिए आज ही हमारी टीम से संपर्क करें।",
    },
    "home_cta_btn": {"en": "Get a Free Quote", "hi": "निःशुल्क कोटेशन लें"},
    "home_services_title": {"en": "Our Featured Services", "hi": "हमारी प्रमुख सेवाएँ"},
    "home_products_title": {"en": "Featured Solar Products", "hi": "प्रमुख सोलर उत्पाद"},
    "home_projects_title": {"en": "Completed Solar Projects", "hi": "पूर्ण किए गए सोलर प्रोजेक्ट्स"},
    "home_about_title": {"en": "Trusted Solar Partner in Madhya Pradesh", "hi": "मध्य प्रदेश में विश्वसनीय सोलर पार्टनर"},
    "legal_help_text": {
        "en": "Need clarification on any clause? Contact our team anytime.",
        "hi": "किसी भी बिंदु पर स्पष्टता चाहिए? कभी भी हमारी टीम से संपर्क करें।",
    },
    "legal_all_policies": {"en": "All Policies", "hi": "सभी नीतियाँ"},
    "err_missing_fields": {"en": "Please correct the highlighted errors below.", "hi": "कृपया नीचे दी गई त्रुटियों को सुधारें।"},
    "btn_back_services": {"en": "All Services", "hi": "सभी सेवाएँ"},
    "btn_back_products": {"en": "All Products", "hi": "सभी उत्पाद"},
    "btn_back_projects": {"en": "All Projects", "hi": "सभी प्रोजेक्ट्स"},
    "btn_view_product": {"en": "View Product", "hi": "उत्पाद देखें"},
    "help_title": {"en": "Help & User Guide", "hi": "सहायता एवं उपयोगकर्ता गाइड"},
    "help_sub": {
        "en": "Step-by-step instructions to explore services, estimate savings, check subsidy info, and contact our team.",
        "hi": "सेवाएँ देखने, बचत की गणना करने, सब्सिडी जानकारी और हमसे संपर्क करने की सरल मार्गदर्शिका।",
    },
    # ---- Additional Dynamic Fallbacks & Chrome ----
    "seo_default_title": {
        "en": "Solar Energy Solutions | Dholana, Madhya Pradesh",
        "hi": "सोलर ऊर्जा समाधान | ढोलना, धार, मध्य प्रदेश",
    },
    "biz_type_dealership": {"en": "Solar Dealership", "hi": "सोलर डीलरशिप"},
    "biz_hours_default": {
        "en": "Mon - Sat: 9:00 AM - 7:00 PM",
        "hi": "सोम - शनि: सुबह 9:00 - शाम 7:00 बजे",
    },
    "home_services_sub": {
        "en": "From site assessment and system sizing to installation and ongoing maintenance.",
        "hi": "साइट निरीक्षण और सही सिस्टम चयन से लेकर इंस्टॉलेशन और रखरखाव तक।",
    },
    "home_products_sub": {
        "en": "Quality solar equipment categories configurable directly from our catalog.",
        "hi": "हमारे कैटलॉग से विश्वसनीय सोलर पैनल, इन्वर्टर, बैटरी और अन्य उपकरण।",
    },
    "home_why_sub": {
        "en": "Focused on transparent guidance, dependable components, and responsive local support.",
        "hi": "पारदर्शी मार्गदर्शन, भरोसेमंद उपकरण और स्थानीय स्तर पर त्वरित सहायता।",
    },
    "home_projects_sub": {
        "en": "Completed solar installations across residential, commercial, and industrial segments.",
        "hi": "घरेलू, व्यावसायिक और औद्योगिक श्रेणियों में हमारे पूर्ण किए गए सोलर प्रोजेक्ट्स।",
    },
    "home_benefits_sub": {
        "en": "Clean, silent, and dependable rooftop energy for long-term savings.",
        "hi": "लंबी अवधि की बचत के लिए स्वच्छ, शांत और विश्वसनीय सौर ऊर्जा।",
    },
    "home_testimonials_sub": {
        "en": "Verified experiences shared by our solar customers.",
        "hi": "हमारे संतुष्ट ग्राहकों के सत्यापित अनुभव।",
    },
    "home_faqs_sub": {
        "en": "Quick answers to common questions about solar systems and installation.",
        "hi": "सोलर सिस्टम और इंस्टॉलेशन से जुड़े सामान्य प्रश्नों के सरल उत्तर।",
    },
    # ---- Calculator Form Fields & Choices ----
    "calc_ph_bill": {"en": "e.g., 3500", "hi": "जैसे 3500"},
    "calc_ph_units": {"en": "e.g., 450", "hi": "जैसे 450"},
    "calc_ph_city": {"en": "City / Town (Optional)", "hi": "शहर / गाँव (वैकल्पिक)"},
    "calc_err_required": {
        "en": "Please enter either your monthly electricity bill or monthly consumption (units/kWh).",
        "hi": "कृपया अपना मासिक बिजली बिल या मासिक खपत (यूनिट/kWh) में से कम से कम एक दर्ज करें।",
    },
    "sys_on_grid_long": {"en": "On-Grid (Grid-Tied)", "hi": "ऑन-ग्रिड (ग्रिड से जुड़ा)"},
    "sys_off_grid_long": {"en": "Off-Grid (With Battery)", "hi": "ऑफ-ग्रिड (बैटरी सहित)"},
    "sys_hybrid_long": {"en": "Hybrid (Grid + Battery)", "hi": "हाइब्रिड (ग्रिड + बैटरी)"},
    # ---- Subsidy Page Missing Labels ----
    "sub_heading_default": {
        "en": "Government Solar Subsidy Assistance",
        "hi": "सरकारी सोलर सब्सिडी सहायता",
    },
    "sub_subtitle_default": {
        "en": "Information on applicable government rooftop solar schemes, eligibility requirements, and official application portals.",
        "hi": "लागू सरकारी रूफटॉप सोलर योजनाओं, पात्रता नियमों और आधिकारिक आवेदन पोर्टल की जानकारी।",
    },
    "sub_overview_heading": {"en": "Overview", "hi": "योजना का परिचय"},
    "sub_overview_default": {
        "en": "We provide assistance with documentation and guidance regarding applicable government solar subsidy schemes. Eligibility, applicable subsidy amounts, and disbursement timelines are strictly governed by official central and state government policies.",
        "hi": "हम लागू सरकारी सोलर सब्सिडी योजनाओं के लिए दस्तावेज़ और मार्गदर्शन में सहायता प्रदान करते हैं। पात्रता, लागू सब्सिडी राशि और भुगतान समयसीमा पूरी तरह केंद्र एवं राज्य सरकार के आधिकारिक नियमों के अधीन होती है।",
    },
    "sub_verified_details_heading": {"en": "Verified Scheme Details", "hi": "सत्यापित योजना विवरण"},
    "sub_status_updates_pending": {"en": "Updates Pending", "hi": "अपडेट लंबित"},
    "sub_status_open": {"en": "Applications Open", "hi": "आवेदन खुले हैं"},
    "sub_status_paused": {"en": "Temporarily Paused", "hi": "अस्थायी रूप से रुका हुआ"},
    "sub_status_limited": {"en": "Limited Slots", "hi": "सीमित स्लॉट"},
    "calc_disclaimer_hi": {
        "en": "These calculations are estimates only. Actual generation, savings, installation cost, and payback depend on location, roof direction, shading, electricity tariff, equipment, system design, and actual performance.",
        "hi": "ये गणनाएँ केवल अनुमानित हैं। वास्तविक बिजली उत्पादन, बचत, इंस्टॉलेशन लागत और पेबैक अवधि आपके स्थान, छत की दिशा, छाया, बिजली दर, उपकरण, सिस्टम डिज़ाइन और वास्तविक प्रदर्शन पर निर्भर करती है।",
    },
    "calc_elig_res_ongrid": {
        "en": "Indicative estimate for eligible Residential On-Grid system.",
        "hi": "पात्र घरेलू ऑन-ग्रिड (Residential On-Grid) सिस्टम के लिए अनुमानित सब्सिडी। अंतिम स्वीकृति सरकारी नियमों, DISCOM सत्यापन और पात्रता के अधीन है।",
    },
    "calc_elig_not_res": {
        "en": "PM Surya Ghar CFA is only applicable to eligible residential rooftop connections.",
        "hi": "पीएम सूर्य घर सब्सिडी (CFA) केवल पात्र घरेलू रूफटॉप कनेक्शन के लिए लागू है। व्यावसायिक या औद्योगिक कनेक्शन इसके लिए पात्र नहीं हैं।",
    },
    "calc_elig_not_ongrid": {
        "en": "PM Surya Ghar CFA applies to grid-connected (On-Grid) rooftop solar systems.",
        "hi": "पीएम सूर्य घर सब्सिडी (CFA) केवल ग्रिड-कनेक्टेड (On-Grid) रूफटॉप सोलर सिस्टम पर लागू होती है।",
    },
    "sub_qa_apply": {"en": "Apply for Subsidy", "hi": "सब्सिडी के लिए आवेदन"},
    "sub_qa_vendors": {"en": "Check Registered Vendors", "hi": "पंजीकृत वेंडर देखें"},
    "sub_qa_guidelines": {"en": "Scheme Guidelines", "hi": "योजना दिशा-निर्देश"},
    "sub_qa_announcements": {"en": "Latest Announcements", "hi": "नवीनतम घोषणाएँ"},
    "sub_open_portal": {"en": "Open Official Portal", "hi": "आधिकारिक पोर्टल खोलें"},
    "sub_no_deeplink": {"en": "No verified direct deep link configured. Check on", "hi": "सीधा सत्यापित लिंक उपलब्ध नहीं है। यहाँ देखें:"},
    "sub_external_note": {"en": "External Government of India websites — separate from", "hi": "भारत सरकार की बाहरी आधिकारिक वेबसाइटें — इससे अलग:"},
    "sub_external_badge": {"en": "External .gov.in Portals", "hi": "आधिकारिक .gov.in पोर्टल"},
    "sub_verified_badge": {"en": "Verified", "hi": "सत्यापित"},
    "sub_visit": {"en": "Visit", "hi": "वेबसाइट खोलें"},
    "sub_no_resources": {"en": "No official government resources published yet.", "hi": "अभी कोई आधिकारिक सरकारी संसाधन प्रकाशित नहीं हुआ है।"},
    "sub_slabs_cap_note": {"en": "1 kW: ₹30,000 | 2 kW: ₹60,000 | 3 kW & above: max ₹78,000", "hi": "1 kW: ₹30,000 | 2 kW: ₹60,000 | 3 kW एवं अधिक: अधिकतम ₹78,000"},
    "sub_disclaimer_hi": {
        "en": "Subsidy availability, eligibility criteria, approved amounts, and disbursement are solely subject to current government rules and approvals. This estimate is not a guarantee and is never deducted from quotation payable amounts.",
        "hi": "सब्सिडी की उपलब्धता, पात्रता मानदंड, स्वीकृत राशि और भुगतान पूरी तरह वर्तमान सरकारी नियमों एवं अनुमोदन के अधीन है। यह केवल अनुमान है, गारंटी नहीं, और इसे कोटेशन की देय राशि से कभी नहीं घटाया जाता।",
    },
    "sub_elig_1": {
        "en": "Applicable to eligible residential rooftop solar installations as per official PM Surya Ghar guidelines.",
        "hi": "आधिकारिक पीएम सूर्य घर दिशा-निर्देशों के अनुसार पात्र घरेलू रूफटॉप सोलर इंस्टॉलेशन पर लागू।",
    },
    "sub_elig_2": {
        "en": "Commercial and industrial connections are not eligible for PM Surya Ghar CFA.",
        "hi": "व्यावसायिक और औद्योगिक कनेक्शन पीएम सूर्य घर सब्सिडी (CFA) के लिए पात्र नहीं हैं।",
    },
    "gov_res_1_title": {"en": "PM Surya Ghar National Portal", "hi": "पीएम सूर्य घर राष्ट्रीय पोर्टल"},
    "gov_res_1_org": {"en": "Government of India — National Rooftop Solar Portal", "hi": "भारत सरकार — राष्ट्रीय रूफटॉप सोलर पोर्टल"},
    "gov_res_1_desc": {"en": "Official national portal for PM Surya Ghar: Muft Bijli Yojana information, online applications, and official scheme services.", "hi": "पीएम सूर्य घर: मुफ्त बिजली योजना की जानकारी, ऑनलाइन आवेदन और आधिकारिक सेवाओं के लिए राष्ट्रीय पोर्टल।"},
    "gov_res_2_title": {"en": "MNRE Official Website", "hi": "MNRE आधिकारिक वेबसाइट"},
    "gov_res_2_org": {"en": "Ministry of New and Renewable Energy (MNRE), Government of India", "hi": "नवीन और नवीकरणीय ऊर्जा मंत्रालय (MNRE), भारत सरकार"},
    "gov_res_2_desc": {"en": "Official ministry website publishing renewable energy policies, notifications, and rooftop solar scheme guidelines.", "hi": "नवीकरणीय ऊर्जा नीतियों, अधिसूचनाओं और रूफटॉप सोलर दिशा-निर्देशों के लिए मंत्रालय की आधिकारिक वेबसाइट।"},
    "gov_res_3_title": {"en": "PIB Government Announcements", "hi": "PIB सरकारी घोषणाएँ"},
    "gov_res_3_org": {"en": "Press Information Bureau (PIB), Government of India", "hi": "पत्र सूचना कार्यालय (PIB), भारत सरकार"},
    "gov_res_3_desc": {"en": "Official press releases and latest Government of India announcements.", "hi": "भारत सरकार की आधिकारिक प्रेस विज्ञप्तियाँ और नवीनतम घोषणाएँ।"},
    "gov_res_4_title": {"en": "MyScheme — PM Surya Ghar", "hi": "MyScheme — पीएम सूर्य घर"},
    "gov_res_4_org": {"en": "MyScheme, Government of India", "hi": "MyScheme, भारत सरकार"},
    "gov_res_4_desc": {"en": "Official government scheme discovery page summarizing PM Surya Ghar: Muft Bijli Yojana details and eligibility.", "hi": "पीएम सूर्य घर: मुफ्त बिजली योजना के विवरण और पात्रता का सरकारी सारांश पृष्ठ।"},
    "gov_res_5_title": {"en": "UMANG", "hi": "UMANG पोर्टल"},
    "gov_res_5_org": {"en": "National e-Governance Division (NeGD), Government of India", "hi": "राष्ट्रीय ई-गवर्नेंस प्रभाग (NeGD), भारत सरकार"},
    "gov_res_5_desc": {"en": "Unified government platform providing access to eligible central and state government e-services.", "hi": "केंद्र और राज्य सरकार की ई-सेवाओं तक पहुँचने का एकीकृत सरकारी प्लेटफॉर्म।"},

    # ---- Legal Pages ----
    "legal_privacy_sub": {
        "en": "How we collect, use, and protect your personal information.",
        "hi": "हम आपकी व्यक्तिगत जानकारी कैसे एकत्र, उपयोग और सुरक्षित रखते हैं।",
    },
    "legal_terms_sub": {
        "en": "Terms governing your use of our website, tools, and solar services.",
        "hi": "हमारी वेबसाइट, टूल्स और सोलर सेवाओं के उपयोग से संबंधित नियम एवं शर्तें।",
    },
    "legal_disclaimer_sub": {
        "en": "Important notices regarding solar estimates, subsidies, and website information.",
        "hi": "सोलर अनुमान, सब्सिडी और वेबसाइट जानकारी के संबंध में महत्वपूर्ण सूचना।",
    },
    "legal_last_updated": {"en": "Last Updated", "hi": "अंतिम अपडेट"},
    "legal_on_this_page": {"en": "On This Page", "hi": "इस पृष्ठ पर"},
    "legal_questions": {"en": "Questions about this page?", "hi": "क्या इस नीति के बारे में कोई प्रश्न है?"},
    "legal_updating": {
        "en": "Content is being updated by the site administrator.",
        "hi": "यह सामग्री शीघ्र ही अपडेट की जाएगी।",
    },

    # ---- Error Pages ----
    "err_404_title": {"en": "Page Not Found", "hi": "पृष्ठ नहीं मिला"},
    "err_404_desc": {
        "en": "The page you are looking for may have been moved or is temporarily unavailable.",
        "hi": "आप जिस पृष्ठ को खोज रहे हैं वह उपलब्ध नहीं है या हटाया जा चुका है।",
    },
    "err_back_home": {"en": "Back to Home", "hi": "होम पेज पर जाएँ"},
}

NAV_URL_TO_KEY = {
    "/": "nav_home",
    "/about/": "nav_about",
    "/services/": "nav_services",
    "/products/": "nav_products",
    "/projects/": "nav_projects",
    "/calculator/": "nav_calculator",
    "/subsidy/": "nav_subsidy",
    "/testimonials/": "nav_testimonials",
    "/contact/": "nav_contact",
    "/get-a-quote/": "nav_quote",
    "/help/": "nav_help",
}

MODULE_KEY_TO_NAV_KEY = {
    "services": "nav_services",
    "products": "nav_products",
    "projects": "nav_projects",
    "calculator": "nav_calculator",
    "subsidy": "nav_subsidy",
    "testimonials": "nav_testimonials",
    "contact": "nav_contact",
    "quote": "nav_quote",
}


def normalize_lang(lang: str | None) -> str:
    code = (lang or "en").strip().lower()
    if code.startswith("hi"):
        return "hi"
    return "en"


def tr(key: str, lang: str = "en", default: str | None = None) -> str:
    """Lookup a localized UI string with clean English fallback."""
    code = normalize_lang(lang)
    entry = TRANSLATIONS.get(key)
    if not entry:
        return default if default is not None else key
    return entry.get(code) or entry.get("en") or (default if default is not None else key)


def localize_nav_label(item, lang: str = "en") -> str:
    """Return Hindi label from item.label_hi (or built-in nav catalog) when lang=='hi', else item.label."""
    if normalize_lang(lang) != "hi":
        return item.label
    label_hi = (getattr(item, "label_hi", "") or "").strip()
    if label_hi:
        return label_hi
    key = NAV_URL_TO_KEY.get((item.url or "").strip()) or MODULE_KEY_TO_NAV_KEY.get(item.module_key or "")
    if key:
        return tr(key, "hi", item.label)
    return item.label


def localized_path(path: str, lang: str = "en") -> str:
    """Convert any public path to its /en/... or /hi/... equivalent preserving structure."""
    clean = path or "/"
    if not clean.startswith("/"):
        return clean
    # Do not prefix admin / dashboard / static / media / API routes
    skip_prefixes = ("/dashboard/", "/accounts/", "/django-admin/", "/static/", "/media/", "/api/", "/q/", "/sitemap.xml", "/robots.txt")
    if any(clean.startswith(p) for p in skip_prefixes):
        return clean
    # Strip existing /en or /hi prefix
    stripped = clean
    if clean == "/en" or clean == "/hi":
        stripped = "/"
    elif clean.startswith("/en/"):
        stripped = clean[3:]
    elif clean.startswith("/hi/"):
        stripped = clean[3:]
    if not stripped.startswith("/"):
        stripped = "/" + stripped
    code = normalize_lang(lang)
    if code == "hi":
        return "/hi" + stripped if stripped != "/" else "/hi/"
    return "/en" + stripped if stripped != "/" else "/en/"


def strip_lang_prefix(path: str) -> str:
    clean = path or "/"
    if clean == "/en" or clean == "/hi":
        return "/"
    if clean.startswith("/en/"):
        return clean[3:]
    if clean.startswith("/hi/"):
        return clean[3:]
    return clean


SPEC_KEY_HI = {
    "wattage": "वॉटेज (क्षमता)",
    "cell type": "सेल प्रकार",
    "panel type": "पैनल प्रकार",
    "efficiency": "दक्षता (एफिशिएंसी)",
    "maximum voltage": "अधिकतम वोल्टेज",
    "maximum current": "अधिकतम करंट",
    "rated power": "रेटेड पावर",
    "inverter type": "इन्वर्टर प्रकार",
    "rated voltage": "रेटेड वोल्टेज",
    "output voltage": "आउटपुट वोल्टेज",
    "frequency": "आवृत्ति (फ़्रीक्वेंसी)",
    "battery compatibility": "बैटरी अनुकूलता",
    "display": "डिस्प्ले",
    "application": "उपयोग",
    "capacity": "क्षमता",
    "battery type": "बैटरी प्रकार",
    "nominal voltage": "नॉमिनल वोल्टेज",
    "technology": "तकनीक",
    "maintenance": "रखरखाव",
    "installation": "इंस्टॉलेशन",
    "type": "प्रकार",
    "battery voltage": "बैटरी वोल्टेज",
    "output": "आउटपुट",
    "material": "सामग्री",
    "finish": "फिनिश",
    "compatibility": "अनुकूलता",
    "design": "डिज़ाइन",
    "size": "आकार",
    "voltage rating": "वोल्टेज रेटिंग",
    "insulation": "इंसुलेशन",
    "uv resistant": "UV प्रतिरोधी",
    "protection": "सुरक्षा",
    "set": "सेट",
    "enclosure": "एनक्लोज़र",
    "voltage": "वोल्टेज",
}

UNIT_HI = {
    "piece": "पीस",
    "set": "सेट",
    "meter": "मीटर",
    "pair": "जोड़ी",
    "unit": "यूनिट",
    "kw": "kW",
}

PROJECT_CAPTION_HI = {
    "5kw residential rooftop solar installation": "5kW घरेलू रूफटॉप सोलर इंस्टॉलेशन",
    "3kw residential rooftop solar installation": "3kW घरेलू रूफटॉप सोलर इंस्टॉलेशन",
    "alt: close-up view of solar panel cells": "सोलर पैनल सेल्स का नज़दीकी दृश्य",
    "close-up view of solar panel cells": "सोलर पैनल सेल्स का नज़दीकी दृश्य",
    "inventer": "सोलर इन्वर्टर",
    "inverter": "सोलर इन्वर्टर",
    "holder stand": "माउंटिंग स्टैंड",
    "pannel": "सोलर पैनल",
    "panel": "सोलर पैनल",
    "rooftop": "रूफटॉप सोलर सेटअप",
    "agrisolar": "कृषि सोलर सिस्टम",
    "industrialsolar": "औद्योगिक सोलर प्लांट",
}

SUBSIDY_LINE_HI = {
    # scheme_details
    "- subsidy of ₹30,000 per kw for the first 2 kw.": "- पहले 2 kW के लिए ₹30,000 प्रति kW की सब्सिडी।",
    "- additional subsidy of ₹18,000 for the third kw.": "- तीसरे kW के लिए ₹18,000 की अतिरिक्त सब्सिडी।",
    "- maximum subsidy of ₹78,000 for systems of 3 kw and above.": "- 3 kW और उससे अधिक के सिस्टम पर अधिकतम ₹78,000 की सब्सिडी।",
    "- subsidy is applicable to eligible residential consumers.": "- सब्सिडी पात्र घरेलू बिजली उपभोक्ताओं के लिए लागू है।",
    "- applications must be submitted through the official pm surya ghar national portal.": "- आवेदन आधिकारिक पीएम सूर्य घर राष्ट्रीय पोर्टल के माध्यम से जमा किया जाना चाहिए।",
    "- consumers must select an eligible registered vendor.": "- उपभोक्ताओं को एक पात्र पंजीकृत वेंडर का चयन करना होगा।",
    "- final subsidy approval and disbursement are subject to government guidelines and discom verification.": "- अंतिम सब्सिडी स्वीकृति और भुगतान सरकारी दिशा-निर्देशों तथा DISCOM सत्यापन के अधीन है।",
    # eligibility_criteria
    "1. the applicant must be a residential electricity consumer.": "1. आवेदक एक घरेलू बिजली उपभोक्ता होना चाहिए।",
    "2. the applicant must have a valid electricity connection with the local discom.": "2. आवेदक के पास स्थानीय DISCOM का वैध बिजली कनेक्शन होना चाहिए।",
    "3. the rooftop solar system must be grid-connected.": "3. रूफटॉप सोलर सिस्टम ग्रिड-कनेक्टेड (On-Grid) होना चाहिए।",
    "4. the applicant must apply through the official pm surya ghar national portal.": "4. आवेदक को आधिकारिक पीएम सूर्य घर राष्ट्रीय पोर्टल पर आवेदन करना होगा।",
    "5. installation must be completed through an eligible registered vendor.": "5. इंस्टॉलेशन किसी पात्र पंजीकृत वेंडर द्वारा पूरा किया जाना चाहिए।",
    "6. the installation must comply with applicable government technical and scheme requirements.": "6. इंस्टॉलेशन लागू सरकारी तकनीकी और योजना मानकों के अनुरूप होना चाहिए।",
    "7. the applicant must complete the required inspection and documentation process.": "7. आवेदक को आवश्यक निरीक्षण और दस्तावेज़ीकरण प्रक्रिया पूरी करनी होगी।",
    # required_documents
    "1. latest electricity bill.": "1. नवीनतम बिजली बिल।",
    "2. electricity consumer account number.": "2. बिजली उपभोक्ता खाता संख्या (Consumer Number)।",
    "3. registered mobile number.": "3. पंजीकृत मोबाइल नंबर।",
    "4. email address.": "4. ईमेल पता।",
    "5. bank account details.": "5. बैंक खाता विवरण।",
    "6. cancelled cheque or required bank proof.": "6. कैंसिल्ड चेक या आवश्यक बैंक प्रमाण।",
    "7. other documents requested by the official portal or discom during the application process.": "7. आवेदन प्रक्रिया के दौरान आधिकारिक पोर्टल या DISCOM द्वारा मांगे गए अन्य दस्तावेज़।",
    "note: actual document requirements may vary depending on the application stage and official portal instructions.": "नोट: वास्तविक दस्तावेज़ों की आवश्यकता आवेदन चरण और आधिकारिक पोर्टल के निर्देशों के अनुसार बदल सकती है।",
}


def translate_spec_key(key: str, lang: str = "en") -> str:
    clean = str(key or "").strip().strip('"').strip("'")
    if normalize_lang(lang) != "hi":
        return clean
    return SPEC_KEY_HI.get(clean.lower(), clean)


def translate_unit(unit: str, lang: str = "en") -> str:
    clean = str(unit or "unit").strip()
    if normalize_lang(lang) != "hi":
        return clean
    return UNIT_HI.get(clean.lower(), clean)


def translate_caption(caption: str, lang: str = "en") -> str:
    clean = str(caption or "").strip()
    if normalize_lang(lang) != "hi":
        return clean
    return PROJECT_CAPTION_HI.get(clean.lower(), clean)


def translate_subsidy_line(line: str, lang: str = "en") -> str:
    clean = str(line or "").strip()
    if normalize_lang(lang) != "hi" or not clean:
        return clean
    return SUBSIDY_LINE_HI.get(clean.lower(), clean)


WA_REQ_HI = {
    "residential solar": "घरेलू सोलर",
    "commercial solar": "व्यावसायिक सोलर",
    "industrial solar": "औद्योगिक सोलर",
    "solar panel": "सोलर पैनल",
    "solar installation": "सोलर इंस्टॉलेशन",
    "solar maintenance": "सोलर मेंटेनेंस",
    "solar calculator enquiry": "सोलर कैलकुलेटर पूछताछ",
    "other": "अन्य",
}


def translate_wa_requirement(req: str, lang: str = "en") -> str:
    clean = str(req or "").strip()
    if normalize_lang(lang) != "hi" or not clean:
        return clean
    return WA_REQ_HI.get(clean.lower(), clean)


PLACE_HI = {
    "dhar": "धार",
    "madhya pradesh": "मध्य प्रदेश",
    "dholana": "ढोलना",
    "barnagar": "बड़नगर",
    "badnawar": "बदनावर",
    "indore": "इंदौर",
    "ujjain": "उज्जैन",
    "india": "भारत",
}


def translate_place(name: str, lang: str = "en") -> str:
    clean = str(name or "").strip()
    if normalize_lang(lang) != "hi" or not clean:
        return clean
    return PLACE_HI.get(clean.lower(), clean)
