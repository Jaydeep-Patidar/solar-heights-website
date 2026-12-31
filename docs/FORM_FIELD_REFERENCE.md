# Complete Form Field Reference — SOLAR HEIGHTS

> **Generated:** 30 December 2026 | **Total Forms Documented:** 37 | **Total Fields Documented:** 363

Har implemented form aur uske har field ki detail neeche di gayi hai (Simple Hinglish + exact English labels).

### Common Upload & Input Rules
- **Image Uploads (Logo, Favicon, Hero, About, Services, Products, Projects, Avatar, Signature):** JPG, JPEG, PNG, WEBP, GIF ya SVG | Max size: **5 MB**.
- **Date Format:** `YYYY-MM-DD` (browser date picker available).
- **Phone / WhatsApp:** `7–15` digits (10-digit Indian numbers auto-format to `91XXXXXXXXXX` for WhatsApp).
- **Security:** Sabhi forms me CSRF protection active hai; public forms par hidden honeypot (`website`) + rate limit active hai.

## 1. `LoginForm` (`apps.accounts.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Username (`username`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Password (`password`) | Required | Password | - | Standard Django validation. | `Sample value` |

## 2. `ProfileForm` (`apps.accounts.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| First name (`first_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Last name (`last_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Email address (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Phone (`phone`) | Optional | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Designation (`designation`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Avatar (`avatar`) | Optional | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |

## 3. `UserCreateForm` (`apps.accounts.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Username (`username`) | Required | Text | - | Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only. | `Sample value` |
| First name (`first_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Last name (`last_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Email address (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Phone (`phone`) | Optional | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Designation (`designation`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Role (`role`) | Required | Dropdown | Default: `sales_staff` / Options: Super Admin, Admin, Content Manager, Sales Staff | Standard Django validation. | `Sample value` |
| Active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Designates whether this user should be treated as active. Unselect this instead of deletin | `Sample value` |
| Password (`password1`) | Required | Password | - | <ul><li>Your password can’t be too similar to your other personal information.</li><li>You | `Sample value` |
| Password confirmation (`password2`) | Required | Password | - | Enter the same password as before, for verification. | `Sample value` |

## 4. `UserUpdateForm` (`apps.accounts.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Username (`username`) | Required | Text | - | Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only. | `Sample value` |
| First name (`first_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Last name (`last_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Email address (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Phone (`phone`) | Optional | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Designation (`designation`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Role (`role`) | Required | Dropdown | Default: `sales_staff` / Options: Super Admin, Admin, Content Manager, Sales Staff | Standard Django validation. | `Sample value` |
| Active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Designates whether this user should be treated as active. Unselect this instead of deletin | `Sample value` |
| Avatar (`avatar`) | Optional | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| New Password (`new_password`) | Optional | Password | - | Leave blank to keep existing password. | `Sample value` |

## 5. `BrandingSettingsForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Logo (`logo`) | Optional | File / Image Upload | - | Valid image (JPG/PNG/WEBP/GIF/SVG), max 5 MB. | `Sample value` |
| Favicon (`favicon`) | Optional | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| Hero image (`hero_image`) | Optional | File / Image Upload | - | Standard Django validation. | `Sample value` |
| About image (`about_image`) | Optional | File / Image Upload | - | Standard Django validation. | `Sample value` |
| Primary color (`primary_color`) | Required | Text | Default: `#0B3D5E` | Standard Django validation. | `#600B30` |
| Secondary color (`secondary_color`) | Required | Text | Default: `#F4B400` | Standard Django validation. | `#D7E41B` |
| Accent color (`accent_color`) | Required | Text | Default: `#1B6B50` | Standard Django validation. | `Sample value` |
| Text color (`text_color`) | Required | Text | Default: `#1F2937` | Standard Django validation. | `Sample value` |
| Background color (`background_color`) | Required | Text | Default: `#FFFFFF` | Standard Django validation. | `Sample value` |

## 6. `BusinessSettingsForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Business name (`business_name`) | Required | Text | Default: `[BUSINESS NAME]` | Standard Django validation. | `SOLAR HIGHTS` |
| Tagline (`tagline`) | Optional | Text | Default: `Reliable Solar Energy Solutions for Home` | Standard Django validation. | `Sample value` |
| Primary business type (`primary_business_type`) | Optional | Dropdown | Options: Solar Dealership, Solar Installation Company, Solar Distributor, Solar Manufacturer, Solar EPC Company, Solar Consultant... | Standard Django validation. | `Sample value` |
| Enabled business types (`enabled_business_types`) | Optional | Multi-Checkbox | Options: Solar Dealership, Solar Installation Company, Solar Distributor, Solar Manufacturer, Solar EPC Company, Solar Consultant... | Standard Django validation. | `Sample value` |
| Short description (`short_description`) | Optional | Multi-line Text | Default: `Providing solar products, consultation, ` | Standard Django validation. | `Sample value` |
| About intro (`about_intro`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Mission (`mission`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Vision (`vision`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Values (`values`) | Optional | Multi-line Text | - | Enter one value per line or short paragraphs. | `Sample value` |
| Expertise (`expertise`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Service coverage (`service_coverage`) | Optional | Text | Default: `Dholana, Barnagar Road & surrounding reg` | Standard Django validation. | `Sample value` |
| Phone number (`phone_number`) | Required | Text | Default: `8959229474` | 7–15 digits; letters rejected. | `8959229474` |
| Alternate phone (`alternate_phone`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Whatsapp number (`whatsapp_number`) | Required | Text | Default: `8959229474` | 7–15 digits; auto-prefixed with 91 if 10 digits. | `8959229474` |
| Email (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Address (`address`) | Required | Multi-line Text | Default: `Dholana, Barnagar Road, Madhya Pradesh, ` | Standard Django validation. | `Sample value` |
| City (`city`) | Required | Text | Default: `Dholana` | Standard Django validation. | `Dholana` |
| State (`state`) | Required | Text | Default: `Madhya Pradesh` | Standard Django validation. | `Madhya Pradesh` |
| Country (`country`) | Required | Text | Default: `India` | Standard Django validation. | `India` |
| Pincode (`pincode`) | Optional | Text | - | Standard Django validation. | `454001` |
| Business hours (`business_hours`) | Required | Text | Default: `Mon - Sat: 9:00 AM - 7:00 PM` | Standard Django validation. | `Sample value` |
| Google Maps Embed Url (`google_maps_embed_url`) | Optional | Text | - | Accepts embed URL or <iframe>; rejects non-embed share links. | `https://www.google.com/maps/embed?pb=...` |
| Website url (`website_url`) | Optional | URL (https://) | - | Will be updated when client domain is active. | `Sample value` |
| Gstin (`gstin`) | Optional | Text | - | Enter only if registered and verified. | `Sample value` |
| Gstin verified (`gstin_verified`) | Optional | Checkbox / Switch | Default: `False` | Only display GSTIN on website/PDF when checked. | `Sample value` |
| Facebook url (`facebook_url`) | Optional | URL (https://) | - | Standard Django validation. | `Sample value` |
| Instagram url (`instagram_url`) | Optional | URL (https://) | - | Standard Django validation. | `Sample value` |
| Youtube url (`youtube_url`) | Optional | URL (https://) | - | Standard Django validation. | `Sample value` |
| Linkedin url (`linkedin_url`) | Optional | URL (https://) | - | Standard Django validation. | `Sample value` |
| Twitter url (`twitter_url`) | Optional | URL (https://) | - | Standard Django validation. | `Sample value` |
| Header cta label (`header_cta_label`) | Required | Text | Default: `Get a Quote` | Standard Django validation. | `Sample value` |
| Footer about text (`footer_about_text`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Footer copyright text (`footer_copyright_text`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Whatsapp default message (`whatsapp_default_message`) | Required | Text | Default: `Hello, I would like to enquire about sol` | Standard Django validation. | `Sample value` |
| Floating whatsapp enabled (`floating_whatsapp_enabled`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Privacy policy (`privacy_policy`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Terms and conditions (`terms_and_conditions`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Disclaimer (`disclaimer`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |

## 7. `BusinessTypeForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Name (`name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Is custom (`is_custom`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Is active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 8. `EmailSettingsForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Is enabled (`is_enabled`) | Optional | Checkbox / Switch | Default: `False` | Enable only after filling valid SMTP server credentials. | `Sample value` |
| Smtp host (`smtp_host`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Smtp port (`smtp_port`) | Required | Number | Default: `587` | Standard Django validation. | `587` |
| Smtp username (`smtp_username`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Smtp password (`smtp_password`) | Optional | Password | - | Standard Django validation. | `Sample value` |
| Use tls (`use_tls`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Use ssl (`use_ssl`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| From email (`from_email`) | Optional | Email | - | Standard Django validation. | `noreply@yourdomain.com` |
| Admin notification email (`admin_notification_email`) | Optional | Email | - | Receives enquiry alerts when SMTP is enabled. | `owner@yourdomain.com` |

## 9. `GovernmentResourceForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Title (`title`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Organization name (`organization_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Url (`url`) | Required | URL (https://) | - | Must start with https:// for government resources. | `Sample value` |
| Resource type (`resource_type`) | Required | Dropdown | Default: `portal` / Options: Apply for Subsidy, Check Registered Vendors, Scheme Guidelines, Latest Announcements, Official Government Portal, Other Official Resource | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Is verified (`is_verified`) | Optional | Checkbox / Switch | Default: `False` | Check ONLY after verifying the destination URL directly matches the stated official servic | `Sample value` |
| Last verified date (`last_verified_date`) | Optional | Date (YYYY-MM-DD) | - | Required before marking scheme/resource verified. | `Sample value` |
| Is active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 10. `HomepageSectionForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Title (`title`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Subtitle (`subtitle`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Content (`content`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Cta text (`cta_text`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Cta url (`cta_url`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Secondary cta text (`secondary_cta_text`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Secondary cta url (`secondary_cta_url`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Related module key (`related_module_key`) | Optional | Text | - | Hide automatically when this module is disabled. | `Sample value` |
| Is visible (`is_visible`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 11. `NavigationItemForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Label (`label`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Url (`url`) | Required | Text | - | Must start with https:// for government resources. | `Sample value` |
| Location (`location`) | Required | Dropdown | Default: `header` / Options: Header Menu, Footer Quick Links | Standard Django validation. | `Sample value` |
| Module key (`module_key`) | Optional | Text | - | Optional module key; item hides automatically when module is disabled. | `Sample value` |
| Open in new tab (`open_in_new_tab`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Is visible (`is_visible`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 12. `SubsidyContentForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Scheme name (`scheme_name`) | Required | Text | Default: `PM Surya Ghar: Muft Bijli Yojana` | Standard Django validation. | `Sample value` |
| Heading (`heading`) | Required | Text | Default: `PM Surya Ghar: Muft Bijli Yojana` | Standard Django validation. | `Sample value` |
| Scheme status (`scheme_status`) | Required | Dropdown | Default: `updates_pending` / Options: Applications Open, Temporarily Paused, Limited Slots, Updates Pending | Never display outdated status as open. Admin must verify before publishing updates. | `Sample value` |
| Subtitle (`subtitle`) | Optional | Text | Default: `Information on applicable government roo` | Standard Django validation. | `Sample value` |
| Show in calculator (`show_in_calculator`) | Optional | Checkbox / Switch | Default: `True` | Display PM Surya Ghar optional subsidy estimate separately in the Solar Calculator. | `Sample value` |
| Show in quotations (`show_in_quotations`) | Optional | Checkbox / Switch | Default: `True` | Allow authorized staff to include optional PM Surya Ghar subsidy info in quotations. | `Sample value` |
| Slab 1 kw amount (`slab_1_kw_amount`) | Required | Number | Default: `30000` | Estimated CFA for first 1 kW (₹). | `30000.00` |
| Slab 2 kw amount (`slab_2_kw_amount`) | Required | Number | Default: `60000` | Total estimated CFA for first 2 kW (₹). | `60000.00` |
| Slab 3 kw max amount (`slab_3_kw_max_amount`) | Required | Number | Default: `78000` | Maximum estimated CFA for 3 kW and above (₹). | `78000.00` |
| Max subsidy cap (`max_subsidy_cap`) | Required | Number | Default: `78000` | Hard maximum cap for residential CFA (₹). | `78000.00` |
| Official portal label (`official_portal_label`) | Optional | Text | Default: `PM Surya Ghar Official Portal` | Standard Django validation. | `Sample value` |
| Official portal url (`official_portal_url`) | Optional | URL (https://) | Default: `https://pmsuryaghar.gov.in` | Must start with https:// when scheme verified. | `https://pmsuryaghar.gov.in/` |
| Is scheme verified (`is_scheme_verified`) | Optional | Checkbox / Switch | Default: `False` | Check ONLY after verifying current scheme status and slabs against official government not | `Sample value` |
| Last verified date (`last_verified_date`) | Optional | Date (YYYY-MM-DD) | - | Required before marking scheme/resource verified. | `Sample value` |
| Vendor registered verified (`vendor_registered_verified`) | Optional | Checkbox / Switch | Default: `False` | Check ONLY after confirming active official PM Surya Ghar vendor registration. | `Sample value` |
| Vendor registration number (`vendor_registration_number`) | Optional | Text | - | Required before marking vendor registration verified. | `Sample value` |
| Vendor registration name (`vendor_registration_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Vendor discom circle (`vendor_discom_circle`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Vendor verified date (`vendor_verified_date`) | Optional | Date (YYYY-MM-DD) | - | Standard Django validation. | `Sample value` |
| Overview (`overview`) | Optional | Multi-line Text | Default: `We provide assistance with documentation` | Standard Django validation. | `Sample value` |
| Scheme details (`scheme_details`) | Optional | Multi-line Text | - | Enter ONLY verified scheme details from official government notifications. | `Sample value` |
| Eligibility criteria (`eligibility_criteria`) | Optional | Multi-line Text | Default: `Applicable to eligible residential rooft` | Standard Django validation. | `Sample value` |
| Required documents (`required_documents`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Disclaimer text (`disclaimer_text`) | Required | Multi-line Text | Default: `This subsidy amount is an estimate only,` | Standard Django validation. | `Sample value` |
| Eligible Customer Categories (`eligible_categories_select`) | Optional | Multi-Checkbox | Options: Residential, Commercial (normally NO PM Surya Ghar CFA), Industrial (normally NO PM Surya Ghar CFA), Agricultural | Standard Django validation. | `Sample value` |
| Eligible System Types (`eligible_system_types_select`) | Optional | Multi-Checkbox | Options: On-Grid, Hybrid, Off-Grid | Standard Django validation. | `Sample value` |

## 13. `WebsiteModuleForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Label (`label`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Is enabled (`is_enabled`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Show in nav (`show_in_nav`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 14. `WebsiteSEOSettingsForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Default meta title (`default_meta_title`) | Optional | Text | Default: `Solar Energy Solutions / Dholana, Madhya` | Standard Django validation. | `Sample value` |
| Title suffix (`title_suffix`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Default meta description (`default_meta_description`) | Optional | Multi-line Text | Default: `Solar dealership serving Dholana, Barnag` | Standard Django validation. | `Sample value` |
| Default meta keywords (`default_meta_keywords`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Og image (`og_image`) | Optional | File / Image Upload | - | Standard Django validation. | `Sample value` |
| Canonical base url (`canonical_base_url`) | Optional | URL (https://) | - | Optional canonical domain URL once live. | `Sample value` |
| Google analytics id (`google_analytics_id`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Robots txt extra (`robots_txt_extra`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |

## 15. `FAQForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Question (`question`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Answer (`answer`) | Required | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Category (`category`) | Optional | Text | Default: `General` | Standard Django validation. | `Sample value` |
| Is published (`is_published`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 16. `ProductCategoryForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Name (`name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |
| Is active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |

## 17. `ProductForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Category (`category`) | Optional | Dropdown | Options: Solar Panels, Solar Inverters, Solar Batteries, Mounting Structures, Solar Cables, Solar Accessories... | Standard Django validation. | `Sample value` |
| Name (`name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Brand (`brand`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Model number (`model_number`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Short description (`short_description`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Technical specifications (`technical_specifications`) | Optional | Multi-line Text | - | Enter specifications as 'Key: Value' per line. | `Sample value` |
| Warranty details (`warranty_details`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Price (`price`) | Optional | Number | - | Optional indicative price. Leave blank to show 'Request Price'. | `Sample value` |
| Unit (`unit`) | Optional | Text | Default: `Nos` | Standard Django validation. | `Set` |
| Default gst rate (`default_gst_rate`) | Optional | Number | - | Optional default GST % for quotations. | `Sample value` |
| Availability (`availability`) | Required | Dropdown | Default: `contact_for_availability` / Options: In Stock, Available on Order, Out of Stock, Contact for Availability | Standard Django validation. | `Sample value` |
| Is featured (`is_featured`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Is published (`is_published`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |
| Meta title (`meta_title`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Meta description (`meta_description`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 18. `ProductImageForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Image (`image`) | Required | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| Alt text (`alt_text`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Is primary (`is_primary`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 19. `ProjectForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Title (`title`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Location (`location`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| System capacity kw (`system_capacity_kw`) | Optional | Number | - | Standard Django validation. | `3.00` |
| Project category (`project_category`) | Required | Dropdown | Default: `residential` / Options: Residential, Commercial, Industrial, Agricultural, Other | Standard Django validation. | `Sample value` |
| Installation type (`installation_type`) | Required | Dropdown | Default: `on_grid` / Options: On-Grid, Off-Grid, Hybrid, Rooftop, Ground Mounted, Other | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Completion date (`completion_date`) | Optional | Date (YYYY-MM-DD) | - | Standard Django validation. | `Sample value` |
| Is featured (`is_featured`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Is published (`is_published`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 20. `ProjectImageForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Image (`image`) | Required | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| Caption (`caption`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Is primary (`is_primary`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 21. `ServiceCategoryForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Name (`name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |
| Is active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |

## 22. `ServiceForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Category (`category`) | Optional | Dropdown | Options: Installation, System Types, Support | Standard Django validation. | `Sample value` |
| Title (`title`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Icon class (`icon_class`) | Required | Text | Default: `bi-sun` | Bootstrap Icons class, e.g., bi-sun | `Sample value` |
| Short description (`short_description`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Key features (`key_features`) | Optional | Multi-line Text | - | One feature per line. | `Sample value` |
| Image (`image`) | Optional | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| Is featured (`is_featured`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Is published (`is_published`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |
| Meta title (`meta_title`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Meta description (`meta_description`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 23. `TestimonialForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Customer name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Location (`location`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Customer type (`customer_type`) | Optional | Text | - | e.g., Residential, Commercial, Industrial | `Sample value` |
| Rating (`rating`) | Required | Dropdown | Default: `5` / Options: 1 Stars, 2 Stars, 3 Stars, 4 Stars, 5 Stars | Standard Django validation. | `Sample value` |
| Message (`message`) | Required | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Is approved (`is_approved`) | Optional | Checkbox / Switch | Default: `False` | Only approved testimonials appear on the public website. | `Sample value` |
| Is featured (`is_featured`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 24. `FollowUpForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Due date (`due_date`) | Required | Date (YYYY-MM-DD) | - | Standard Django validation. | `Sample value` |
| Due time (`due_time`) | Optional | Time (HH:MM) | - | Standard Django validation. | `Sample value` |
| Remarks (`remarks`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Assigned to (`assigned_to`) | Optional | Dropdown | Options: Jaydeep Patidar (Super Admin), Nikhil Patidar (Admin), Manash Patidar (Sales Staff) | Standard Django validation. | `Sample value` |

## 25. `LeadAdminForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Customer name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Phone (`phone`) | Required | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Email (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Address (`address`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| City (`city`) | Optional | Text | - | Standard Django validation. | `Dholana` |
| Customer category (`customer_category`) | Required | Dropdown | Default: `residential` / Options: Residential, Commercial, Industrial, Agricultural, Other | Standard Django validation. | `Sample value` |
| Enquiry type (`enquiry_type`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Monthly electricity bill (`monthly_electricity_bill`) | Optional | Number | - | Standard Django validation. | `4000` |
| Monthly consumption kwh (`monthly_consumption_kwh`) | Optional | Number | - | Standard Django validation. | `500` |
| Required capacity kw (`required_capacity_kw`) | Optional | Number | - | Standard Django validation. | `3.00` |
| Interested service (`interested_service`) | Optional | Dropdown | Options: Residential Solar Installation, Commercial Solar Installation, Industrial Solar Installation, On-Grid Solar Systems, Off-Grid Solar Systems, Hybrid Solar Systems... | Standard Django validation. | `Sample value` |
| Interested product (`interested_product`) | Optional | Dropdown | Options: Waaree 550W Mono PERC Solar Panel (Waaree), 5kW Hybrid Solar Inverter (Growatt), 150Ah Solar Tubular Battery (Luminous), 5kW Hybrid Solar Inverter (Growatt), GI Rooftop Solar Mounting Structure (Generic), 4 Sq.mm Solar DC Cable (Polycab)... | Standard Django validation. | `Sample value` |
| Message (`message`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Enquiry source (`enquiry_source`) | Required | Dropdown | Default: `website_quote` / Options: Website Quote Form, Website Contact Form, Solar Calculator, Website WhatsApp, WhatsApp, Phone Call... | Standard Django validation. | `Sample value` |
| Assigned to (`assigned_to`) | Optional | Dropdown | Options: Jaydeep Patidar (Super Admin), Nikhil Patidar (Admin), Manash Patidar (Sales Staff) | Standard Django validation. | `Sample value` |
| Status (`status`) | Required | Dropdown | Default: `new` / Options: New, Contacted, Qualified, Quotation Sent, Negotiation, Converted... | Standard Django validation. | `Sample value` |
| Next follow up date (`next_follow_up_date`) | Optional | Date (YYYY-MM-DD) | - | Standard Django validation. | `Sample value` |

## 26. `LeadNoteForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Note (`note`) | Required | Multi-line Text | - | Standard Django validation. | `Sample value` |

## 27. `LeadStatusUpdateForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Status (`status`) | Required | Dropdown | Default: `new` / Options: New, Contacted, Qualified, Quotation Sent, Negotiation, Converted... | Standard Django validation. | `Sample value` |
| Assigned to (`assigned_to`) | Optional | Dropdown | Options: Jaydeep Patidar (Super Admin), Nikhil Patidar (Admin), Manash Patidar (Sales Staff) | Standard Django validation. | `Sample value` |
| Next follow up date (`next_follow_up_date`) | Optional | Date (YYYY-MM-DD) | - | Standard Django validation. | `Sample value` |

## 28. `PublicContactForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Customer name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Phone (`phone`) | Required | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Email (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Subject (`subject`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Message (`message`) | Required | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Website (`website`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 29. `PublicQuoteForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Customer name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Phone (`phone`) | Required | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Email (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| City (`city`) | Optional | Text | - | Standard Django validation. | `Dholana` |
| Address (`address`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Customer category (`customer_category`) | Required | Dropdown | Default: `residential` / Options: Residential, Commercial, Industrial, Agricultural, Other | Standard Django validation. | `Sample value` |
| Monthly electricity bill (`monthly_electricity_bill`) | Optional | Number | - | Standard Django validation. | `4000` |
| Monthly consumption kwh (`monthly_consumption_kwh`) | Optional | Number | - | Standard Django validation. | `500` |
| Required capacity kw (`required_capacity_kw`) | Optional | Number | - | Standard Django validation. | `3.00` |
| Interested service (`interested_service`) | Optional | Dropdown | Options: Residential Solar Installation, Commercial Solar Installation, Industrial Solar Installation, On-Grid Solar Systems, Off-Grid Solar Systems, Hybrid Solar Systems... | Standard Django validation. | `Sample value` |
| Message (`message`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Website (`website`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 30. `WhatsAppEnquiryForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Website (`website`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Customer Name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Phone (`phone`) | Required | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Requirement (`requirement`) | Optional | Dropdown | Options: -- Select Requirement (Optional) --, Residential Solar, Commercial Solar, Industrial Solar, Solar Panel, Solar Installation... | Standard Django validation. | `Sample value` |
| Interested Service (`interested_service`) | Optional | Dropdown | Options: Residential Solar Installation, Commercial Solar Installation, Industrial Solar Installation, On-Grid Solar Systems, Off-Grid Solar Systems, Hybrid Solar Systems... | Standard Django validation. | `Sample value` |
| Interested Product (`interested_product`) | Optional | Dropdown | Options: Waaree 550W Mono PERC Solar Panel (Waaree), 5kW Hybrid Solar Inverter (Growatt), 150Ah Solar Tubular Battery (Luminous), 5kW Hybrid Solar Inverter (Growatt), GI Rooftop Solar Mounting Structure (Generic), 4 Sq.mm Solar DC Cable (Polycab)... | Standard Django validation. | `Sample value` |
| Required Capacity Kw (`required_capacity_kw`) | Optional | Number | - | Standard Django validation. | `3.00` |
| Source Page Url (`source_page_url`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Source Page Title (`source_page_title`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Submission Token (`submission_token`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 31. `SolarCalculatorInputForm` (`apps.calculator.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Monthly Electricity Bill (₹) (`monthly_bill`) | Optional | Number | - | Standard Django validation. | `4000` |
| Monthly Electricity Consumption (Units / kWh) (`monthly_consumption_kwh`) | Optional | Number | - | Standard Django validation. | `500` |
| Electricity Tariff per Unit (₹/kWh) (`tariff_per_unit`) | Optional | Number | - | Standard Django validation. | `8.00` |
| Customer Category (`customer_category`) | Required | Dropdown | Options: Residential, Commercial, Industrial | Standard Django validation. | `Sample value` |
| Solar System Type (`system_type`) | Required | Dropdown | Options: On-Grid (Grid-Tied), Off-Grid (With Battery), Hybrid (Grid + Battery) | Standard Django validation. | `Sample value` |
| Location (Optional) (`location`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 32. `SolarCalculatorSettingsForm` (`apps.calculator.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Avg daily generation per kw (`avg_daily_generation_per_kw`) | Required | Number | Default: `4.00` | Estimated average kWh generated per kW per day. | `Sample value` |
| Days per month (`days_per_month`) | Required | Number | Default: `30` | Standard Django validation. | `Sample value` |
| Estimated cost per kw residential (`estimated_cost_per_kw_residential`) | Required | Number | Default: `55000.00` | Indicative installation cost per kW (₹) for residential systems. | `Sample value` |
| Estimated cost per kw commercial (`estimated_cost_per_kw_commercial`) | Required | Number | Default: `50000.00` | Indicative installation cost per kW (₹) for commercial systems. | `Sample value` |
| Estimated cost per kw industrial (`estimated_cost_per_kw_industrial`) | Required | Number | Default: `45000.00` | Indicative installation cost per kW (₹) for industrial systems. | `Sample value` |
| Off grid cost multiplier (`off_grid_cost_multiplier`) | Required | Number | Default: `1.25` | Multiplier applied to base cost for off-grid (battery) systems. | `Sample value` |
| Hybrid cost multiplier (`hybrid_cost_multiplier`) | Required | Number | Default: `1.35` | Multiplier applied to base cost for hybrid systems. | `Sample value` |
| Default electricity tariff (`default_electricity_tariff`) | Required | Number | Default: `8.00` | Default tariff per kWh/unit (₹). | `Sample value` |
| System efficiency percent (`system_efficiency_percent`) | Required | Number | Default: `85.00` | Realistic system efficiency factor (%). | `Sample value` |
| Default panel wattage (`default_panel_wattage`) | Required | Number | Default: `540` | Default wattage of a single solar panel (W). | `Sample value` |
| Annual maintenance percent (`annual_maintenance_percent`) | Required | Number | Default: `1.00` | Estimated annual maintenance cost as % of installation cost. | `Sample value` |
| Roof area sqft per kw (`roof_area_sqft_per_kw`) | Required | Number | Default: `100` | Approximate shade-free roof area needed per kW (sq. ft.). | `Sample value` |
| Show subsidy estimate (`show_subsidy_estimate`) | Optional | Checkbox / Switch | Default: `False` | Enable ONLY after verifying current official residential subsidy rules. | `Sample value` |
| Subsidy up to 2kw per kw (`subsidy_up_to_2kw_per_kw`) | Required | Number | Default: `0.00` | Standard Django validation. | `Sample value` |
| Subsidy 2 to 3kw additional (`subsidy_2_to_3kw_additional`) | Required | Number | Default: `0.00` | Standard Django validation. | `Sample value` |
| Subsidy max cap (`subsidy_max_cap`) | Required | Number | Default: `0.00` | Standard Django validation. | `Sample value` |
| Subsidy note (`subsidy_note`) | Optional | Multi-line Text | Default: `Subsidy eligibility and amounts depend s` | Standard Django validation. | `Sample value` |
| Disclaimer text (`disclaimer_text`) | Required | Multi-line Text | Default: `These calculations are estimates only. A` | Standard Django validation. | `Sample value` |

## 33. `QuotationForm` (`apps.quotations.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Lead (`lead`) | Optional | Hidden (Auto) | Options: [SH-2026-00012] sonika patidar (8827728927) - Converted, [SH-2026-00011] QA-QUICK Test (9876543299) - New, [SH-2026-00010] shree (9589697845) - New, [SH-2026-00009] jaydeep (7997501618) - New, [SH-2026-00008] QA-WA-TEST Rahul (9876543210) - New, [SH-2026-00007] Shayam patidar (9589368455) - New... | Standard Django validation. | `Sample value` |
| Tax mode (`tax_mode`) | Required | Dropdown | Default: `exclusive` / Options: Tax Exclusive (GST added on top), Tax Inclusive (GST included in unit price) | Standard Django validation. | `Sample value` |
| Customer name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Phone (`phone`) | Required | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Email (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Address (`address`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| City (`city`) | Optional | Text | - | Standard Django validation. | `Dholana` |
| Customer category (`customer_category`) | Required | Dropdown | Default: `residential` / Options: Residential, Commercial, Industrial, Agricultural, Other | Standard Django validation. | `Sample value` |
| Monthly electricity bill (`monthly_electricity_bill`) | Optional | Number | - | Standard Django validation. | `4000` |
| Monthly consumption kwh (`monthly_consumption_kwh`) | Optional | Number | - | Standard Django validation. | `500` |
| Quotation date (`quotation_date`) | Required | Date (YYYY-MM-DD) | Default: `<function localdate at 0x00000237C1F620C` | Standard Django validation. | `Sample value` |
| Validity date (`validity_date`) | Required | Date (YYYY-MM-DD) | - | Must be >= quotation_date. | `Sample value` |
| Customer notes (`customer_notes`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| System capacity kw (`system_capacity_kw`) | Optional | Number | - | Standard Django validation. | `3.00` |
| Panel wattage (`panel_wattage`) | Optional | Number | - | Standard Django validation. | `Sample value` |
| Number of panels (`number_of_panels`) | Optional | Number | - | Standard Django validation. | `Sample value` |
| Inverter capacity (`inverter_capacity`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| System type (`system_type`) | Required | Dropdown | Default: `on_grid` / Options: On-Grid, Off-Grid, Hybrid, Other | Standard Django validation. | `Sample value` |
| Estimated monthly generation (`estimated_monthly_generation`) | Optional | Number | - | Standard Django validation. | `Sample value` |
| Warranty details (`warranty_details`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Installation scope (`installation_scope`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Technical notes (`technical_notes`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Additional discount (`additional_discount`) | Required | Number | Default: `0.00` | Must be >= 0. | `Sample value` |
| Additional charges (`additional_charges`) | Required | Number | Default: `0.00` | Must be >= 0. | `Sample value` |
| Transportation charges (`transportation_charges`) | Required | Number | Default: `0.00` | Must be >= 0. | `Sample value` |
| Advance payment (`advance_payment`) | Required | Number | Default: `0.00` | Must be >= 0. | `50000.00` |
| Include pm surya ghar (`include_pm_surya_ghar`) | Optional | Checkbox / Switch | Default: `False` | Include optional PM Surya Ghar subsidy informational section (never deducted from payable  | `Sample value` |
| Subsidy estimate note (`subsidy_estimate_note`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |

## 34. `QuotationItemForm` (`apps.quotations.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Product (`product`) | Optional | Dropdown | Options: Waaree 550W Mono PERC Solar Panel (Waaree), 5kW Hybrid Solar Inverter (Growatt), 150Ah Solar Tubular Battery (Luminous), 5kW Hybrid Solar Inverter (Growatt), GI Rooftop Solar Mounting Structure (Generic), 4 Sq.mm Solar DC Cable (Polycab)... | Standard Django validation. | `Sample value` |
| Service (`service`) | Optional | Dropdown | Options: Residential Solar Installation, Commercial Solar Installation, Industrial Solar Installation, On-Grid Solar Systems, Off-Grid Solar Systems, Hybrid Solar Systems... | Standard Django validation. | `Sample value` |
| Item name (`item_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Category (`category`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Brand (`brand`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Model number (`model_number`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Quantity (`quantity`) | Required | Number | Default: `1.00` | Must be > 0. | `1` |
| Unit (`unit`) | Required | Text | Default: `Nos` | Standard Django validation. | `Set` |
| Unit price (`unit_price`) | Required | Number | Default: `0.00` | Must be >= 0. | `180000.00` |
| Discount type (`discount_type`) | Required | Dropdown | Default: `flat` / Options: Flat (₹), Percent (%) | Standard Django validation. | `Sample value` |
| Discount value (`discount_value`) | Required | Number | Default: `0.00` | Must be >= 0; percent <= 100. | `Sample value` |
| Gst rate (`gst_rate`) | Required | Number | Default: `0.00` | Must be between 0 and 100. | `12.00` |
| Display Order (`display_order`) | Optional | Hidden (Auto) | Default: `0` | Standard Django validation. | `Sample value` |

## 35. `QuotationPaymentForm` (`apps.quotations.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Amount (`amount`) | Required | Number | - | Must be > 0. | `Sample value` |
| Payment date (`payment_date`) | Required | Date (YYYY-MM-DD) | Default: `<function localdate at 0x00000237C1F620C` | Standard Django validation. | `Sample value` |
| Method (`method`) | Required | Dropdown | Default: `bank_transfer` / Options: Cash, UPI, Bank Transfer / NEFT / RTGS, Cheque, Card, Other | Standard Django validation. | `Sample value` |
| Reference (`reference`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Notes (`notes`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 36. `QuotationTemplateForm` (`apps.quotations.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Prefix (`prefix`) | Required | Text | Default: `SOL` | e.g., SOL produces SOL-2026-0001 | `SOL` |
| Include year (`include_year`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Number padding (`number_padding`) | Required | Number | Default: `4` | Standard Django validation. | `Sample value` |
| Default validity days (`default_validity_days`) | Required | Number | Default: `15` | Standard Django validation. | `Sample value` |
| Default gst rate (`default_gst_rate`) | Required | Number | Default: `13.80` | Standard Django validation. | `Sample value` |
| Default tax mode (`default_tax_mode`) | Required | Dropdown | Default: `exclusive` / Options: Tax Exclusive (GST added on top), Tax Inclusive (GST included in unit price) | Standard Django validation. | `Sample value` |
| Signature image (`signature_image`) | Optional | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| Authorized signatory name (`authorized_signatory_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Authorized signatory title (`authorized_signatory_title`) | Optional | Text | Default: `Authorized Signatory` | Standard Django validation. | `Sample value` |
| Default scope of work (`default_scope_of_work`) | Optional | Multi-line Text | Default: `Supply, delivery, mounting structure ins` | Standard Django validation. | `Sample value` |
| Default payment terms (`default_payment_terms`) | Optional | Multi-line Text | Default: `50% advance with order confirmation
40% ` | Standard Django validation. | `Sample value` |
| Default installation timeline (`default_installation_timeline`) | Optional | Text | Default: `7 to 15 working days from site readiness` | Standard Django validation. | `Sample value` |
| Default warranty terms (`default_warranty_terms`) | Optional | Multi-line Text | Default: `Equipment warranty is provided strictly ` | Standard Django validation. | `Sample value` |
| Default terms and conditions (`default_terms_and_conditions`) | Optional | Multi-line Text | Default: `1. This quotation is valid until the spe` | Standard Django validation. | `Sample value` |
| Footer text (`footer_text`) | Optional | Text | Default: `Thank you for considering our solar ener` | Standard Django validation. | `Sample value` |

## 37. `SalesOrderStatusForm` (`apps.quotations.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Status (`status`) | Required | Dropdown | Default: `confirmed` / Options: Confirmed, In Progress, Dispatched, Under Installation, Completed, Cancelled | Standard Django validation. | `Sample value` |
| Notes (`notes`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |

