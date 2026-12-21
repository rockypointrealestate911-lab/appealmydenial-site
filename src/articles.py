"""Guide content for appealmydenial.app/guides/.
Every fact here must trace to a source listed on the same article. Reviewed 2026-10-04.
"""

SRC = {
    "kff_aca": ("KFF: Claims Denials and Appeals in ACA Marketplace Plans in 2024 (Mar 2026)",
                "https://www.kff.org/patient-consumer-protections/claims-denials-and-appeals-in-aca-marketplace-plans-in-2024/"),
    "kff_ma": ("KFF: Medicare Advantage Insurers Made Nearly 53 Million Prior Authorization Determinations in 2024 (Jan 2026)",
               "https://www.kff.org/medicare/medicare-advantage-insurers-made-nearly-53-million-prior-authorization-determinations-in-2024/"),
    "cms_partc": ("CMS: Reconsideration by the Medicare Advantage (Part C) Health Plan",
                  "https://www.cms.gov/medicare/appeals-grievances/managed-care/reconsideration-advantage-health-plan-part-c"),
    "medicare_appeals": ("Medicare.gov: Appeals in Original Medicare",
                         "https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare"),
    "cfr_405942": ("42 CFR 405.942 (time frame for filing a redetermination)",
                   "https://www.law.cornell.edu/cfr/text/42/405.942"),
    "cms_redet": ("CMS: Original Medicare (Fee-for-Service) Appeals — Redetermination",
                  "https://www.cms.gov/medicare/appeals-grievances/fee-for-service/first-level-appeal-redetermination-medicare-contractor"),
    "erisa": ("29 CFR 2560.503-1 (claims procedure for employer and ACA plans)",
              "https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XXV/part-2560/section-2560.503-1"),
    "hcgov_internal": ("HealthCare.gov: Internal appeals",
                       "https://www.healthcare.gov/appeal-insurance-company-decision/internal-appeals/"),
    "hcgov_external": ("HealthCare.gov: External review",
                       "https://www.healthcare.gov/appeal-insurance-company-decision/external-review/"),
    "cms_ext": ("CMS: External appeals — state programs and the federal process",
                "https://www.cms.gov/cciio/resources/files/external_appeals"),
    "cfr_438402": ("42 CFR 438.402 (Medicaid managed care appeals)",
                   "https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-C/part-438/subpart-F/section-438.402"),
    "cfr_438408": ("42 CFR 438.408 (plan decision times and state fair hearing)",
                   "https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-C/part-438/subpart-F/section-438.408"),
    "cfr_438420": ("42 CFR 438.420 (keeping benefits during an appeal)",
                   "https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-C/part-438/subpart-F/section-438.420"),
    "cfr_147138": ("45 CFR 147.138 (patient protections, including emergency services without prior authorization)",
                   "https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-B/part-147/section-147.138"),
    "nsa": ("CMS: No Surprises Act — know your rights",
            "https://www.cms.gov/medical-bill-rights/know-your-rights"),
    "nsa_helpdesk": ("CMS: Medical bill rights help — No Surprises Help Desk",
                     "https://www.cms.gov/medical-bill-rights/help/submit-a-complaint"),
    "x12": ("X12: Claim Adjustment Reason Codes",
            "https://x12.org/codes/claim-adjustment-reason-codes"),
    "ship": ("SHIP: State Health Insurance Assistance Programs (free Medicare counseling)",
             "https://www.shiphelp.org/"),
    "cfr_147136": ('45 CFR 147.136 (internal claims, appeals and external review for job-based and individual plans)',
                'https://www.law.cornell.edu/cfr/text/45/147.136'),
    "erisa_lii": ('29 CFR 2560.503-1 (claims procedure, including urgent care claims)',
                'https://www.law.cornell.edu/cfr/text/29/2560.503-1'),
    "cfr_438408_lii": ('42 CFR 438.408 (Medicaid managed care appeal timeframes)',
                'https://www.law.cornell.edu/cfr/text/42/438.408'),
    "medicare_fast": ('Medicare.gov: Fast appeals',
                'https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/fast-appeals'),
    "cms_partd_flow": ('CMS: Medicare Part D (Prescription Drug) appeals process flowchart',
                'https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/CMS/medicare-part-dmedicareprescriptiondrug-flowchart-042026v508.pdf'),
    "cms_partd_exceptions": ('CMS: Medicare Part D exceptions',
                'https://www.cms.gov/medicare/appeals-grievances/prescription-drug/exceptions'),
    "cfr_156122": ('45 CFR 156.122 (prescription drug benefits and the exceptions process)',
                'https://www.law.cornell.edu/cfr/text/45/156.122'),
    "dol_mh": ('DOL: Mental Health Benefits (Mental Health Parity and Addiction Equity Act)',
               'https://www.dol.gov/general/topic/health-plans/mental'),
    "cfr_2590712": ('29 CFR 2590.712 (parity in mental health and substance use disorder benefits)',
                    'https://www.law.cornell.edu/cfr/text/29/2590.712'),
    "usc_1185a": ('29 U.S.C. 1185a (parity in mental health and substance use disorder benefits)',
                  'https://www.law.cornell.edu/uscode/text/29/1185a'),
    "hcgov_mh": ('HealthCare.gov: Mental health and substance abuse coverage',
                 'https://www.healthcare.gov/coverage/mental-health-substance-abuse-coverage/'),
    "kff_parity": ('KFF: Mental Health Parity at a Crossroads',
                   'https://www.kff.org/mental-health/issue-brief/mental-health-parity-at-a-crossroads/'),
    "medicaid_parity": ('Medicaid.gov: Parity for Mental Health and Substance Use Disorder Benefits',
                        'https://medicaid.gov/medicaid/managed-care/guidance/parity-for-mental-health-and-substance-use-disorder-benefits'),
    "cms_nonfed": ('CMS: MHPAEA and Non-Federal Governmental Plans (2019 presentation)',
                   'https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/CMS/Non-Federal-Governmental-Plans-MHPAEA-Presentation-6-4-19.pdf'),
    "dol_parity_kyr": ('DOL/SAMHSA: Know Your Rights — Parity for Mental Health and Substance Use Disorder Benefits',
                       'https://dol.gov/sites/dolgov/files/ebsa/pdf_files/know-your-rights-parity-for-mental-health-and-substance-use-disorder-benefits.pdf'),
    "dol_faq45": ('DOL/HHS/Treasury: FAQs About Mental Health and Substance Use Disorder Parity Implementation, Part 45',
                  'https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/aca-part-45'),
    "dol_parity_2024": ('DOL Fact Sheet: Final Rules under the Mental Health Parity and Addiction Equity Act (2024)',
                        'https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/fact-sheets/final-rules-under-the-mental-health-parity-and-addiction-equity-act-mhpaea'),
    "dol_parity_enf": ('DOL/HHS/Treasury: Statement Regarding Enforcement of the 2024 MHPAEA Final Rule (May 15, 2025)',
                       'https://www.dol.gov/agencies/ebsa/laws-and-regulations/laws/mental-health-parity/statement-regarding-enforcement-of-the-final-rule-on-requirements-related-to-mhpaea'),
    "ebsa_pao": ('EBSA: Participant Assistance and Outreach Program fact sheet',
                 'https://www.dol.gov/sites/dolgov/files/EBSA/about-ebsa/our-activities/resource-center/fact-sheets/participant-assistance-and-outreach-program.pdf'),
    "dol_warning": ('DOL/CMS: Warning Signs — Plan or Policy NQTLs That Require Additional Analysis',
                    'https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/CMS/MHAPEAChecklistWarningSigns.pdf'),
    "ebsa_filing": ('EBSA: Filing a Claim for Your Health Benefits',
                    'https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/publications/filing-a-claim-for-your-health-benefits'),
    "fda_ozempic": ('FDA: Ozempic (semaglutide) prescribing information (rev. 10/2025)',
                    'https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/209637s035,209637s037lbl.pdf'),
    "fda_wegovy": ('FDA: Wegovy (semaglutide) prescribing information (rev. 08/2025)',
                   'https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/215256s024lbl.pdf'),
    "fda_mounjaro": ('FDA: Mounjaro (tirzepatide) prescribing information (rev. 01/2026)',
                     'https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/215866s041lbl.pdf'),
    "fda_zepbound": ('FDA: Zepbound (tirzepatide) prescribing information (rev. 04/2026)',
                     'https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/217806Orig1s050lbl.pdf'),
    "cms_partd_ch6": ('CMS: Medicare Prescription Drug Benefit Manual, Chapter 6 (Part D drugs and formulary requirements)',
                      'https://www.cms.gov/medicare/prescription-drug-coverage/prescriptiondrugcovcontra/downloads/part-d-benefits-manual-chapter-6.pdf'),
    "cms_bridge_faq": ('CMS: Medicare GLP-1 Bridge — Expectations and FAQs for Part D Sponsors (June 2026)',
                       'https://www.cms.gov/files/document/medicare-glp-1-bridge-expectations-faqs.pdf'),
    "cms_bridge": ('CMS: Medicare GLP-1 Bridge',
                   'https://www.cms.gov/medicare/coverage/prescription-drug-coverage/medicare-glp-1-bridge'),
    "medicare_wl": ('Medicare.gov: Weight-loss drugs',
                    'https://www.medicare.gov/coverage/weight-loss-drugs'),
    "kff_bridge": ('KFF: CMS Extends Medicare’s Short-Term Bridge Program for GLP-1 Obesity Drug Coverage (Apr 2026)',
                   'https://www.kff.org/quick-insights/cms-extends-medicares-short-term-bridge-program-for-glp-1-obesity-drug-coverage/'),
    "kff_medicaid_glp1": ('KFF: Medicaid Coverage of and Spending on GLP-1s (Jan 2026)',
                          'https://www.kff.org/medicaid/medicaid-coverage-of-and-spending-on-glp-1s/'),
    "kff_ehbs2026": ('KFF: 2026 Employer Health Benefits Survey',
                     'https://www.kff.org/health-costs/2026-employer-health-benefits-survey/'),
    "kff_mkt_glp1": ('KFF: Costly GLP-1 Drugs Are Rarely Covered for Weight Loss by Marketplace Plans (June 2024)',
                     'https://www.kff.org/affordable-care-act/costly-glp-1-drugs-are-rarely-covered-for-weight-loss-by-marketplace-plans/'),
    "fda_glp1_compound": ('FDA: FDA clarifies policies for compounders as national GLP-1 supply begins to stabilize',
                          'https://www.fda.gov/drugs/drug-alerts-and-statements/fda-clarifies-policies-compounders-national-glp-1-supply-begins-stabilize'),
    "erisa_ecfr": ('29 CFR 2560.503-1 (ERISA claims procedure, eCFR)',
                   'https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XXV/subchapter-G/part-2560/section-2560.503-1'),
    "usc_300gg8": ('42 U.S.C. 300gg-8 (coverage for individuals in approved clinical trials)',
                   'https://www.law.cornell.edu/uscode/text/42/300gg-8'),
    "dol_faq15": ('DOL: FAQs about Affordable Care Act Implementation (Part XV) — clinical trials',
                  'https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/aca-part-15'),
    "ncd_3101": ('CMS: National Coverage Determination 310.1, Routine Costs in Clinical Trials',
                 'https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?NCDId=1'),
    "medicare_trials": ('Medicare.gov: Clinical research study coverage',
                        'https://www.medicare.gov/coverage/clinical-research-studies'),
    "lcd_33394": ('CMS Medicare Coverage Database: LCD L33394, Drugs and Biologicals, Coverage of, for Label and Off-Label Uses',
                  'https://www.cms.gov/medicare-coverage-database/view/lcd.aspx?lcdid=33394'),
    "fda_offlabel": ('FDA: Understanding Unapproved Use of Approved Drugs “Off Label”',
                     'https://www.fda.gov/patients/learn-about-expanded-access-and-other-treatment-options/understanding-unapproved-use-approved-drugs-label'),
    "cfr_147136_ecfr": ('45 CFR 147.136 (internal claims and appeals and external review, eCFR)',
                        'https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-B/part-147/section-147.136'),
    "kff_trumprx": ('KFF: TrumpRx — What’s the Value for Customers? (Feb 2026)',
                    'https://www.kff.org/patient-consumer-protections/trumprx-whats-the-value-for-customers/'),
    "medicare_partb": ('Medicare.gov: What Part B covers',
                       'https://www.medicare.gov/providers-services/original-medicare/part-b'),
    "samhsa_988": ('SAMHSA: 988 Suicide & Crisis Lifeline',
                   'https://www.samhsa.gov/mental-health/988'),
    "cms_optout": ('CMS: Sunset of the MHPAEA opt-out for self-funded non-federal governmental plans (bulletin)',
                   'https://www.cms.gov/files/document/hipaa-opt-out-bulletin.pdf'),
    "ny_dfs_ext": ('New York Department of Financial Services: External Appeal',
                   'https://www.dfs.ny.gov/complaints/file_external_appeal'),
    "ca_cdi_imr": ('California Department of Insurance: Independent Medical Review Program',
                   'https://www.insurance.ca.gov/01-consumers/101-help/Independent-Medical-Review-Program.cfm'),
    # added 2026-11-02
    "x12_rarc": ('X12: Remittance Advice Remark Codes',
                 'https://x12.org/codes/remittance-advice-remark-codes'),
    "cms_bill_errors": ('CMS: Medical bill rights — How to check your bill for errors',
                        'https://www.cms.gov/medical-bill-rights/help/guides/bill-errors'),
    "cms_bill_innet": ('CMS: Action plan — a bill from an in-network provider',
                       'https://www.cms.gov/initiatives/your-patient-rights/medical-bill-rights/get-help/find-action-plan/bill-network-provider'),
    "cfr_405980": ('42 CFR 405.980 (reopening of initial determinations and redeterminations)',
                   'https://www.law.cornell.edu/cfr/text/42/405.980'),
    "cfr_405927": ('42 CFR 405.927 (minor errors and omissions corrected through reopening)',
                   'https://www.law.cornell.edu/cfr/text/42/405.927'),
    "cfr_405926": ('42 CFR 405.926 (actions that are not initial determinations and are not appealable)',
                   'https://www.law.cornell.edu/cfr/text/42/405.926'),
    "cms_ch34": ('CMS: Medicare Claims Processing Manual, Chapter 34 — Reopening and Revision of Claim Determinations',
                 'https://www.cms.gov/Regulations-and-Guidance/Guidance/Manuals/Downloads/clm104c34.pdf'),
    "usc_1395b7": ('42 U.S.C. 1395b-7 (Medicare explanation of benefits and itemized statements)',
                   'https://www.law.cornell.edu/uscode/text/42/1395b-7'),
    "medicare_msn": ('Medicare.gov: Your Medicare Summary Notice, Part B (explainer)',
                     'https://www.medicare.gov/publications/summarynoticeb.pdf'),
    "cfr_42444": ('42 CFR 424.44 (time limits for filing Medicare claims)',
                  'https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-B/part-424/subpart-C/section-424.44'),
    "cms_r2140": ('CMS: Transmittal 2140 — Medicare Claims Processing Manual, Chapter 1, Section 70 (time limitations for filing claims), Jan. 2011',
                  'https://www.cms.gov/regulations-and-guidance/guidance/transmittals/downloads/r2140cp.pdf'),
    "medicare_claims": ('Medicare.gov: How do I file a claim?',
                        'https://www.medicare.gov/providers-services/claims-appeals-complaints/claims'),
    "cfr_44745": ('42 CFR 447.45 (timely claims payment in Medicaid)',
                  'https://www.law.cornell.edu/cfr/text/42/447.45'),
    "cfr_44715": ('42 CFR 447.15 (Medicaid payment accepted as payment in full)',
                  'https://www.law.cornell.edu/cfr/text/42/447.15'),
    "cfr_422504": ('42 CFR 422.504 (Medicare Advantage contract provisions, including enrollee hold-harmless)',
                   'https://www.law.cornell.edu/cfr/text/42/422.504'),
    "dol_claims_faq": ('DOL/EBSA: FAQs About the Benefit Claims Procedure Regulation',
                       'https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/benefit-claims-procedure-regulation'),
    "ny_dfs_rights": ('New York Department of Financial Services: Health insurance rights and responsibilities',
                      'https://www.dfs.ny.gov/consumers/health_insurance/rights_responsibilities'),
    "tdi_claims": ('Texas Department of Insurance: Prompt pay FAQ (claim filing deadlines)',
                   'https://www.tdi.texas.gov/hprovider/ppsb418faq.html'),
    "usc_1395y": ('42 U.S.C. 1395y (Medicare exclusions, including "reasonable and necessary")',
                  'https://www.law.cornell.edu/uscode/text/42/1395y'),
    "hcgov_medneed": ('HealthCare.gov glossary: Medically necessary',
                      'https://www.healthcare.gov/glossary/medically-necessary/'),
    "cms_pim3": ('CMS: Medicare Program Integrity Manual, Chapter 3 — Verifying Potential Errors and Taking Corrective Actions',
                 'https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/pim83c03.pdf'),
    "cfr_423578": ('42 CFR 423.578 (Medicare Part D exceptions and the prescriber supporting statement)',
                   'https://www.law.cornell.edu/cfr/text/42/423.578'),
    "cfr_423568": ('42 CFR 423.568 (standard Part D coverage determination timeframes)',
                   'https://www.law.cornell.edu/cfr/text/42/423.568'),
    "cfr_423572": ('42 CFR 423.572 (expedited Part D coverage determination timeframes)',
                   'https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-B/part-423/subpart-M/section-423.572'),
    "cfr_422566": ('42 CFR 422.566 (Medicare Advantage organization determinations)',
                   'https://www.law.cornell.edu/cfr/text/42/422.566'),
    "cfr_422590": ('42 CFR 422.590 (Medicare Advantage reconsiderations)',
                   'https://www.law.cornell.edu/cfr/text/42/422.590'),
    "cfr_422101": ('42 CFR 422.101 (Medicare Advantage coverage criteria and medical necessity determinations)',
                   'https://www.law.cornell.edu/cfr/text/42/422.101'),
    "cms_ma_criteria": ('CMS: FAQs on coverage criteria and utilization management requirements in CMS-4201-F (Feb. 6, 2024)',
                        'https://www.cms.gov/files/document/hpms-memo-faq-coverage-criteria-and-utilization-management-020604pdf.pdf'),
    "cms_cmn_end": ('CMS: Discontinuing use of Certificates of Medical Necessity and DME Information Forms',
                    'https://www.cms.gov/newsroom/news-alert/cms-discontinuing-use-certificates-medical-necessity-durable-medical-equipment-information-forms'),
    # added 2026-11-09
    "medicare_pt": ('Medicare.gov: Physical therapy services',
                    'https://www.medicare.gov/coverage/physical-therapy-services'),
    "medicare_therapy_pub": ('Medicare.gov: Medicare Coverage of Therapy Services (Product No. 10988)',
                             'https://medicare.gov/publications/10988-medicare-coverage-of-therapy-services.pdf'),
    "cms_therapy": ('CMS: Therapy services (KX modifier thresholds and targeted medical review)',
                    'https://www.cms.gov/medicare/coding-billing/therapy-services'),
    "cms_jimmo": ('CMS: Jimmo v. Sebelius settlement agreement',
                  'https://www.cms.gov/medicare/settlements/jimmo'),
    "medicare_protections": ('Medicare.gov: Your Medicare protections (Advance Beneficiary Notice)',
                             'https://www.medicare.gov/basics/your-medicare-rights/your-protections'),
    "hcgov_coverage": ('HealthCare.gov: What Marketplace health insurance plans cover',
                       'https://www.healthcare.gov/coverage/'),
    "cfr_156115": ('45 CFR 156.115 (provision of essential health benefits, including habilitative services)',
                   'https://www.law.cornell.edu/cfr/text/45/156.115'),
    "cms_nbpp2016": ('CMS fact sheet: Final HHS Notice of Benefit and Payment Parameters for 2016',
                     'https://www.cms.gov/newsroom/fact-sheets/final-hhs-notice-benefit-and-payment-parameters-2016'),
    "medicaid_benefits": ('Medicaid.gov: Mandatory and optional Medicaid benefits',
                          'https://www.medicaid.gov/medicaid/benefits/mandatory-optional-medicaid-benefits'),
    "medicaid_epsdt": ('Medicaid.gov: Early and Periodic Screening, Diagnostic, and Treatment (EPSDT)',
                       'https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment'),
    "medicare_compare": ('Medicare.gov: Compare Original Medicare and Medicare Advantage',
                         'https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/your-coverage-options/compare-original-medicare-medicare-advantage'),
    "medicare_hh": ('Medicare.gov: Home health services',
                    'https://www.medicare.gov/coverage/home-health-services'),
    "cms_bp7": ('CMS: Medicare Benefit Policy Manual, Chapter 7 — Home Health Services',
                'https://www.cms.gov/files/document/bp102c07pdf'),
    "cfr_40942": ('42 CFR 409.42 (beneficiary qualifications for Medicare home health coverage)',
                  'https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-B/part-409/subpart-E/section-409.42'),
    "usc_1395x": ('42 U.S.C. 1395x(m) (Social Security Act §1861(m): home health services, "part-time or intermittent")',
                  'https://www.law.cornell.edu/uscode/text/42/1395x'),
    "cms_hhccn": ('CMS: Home Health Change of Care Notice (HHCCN), Form CMS-10280',
                  'https://www.cms.gov/medicare/forms-notices/beneficiary-notices-initiative/ffs-hhccn'),
    "cfr_44070": ('42 CFR 440.70 (Medicaid home health services)',
                  'https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-C/part-440/subpart-A/section-440.70'),
    "cms_rcd": ('CMS: Review Choice Demonstration for Home Health Services',
                'https://www.cms.gov/data-research/monitoring-programs/medicare-fee-service-compliance-programs/prior-authorization-and-pre-claim-review-initiatives/review-choice-demonstration-home-health-services'),
    "cms_4201_fs": ('CMS fact sheet: 2024 Medicare Advantage and Part D Final Rule (CMS-4201-F)',
                    'https://www.cms.gov/newsroom/fact-sheets/2024-medicare-advantage-and-part-d-final-rule-cms-4201-f'),
    "cfr_422138": ('42 CFR 422.138 (Medicare Advantage prior authorization)',
                   'https://www.law.cornell.edu/cfr/text/42/422.138'),
    "medicare_dxtests": ('Medicare.gov: Diagnostic non-laboratory tests',
                         'https://www.medicare.gov/coverage/diagnostic-non-laboratory-tests'),
    "cfr_149110": ('45 CFR 149.110 (emergency services without prior authorization, plan years from 2022)',
                   'https://www.law.cornell.edu/cfr/text/45/149.110'),
    "cms_auc": ('CMS: Appropriate Use Criteria Program',
                'https://www.cms.gov/medicare/quality/appropriate-use-criteria-program'),
    "cms_0057": ('CMS fact sheet: Interoperability and Prior Authorization Final Rule (CMS-0057-F)',
                 'https://www.cms.gov/newsroom/fact-sheets/cms-interoperability-prior-authorization-final-rule-cms-0057-f'),
    "hcgov_preauth": ('HealthCare.gov glossary: Preauthorization',
                      'https://www.healthcare.gov/glossary/preauthorization/'),
    # added 2026-11-16
    "medicare_snf": ('Medicare.gov: Skilled nursing facility care',
                     'https://www.medicare.gov/coverage/skilled-nursing-facility-care'),
    "medicare_snf_pub": ('Medicare.gov: Medicare Coverage of Skilled Nursing Facility Care (Product No. 10153)',
                         'https://www.medicare.gov/publications/10153-medicare-coverage-of-skilled-nursing-facility-care-508.pdf'),
    "cms_2026_costs": ('CMS fact sheet: 2026 Medicare Parts A & B Premiums and Deductibles',
                       'https://www.cms.gov/newsroom/fact-sheets/2026-medicare-parts-b-premiums-deductibles'),
    "medicare_status": ('Medicare.gov: Inpatient or outpatient hospital status affects your costs',
                        'https://www.medicare.gov/coverage/inpatient-hospital-care/inpatient-outpatient-status'),
    "medicare_status_appeal": ('Medicare.gov: Appealing a change in status during a hospital stay',
                               'https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare/denial-part-a-hospital-status'),
    "cms_alexander": ('CMS: Hospital appeals — change of inpatient status (Alexander v. Azar)',
                      'https://www.cms.gov/medicare/appeals-grievances/original-medicare-appeals/hospital-appeals-change-inpatient-status-alexander-v-azar'),
    "medicare_dme_pub": ('Medicare.gov: Medicare Coverage of Durable Medical Equipment & Other Devices (Product No. 11045)',
                         'https://www.medicare.gov/publications/11045-medicare-coverage-of-dme-and-other-devices.pdf'),
    "medicare_benefits_pub": ('Medicare.gov: Your Medicare Benefits (Product No. 10116)',
                              'https://www.medicare.gov/publications/10116-your-medicare-benefits.pdf'),
    "medicare_wheelchairs_pub": ('Medicare.gov: Medicare Coverage of Wheelchairs & Scooters (Product No. 11046)',
                                 'https://www.medicare.gov/publications/11046-medicare-coverage-of-wheelchairs-scooters.pdf'),
    "cms_dmepos_pa": ('CMS: Prior Authorization Process for Certain DMEPOS Items',
                      'https://www.cms.gov/data-research/monitoring-programs/medicare-fee-service-compliance-programs/prior-authorization-and-pre-claim-review-initiatives/prior-authorization-process-certain-durable-medical-equipment-prosthetics-orthotics-and-supplies'),
    "medicare_ambulance": ('Medicare.gov: Ambulance services coverage',
                           'https://www.medicare.gov/coverage/ambulance-services'),
    "medicare_ambulance_pub": ('Medicare.gov: Medicare Coverage of Ambulance Services (Product No. 11021)',
                               'https://www.medicare.gov/publications/11021-medicare-coverage-of-ambulance-services.pdf'),
    "cfr_41040": ('42 CFR 410.40 (Medicare coverage of ambulance services)',
                  'https://www.law.cornell.edu/cfr/text/42/410.40'),
    "cms_rsnat": ('CMS: Prior Authorization of Repetitive, Scheduled Non-Emergent Ambulance Transport (RSNAT)',
                  'https://www.cms.gov/data-research/monitoring-programs/medicare-fee-service-compliance-programs/prior-authorization-and-pre-claim-review-initiatives/prior-authorization-repetitive-scheduled-non-emergent-ambulance-transport-rsnat'),
    "cms_gapb_report": ('CMS: Report of the Advisory Committee on Ground Ambulance and Patient Billing (March 2024)',
                        'https://www.cms.gov/files/document/report-advisory-committee-ground-ambulance-and-patient-billing.pdf'),
    "kff_ground_amb": ('KFF: Ground Ambulance Rides and Potential for Surprise Billing (June 2021)',
                       'https://www.kff.org/private-insurance/ground-ambulance-rides-and-potential-for-surprise-billing/'),
    "hcgov_emergency": ('HealthCare.gov: Getting emergency care',
                        'https://www.healthcare.gov/using-marketplace-coverage/getting-emergency-care/'),
    "medicaid_transport": ('Medicaid.gov: Assurance of Transportation',
                           'https://www.medicaid.gov/medicaid/benefits/assurance-of-transportation'),
    "cms_smd23006": ('CMS: State Medicaid Director Letter #23-006, Medicaid Transportation Coverage Guide (Sept. 2023)',
                     'https://www.medicaid.gov/federal-policy-guidance/downloads/smd23006.pdf'),
    "hcgov_prev_women": ('HealthCare.gov: Preventive care benefits for women',
                         'https://www.healthcare.gov/preventive-care-women/'),
    "hcgov_preventive": ('HealthCare.gov: Preventive health services',
                         'https://www.healthcare.gov/coverage/preventive-care-benefits/'),
    "hcgov_grandfathered": ('HealthCare.gov: Grandfathered health insurance plans',
                            'https://www.healthcare.gov/health-care-law-protections/grandfathered-plans/'),
    "uspstf_brca": ('USPSTF: BRCA-Related Cancer: Risk Assessment, Genetic Counseling, and Genetic Testing (2019)',
                    'https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/brca-related-cancer-risk-assessment-genetic-counseling-and-genetic-testing'),
    "kff_braidwood": ('KFF: Kennedy v. Braidwood — The Supreme Court Upheld ACA Preventive Services (June 2025)',
                      'https://www.kff.org/affordable-care-act/kennedy-v-braidwood-the-supreme-court-upheld-aca-preventive-services-but-thats-not-the-end-of-the-story/'),
    "kff_brca": ('KFF: Coverage of Breast Cancer Screening and Prevention Services (Apr. 2025)',
                 'https://www.kff.org/womens-health-policy/coverage-of-breast-cancer-screening-and-prevention-services/'),
    "medicare_labtests": ('Medicare.gov: Diagnostic laboratory tests',
                          'https://www.medicare.gov/coverage/diagnostic-laboratory-tests'),
    "cms_ncd902": ('CMS: National Coverage Determination 90.2, Next Generation Sequencing (NGS)',
                   'https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?NCDId=372'),
    "cfr_41032": ('42 CFR 410.32 (Medicare diagnostic tests must be ordered by the treating physician)',
                  'https://www.law.cornell.edu/cfr/text/42/410.32'),
    "cfr_41115": ('42 CFR 411.15 (Medicare exclusions, including screening exams)',
                  'https://www.law.cornell.edu/cfr/text/42/411.15'),
    "cms_lcd36499": ('CMS: Local Coverage Determination L36499, BRCA1 and BRCA2 Genetic Testing (First Coast Service Options)',
                     'https://www.cms.gov/medicare-coverage-database/view/lcd.aspx?LCDId=36499'),
    "nhgri_gina": ('NHGRI (genome.gov): Genetic Discrimination',
                   'https://www.genome.gov/about-genomics/policy-issues/Genetic-Discrimination'),
    "nhgri_coverage": ('NHGRI (genome.gov): Coverage and Reimbursement of Genetic Tests',
                       'https://www.genome.gov/about-genomics/policy-issues/Coverage-Reimbursement-of-Genetic-Tests'),
    "epsdt_guide": ('Medicaid.gov: EPSDT — A Guide for States: Coverage in the Medicaid Benefit for Children',
                    'https://www.medicaid.gov/medicaid/benefits/downloads/epsdt-coverage-guide.pdf'),
    "kff_fertility": ("KFF: Women's Access to Fertility Care (Oct. 2026)",
                      'https://www.kff.org/womens-health-policy/womens-access-to-fertility-care/'),
    "kff_ivf_2025": ("KFF: Will Trump's Announcement Expand Access to IVF? (Oct. 2025)",
                     'https://www.kff.org/womens-health-policy/will-trumps-announcement-expand-access-to-ivf/'),
    "kff_infertility_states": ('KFF State Health Facts: Mandated Coverage of Infertility Treatment',
                               'https://www.kff.org/state-health-policy-data/state-indicator/infertility-coverage/'),
    "hcgov_ehb": ('HealthCare.gov: Find out what Marketplace health insurance plans cover',
                  'https://www.healthcare.gov/coverage/what-marketplace-plans-cover/'),
    "cms_roundup_20241018": ('CMS Roundup, October 18, 2024 (state EHB benchmark updates)',
                             'https://www.cms.gov/newsroom/cms-roundup/cms-roundup-october-18-2024'),
    "dmhc_sb729": ('California DMHC: APL 25-021, Implementation of Senate Bill 729 (revised Oct. 2026)',
                   'https://www.dmhc.ca.gov/Portals/0/Docs/OPL/APL25-021ImplementationofSenateBill729(2024)-REVISED(10_5_2026).pdf'),
    "nydfs_infertility": ('New York DFS: FAQ — Health Insurance Coverage for Infertility, Fertility Preservation, and Surrogacy',
                          'https://www.dfs.ny.gov/consumers/health_insurance/infertility_consumer_faq_052621'),
    "dol_faq72": ('DOL/HHS/Treasury: FAQs About Affordable Care Act Implementation Part 72 (Oct. 2025)',
                  'https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/aca-part-72'),
    "cms_bp15": ('CMS: Medicare Benefit Policy Manual, Chapter 15 (Section 20.1, treatment for infertility)',
                 'https://www.cms.gov/Regulations-and-Guidance/Guidance/Manuals/downloads/bp102c15.pdf'),
    # --- 2026-11-30: bariatric surgery, autism/ABA, dental and vision ---
    "ncd_1001": ('CMS: National Coverage Determination 100.1, Bariatric Surgery for Treatment of Co-Morbid Conditions Related to Morbid Obesity',
                 'https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?NCDId=57'),
    "medicare_bariatric": ('Medicare.gov: Bariatric surgery coverage',
                           'https://www.medicare.gov/coverage/bariatric-surgery'),
    "cms_ehb_benchmarks": ('CMS: Information on Essential Health Benefits (EHB) Benchmark Plans',
                           'https://www.cms.gov/marketplace/resources/data/essential-health-benefits'),
    "cms_az_bmp": ('CMS: Arizona EHB Benchmark Plan summary (PY 2025-2027)',
                   'https://www.cms.gov/files/document/az-bmp-summary-py2025-2027.pdf'),
    "cms_ca_bmp": ('CMS: California EHB Benchmark Plan summary (PY 2025-2027)',
                   'https://www.cms.gov/files/document/ca-bmp-summary-py2025-2027.pdf'),
    "cms_ut_bmp": ('CMS: Utah EHB Benchmark Plan summary (PY 2025-2027)',
                   'https://www.cms.gov/files/document/ut-bmp-summary-py2025-2027.pdf'),
    "mia_mandates": ("Maryland Insurance Administration: Maryland's Mandated Benefits for Large Group Plans and Grandfathered Plans",
                     'https://insurance.maryland.gov/Consumer/Documents/publicnew/mandatedbenefits.pdf'),
    "medicaid_obesity": ('Medicaid.gov: Medicaid Can Cover Obesity-Related Services',
                         'https://www.medicaid.gov/about-us/program-history/medicaid-50th-anniversary/entry/47693'),
    "kff_regulation": ('KFF: Health Policy 101 — The Regulation of Private Health Insurance (Oct. 2025)',
                       'https://www.kff.org/patient-consumer-protections/health-policy-101-the-regulation-of-private-health-insurance/'),
    "cms_cib_autism": ('CMS: Informational Bulletin, Clarification of Medicaid Coverage of Services to Children with Autism (July 7, 2014)',
                       'https://www.medicaid.gov/Federal-Policy-Guidance/Downloads/CIB-07-07-14.pdf'),
    "cms_aba_toolkit": ('CMS: State Medicaid & CHIP Applied Behavior Analysis Toolkit (Aug. 2026)',
                        'https://www.medicaid.gov/medicaid/downloads/autism-services-aba-toolkit.pdf'),
    "cms_aba_pr": ('CMS press release: CMS Launches New State Toolkit to Protect Children with Autism (Aug. 4, 2026)',
                   'https://www.cms.gov/newsroom/press-releases/cms-launches-new-state-toolkit-protect-children-autism-strengthen-oversight-applied-behavior'),
    "dol_faq39": ('DOL/HHS/Treasury: FAQs About Mental Health and Substance Use Disorder Parity Implementation, Part 39 (Sept. 2019)',
                  'https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/aca-part-39-final'),
    "dol_rtc2024": ('DOL/HHS/Treasury: 2024 MHPAEA Report to Congress',
                    'https://www.dol.gov/sites/dolgov/files/ebsa/laws-and-regulations/laws/mental-health-parity/report-to-congress-2024.pdf'),
    "hcgov_habilitative": ('HealthCare.gov glossary: Habilitative/habilitation services',
                           'https://www.healthcare.gov/glossary/habilitative-habilitation-services/'),
    "cdi_autism": ('California Department of Insurance: CDI Action to Secure Insurance Coverage for Autism',
                   'https://www.insurance.ca.gov/01-consumers/110-health/60-resources/05-autism/'),
    "nydfs_cl2014_06": ('New York DFS: Insurance Circular Letter No. 6 (2014), Standards for Insurance Coverage for Applied Behavior Analysis',
                        'https://www.dfs.ny.gov/industry_guidance/circular_letters/cl2014_06'),
    "tdi_parity_2026": ('Texas Department of Insurance: Mental Health Parity Annual Report (Aug. 2026)',
                        'https://tdi.texas.gov/reports/documents/mental-health-parity-annual-report.pdf'),
    "opm_cl2016_07": ('OPM: FEHB Carrier Letter 2016-07, 2017 HMO Technical Guidance',
                      'https://www.opm.gov/healthcare-insurance/carriers/fehb/2016/2016-07.pdf'),
    "tricare_aba": ('TRICARE: Applied Behavior Analysis',
                    'https://tricare.mil/CoveredServices/IsItCovered/AppliedBehaviorAnalysis'),
    "medicare_dental": ('Medicare.gov: Dental service coverage',
                        'https://www.medicare.gov/coverage/dental-services'),
    "cms_dental": ('CMS: Medicare Dental Coverage',
                   'https://www.cms.gov/medicare/coverage/dental'),
    "cfr_41115_ecfr": ('42 CFR 411.15 (Medicare exclusions, including dental services, eCFR)',
                       'https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-B/part-411/subpart-A/section-411.15'),
    "cms_pfs2025": ('CMS fact sheet: Calendar Year 2025 Medicare Physician Fee Schedule Final Rule',
                    'https://www.cms.gov/newsroom/fact-sheets/calendar-year-cy-2025-medicare-physician-fee-schedule-final-rule'),
    "medicare_notcovered": ("Medicare.gov: What's not covered by Original Medicare",
                            'https://www.medicare.gov/providers-services/original-medicare/not-covered'),
    "medicare_cataract": ('Medicare.gov: Cataract surgery coverage',
                          'https://www.medicare.gov/coverage/cataract-surgery'),
    "medicare_diabetic_eye": ('Medicare.gov: Eye exams (for diabetes)',
                              'https://www.medicare.gov/coverage/eye-exams-for-diabetes'),
    "medicare_glaucoma": ('Medicare.gov: Glaucoma test coverage',
                          'https://www.medicare.gov/coverage/glaucoma-screenings'),
    "kff_ma2026": ('KFF: Medicare Advantage in 2026 — Premiums, Out-of-Pocket Limits, Supplemental Benefits, and Prior Authorization',
                   'https://www.kff.org/medicare/medicare-advantage-in-2026-premiums-out-of-pocket-limits-supplemental-benefits-and-prior-authorization/'),
    "hcgov_dental": ('HealthCare.gov: Dental coverage in the Health Insurance Marketplace',
                     'https://www.healthcare.gov/coverage/dental-coverage/'),
    "hcgov_vision": ('HealthCare.gov glossary: Vision coverage',
                     'https://www.healthcare.gov/glossary/vision-or-vision-coverage/'),
    "medicaid_dental": ('Medicaid.gov: Dental care',
                        'https://www.medicaid.gov/medicaid/benefits/dental-care'),
    "oid_dental": ('Oklahoma Insurance Department: Medically Necessary Dental Procedure for Disabled or Minors (Bulletin, Jan. 2010)',
                   'https://www.oid.ok.gov/wp-content/uploads/2019/10/Medically-Necessary-Dental-Procedure-for-Minors.pdf'),
    "cfr_405910": ('42 CFR 405.910 (appointed representatives in Medicare appeals)',
                   'https://www.law.cornell.edu/cfr/text/42/405.910'),
    "medicare_forms_appeals": ('Medicare.gov: Appeals forms',
                               'https://www.medicare.gov/basics/forms-publications-mailings/forms/appeals'),
    "omha_rep": ('HHS Office of Medicare Hearings and Appeals: Your right to representation',
                 'https://hhs.gov/about/agencies/omha/filing-an-appeal/your-right-to-representation/index.html'),
    "medicare_someone": ('Medicare.gov: Can someone file an appeal for me?',
                         'https://medicare.gov/claims-appeals/file-an-appeal/can-someone-file-an-appeal-for-me'),
    "cms_cd_guidance2026": ('CMS: Parts C & D Enrollee Grievances, Organization/Coverage Determinations, and Appeals Guidance (2026)',
                            'https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/CMS/medicare-managed-care-and-part-d-appeals-guidance-2026-final-508v.pdf'),
    "cfr_438402_lii": ('42 CFR 438.402 (Medicaid managed care grievances and appeals: who may file)',
                       'https://www.law.cornell.edu/cfr/text/42/438.402'),
    "cfr_438404": ('42 CFR 438.404 (Medicaid notice of adverse benefit determination)',
                   'https://www.law.cornell.edu/cfr/text/42/438.404'),
    "cfr_438406": ('42 CFR 438.406 (Medicaid handling of grievances and appeals, including the case file)',
                   'https://www.law.cornell.edu/cfr/text/42/438.406'),
    "hhs_access": ('HHS: Your Rights Under HIPAA to Access Your Health Information',
                   'https://www.hhs.gov/hipaa/for-individuals/right-to-access/'),
    "medicare_plan_complaints": ('Medicare.gov: Filing complaints about your health or drug plan',
                                 'https://Medicare.gov/claims-appeals/file-a-complaint-grievance/filing-complaints-about-your-health-or-drug-plan'),
    "cms_ma_grievances": ('CMS: Grievances (Medicare health plans)',
                          'https://cms.gov/medicare/appeals-grievances/managed-care/grievances'),
    "cms_mbo": ('CMS: Medicare Beneficiary Ombudsman',
                'https://www.cms.gov/Center/Special-Topic/Ombudsman/Medicare-Beneficiary-Ombudsman-Home'),
    "tdi_complaint": ('Texas Department of Insurance: How to file a health insurance complaint',
                      'https://tdi.texas.gov/consumer/file-health-cmplnt.html'),
    "tdi_process": ('Texas Department of Insurance: Consumer complaint process',
                    'https://tdi.texas.gov/insured/documents/consumer-complaint-process.pdf'),
    "tdi_notreg": ("Texas Department of Insurance: Getting help with a health plan TDI doesn't regulate",
                   'https://tdi.texas.gov/consumer/getting-help-with-a-health-plan-that-tdi-doesnt-regulate.html'),
    "dmhc_plan_first": ('California Department of Managed Health Care: How to file a complaint with your health plan',
                        'https://dmhc.ca.gov/file-a-complaint/contact-your-health-plan.aspx'),
    "wa_oic_complaints": ('Washington Office of the Insurance Commissioner: Consumer complaint center FAQ',
                          'https://insurance.wa.gov/consumer-complaint-center-faq'),
    "hcgov_help": ('HealthCare.gov: How can I get consumer help if I have insurance?',
                   'https://healthcare.gov/how-can-i-get-consumer-help-if-i-have-insurance'),
    # --- 2026-12-14: Medicaid fair hearings, self-funded plans, EOB vs denial letter ---
    "cfr_431e": ('42 CFR Part 431, Subpart E (Medicaid fair hearings for applicants and beneficiaries)',
                 'https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-C/part-431/subpart-E'),
    "cfr_431240": ('42 CFR 431.240 (conducting the hearing)',
                   'https://www.law.cornell.edu/cfr/text/42/431.240'),
    "cfr_431242": ('42 CFR 431.242 (procedural rights of the applicant or beneficiary)',
                   'https://www.law.cornell.edu/cfr/text/42/431.242'),
    "cms_fairhearings": ('CMS: Understanding Medicaid Fair Hearings (Mar. 2024)',
                         'https://www.medicaid.gov/resources-for-states/downloads/mdcid-fair-hrings-prtnr-rsurce.pdf'),
    "tx_hhsc_fh": ('Texas Health and Human Services: Fair and fraud hearings — frequently asked questions',
                   'https://hhs.texas.gov/services/your-rights/fair-fraud-hearings/fair-fraud-hearings-frequently-asked-questions'),
    "ny_otda_fh": ('New York OTDA: Fair hearings — frequently asked questions',
                   'https://otda.ny.gov/hearings/faq.asp'),
    "ny_otda_phone": ('New York OTDA: Telephone hearings',
                      'https://otda.ny.gov/hearings/telephonic-hearings.asp'),
    "cdss_hearings": ('California Department of Social Services: State Hearings — general information',
                      'https://www.cdss.ca.gov/inforesources/state-hearings/general-information'),
    "cms_cib_20251118": ('CMS: CMCS Informational Bulletin on P.L. 119-21 Medicaid eligibility provisions (Nov. 18, 2025)',
                         'https://www.medicaid.gov/federal-policy-guidance/downloads/cib11182025.pdf'),
    "cms_2454_fs": ('CMS fact sheet: Medicaid Community Engagement Requirement interim final rule (CMS-2454-IFC, June 2026)',
                    'https://cms.gov/newsroom/fact-sheets/medicaid-community-engagement-requirement-certain-individuals-interim-final-rule-comment-period-cms'),
    "tdi_fi_si": ('Texas Department of Insurance: Fully insured vs. self-insured health plans',
                  'https://tdi.texas.gov/tips/fully-insured-vs-self-insured.html'),
    "tdi_selffunded": ('Texas Department of Insurance: Self-funded health plans',
                       'https://tdi.texas.gov/CONSUMER/selffundedplans.html'),
    "nh_selffunded": ('New Hampshire Insurance Department: Understand self-funded or self-insured health plans',
                      'https://insurance.nh.gov/consumers/health-insurance/healthcare-and-long-term-care-appeals/understand-self-funded-or-self'),
    "cms_nsa_protections": ('CMS: No Surprises Act — Overview of Key Consumer Protections',
                            'https://www.cms.gov/files/document/nsa-keyprotections.pdf'),
    "dol_mhpaea_fs": ('DOL fact sheet: The Mental Health Parity and Addiction Equity Act (MHPAEA)',
                      'https://www.dol.gov/sites/dolgov/files/EBSA/about-ebsa/our-activities/resource-center/fact-sheets/mental-health-parity-equity-act.pdf'),
    "dol_compliance_guide": ('DOL/EBSA: Health Benefits Coverage Under Federal Law (compliance assistance guide)',
                             'https://www.dol.gov/sites/dolgov/files/ebsa/about-ebsa/our-activities/resource-center/publications/compliance-assistance-guide.pdf'),
    "cfr_2590_2719": ('29 CFR 2590.715-2719 (internal claims and appeals and external review for group health plans)',
                      'https://www.law.cornell.edu/cfr/text/29/2590.715-2719'),
    "dol_tr2011_02": ('DOL Technical Release 2011-02 (external review for self-insured plans, June 2011)',
                      'https://www.dol.gov/sites/default/files/ebsa/employers-and-advisers/guidance/technical-releases/11-02.pdf'),
    "va_scc_ext": ('Virginia State Corporation Commission, Bureau of Insurance: External Review',
                   'https://scc.virginia.gov/pages/External-Review-(1)'),
    "dol_erisa": ('DOL: Employee Retirement Income Security Act (ERISA)',
                  'https://www.dol.gov/general/topic/health-plans/erisa'),
    "dol_planinfo": ('DOL: Plan Information (your right to plan documents)',
                     'https://www.dol.gov/general/topic/health-plans/planinformation'),
    "cms_nonfed_checklist": ('CMS: Market reform provisions for self-funded, non-federal governmental plans (checklist)',
                             'https://www.cms.gov/CCIIO/Resources/Forms-Reports-and-Other-Resources/Downloads/Market-Reforms-ACA-and-HIPAA-non-grandfathered-plan-provisions.pdf'),
    "cms_eob": ('CMS: Medical bill rights — How to read an explanation of benefits (EOB)',
                'https://cms.gov/medical-bill-rights/help/guides/explanation-of-benefits'),
    "mia_eob": ('Maryland Insurance Administration: Explanation of Benefits',
                'https://insurance.maryland.gov/Consumer/Pages/EOB.aspx'),
    "medicare_msn_page": ('Medicare.gov: Medicare Summary Notice (MSN)',
                          'https://medicare.gov/basics/forms-publications-mailings/mailings/costs-and-coverage/medicare-summary-notice'),
    "medicare_partd_eob": ('Medicare.gov: Explanation of Benefits (Medicare drug plans)',
                           'https://www.medicare.gov/basics/forms-publications-mailings/mailings/costs-and-coverage/explanation-of-benefits'),
    "naic_pa": ('NAIC: Prior Authorization White Paper (adopted by committee Dec. 10, 2025)',
                'https://content.naic.org/sites/default/files/inline-files/pa-white-paper-adopted-12.10.2025-by-cmte.pdf'),
    "md_p2p": ('Maryland Insurance Article § 15-10B-06 (determinations by private review agents)',
               'https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gin&section=15-10B-06&enactments=false'),
    "co_p2p": ('Colorado Division of Insurance: Amended Regulation 4-2-17 (effective Jan. 1, 2026)',
               'https://doi.colorado.gov/sites/doi/files/documents/Amended%20Regulation%204-2-17.pdf'),
    "nh_p2p": ('New Hampshire RSA 420-E:4-b (prior authorization, including peer-to-peer review)',
               'https://gc.nh.gov/rsa/html/XXXVII/420-E/420-E-4-b.htm'),
    "medicare_compare": ('Medicare.gov: Compare Original Medicare and Medicare Advantage',
                         'https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/your-coverage-options/compare-original-medicare-medicare-advantage'),
    "tx_p2p": ('28 Tex. Admin. Code § 19.1710 (requirements before issuing an adverse determination)',
               'https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-19-1710'),
    "ny_4903": ('New York Insurance Law § 4903 (utilization review determinations)',
                'https://www.nysenate.gov/legislation/laws/ISC/4903'),
    "cms_cd_guidance": ('CMS: Parts C & D Enrollee Grievances, Organization/Coverage Determinations, and Appeals Guidance',
                        'https://www.cms.gov/medicare/appeals-and-grievances/mmcag/downloads/parts-c-and-d-enrollee-grievances-organization-coverage-determinations-and-appeals-guidance.pdf'),
    "cms_wiser_faq": ('CMS: WISeR Model Frequently Asked Questions',
                      'https://www.cms.gov/priorities/innovation/files/document/wiser-model-frequently-asked-questions'),
    "cfr_422578": ('42 CFR 422.578 (right to a Medicare Advantage reconsideration)',
                   'https://www.law.cornell.edu/cfr/text/42/422.578'),
    "cfr_149420": ('45 CFR 149.420 (balance billing by out-of-network providers at in-network facilities)',
                   'https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-B/part-149/subpart-E/section-149.420'),
    "cfr_14930": ('45 CFR 149.30 (surprise billing definitions)',
                  'https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-B/part-149/subpart-A/section-149.30'),
    "usc_300gg132": ('42 U.S.C. 300gg-132 (balance billing for non-emergency services at in-network facilities)',
                     'https://www.law.cornell.edu/uscode/text/42/300gg-132'),
    "cfr_2590716": ('29 CFR 2590.716-5 (preventing surprise bills for non-emergency services)',
                    'https://www.law.cornell.edu/cfr/text/29/2590.716-5'),
    "cms_nsa_toolkit": ('CMS: No Surprises Act Toolkit for Consumer Advocates',
                        'https://www.cms.gov/files/document/nsa-toolkit-combined.pdf'),
    "cms_nsa_helping": ('CMS: Helping Consumers Protect Their Rights Under the No Surprises Act',
                        'https://www.cms.gov/files/document/nsa-helping-consumers.pdf'),
    "cms_nsa_forms": ('CMS: Standard Notice and Consent Documents Under the No Surprises Act',
                      'https://www.cms.gov/files/document/standard-notice-consent-forms-nonparticipating-providers-emergency-facilities-regarding-consumer.pdf'),
    "dol_nsa": ('DOL/EBSA: Avoid Surprise Healthcare Expenses — How the No Surprises Act Can Protect You',
                'https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/publications/avoid-surprise-healthcare-expenses'),
    "x12_group": ('X12: Claim Adjustment Group Codes',
                  'https://x12.org/codes/claim-adjustment-group-codes'),
    "cms_ch22": ('CMS: Medicare Claims Processing Manual, Chapter 22 (remittance advice)',
                 'https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c22.pdf'),
    "cms_remit": ('CMS: Health Care Payment and Remittance Advice',
                  'https://www.cms.gov/medicare/coding-billing/electronic-billing/health-care-payment-remittance-advice'),
    "medicare_cob": ('Medicare.gov: How Medicare Works with Other Insurance (publication 02179)',
                     'https://www.medicare.gov/publications/02179-how-medicare-works-with-other-insurance.pdf'),
    "naic_using": ('NAIC: Consumer Guide to Using Your Health Plan',
                   'https://content.naic.org/sites/default/files/publication-consumer-using-your-health-plan.pdf'),
    "x12_faq": ('X12: External code list FAQs (how code lists are maintained)',
                'https://x12.org/codes/faq'),
}

# hub tags: plan:<id> or reason:<id> or start
ARTICLES = [
# ---------------------------------------------------------------------------
{
"slug": "how-to-appeal-a-health-insurance-denial",
"tags": ["start"],
"title": "How to Appeal a Health Insurance Denial: 6 Steps That Work",
"h1": "How to appeal a health insurance denial",
"desc": "Your claim was denied. Here are the six steps to appeal it: find your deadline, learn the real reason, get the right papers, and send a letter that answers it.",
"minutes": 6,
"short": "<p><strong>Short answer:</strong> Find the date on your denial letter and work out your deadline first. Then find the exact reason for the denial, gather what answers it (usually a letter from your doctor), and send a written appeal to the address on the letter before the deadline. Most people never appeal, and many who do win.</p>",
"body": """
<h2>Why it's worth appealing</h2>
<p>Denials are common, and appeals are rare. In 2024, insurers on HealthCare.gov denied about 19% of in-network claims, but consumers appealed fewer than 1% of those denials. Insurers upheld 66% of the denials that were appealed, which means about a third were not upheld on that first appeal.</p>
<p>In Medicare Advantage, insurers fully or partly denied 7.7% of prior authorization requests in 2024. Only 11.5% of those denials were appealed, and 80.7% of the appealed denials were fully or partly overturned.</p>
<p>You can't win an appeal you don't file.</p>

<h2>Step 1: Find your deadline</h2>
<p>Your deadline depends on the type of plan you have, and it usually counts from the date printed on the denial letter:</p>
<ul>
<li><strong>Medicare Advantage:</strong> 65 days from the date of the notice.</li>
<li><strong>Original Medicare:</strong> 120 days from when you receive the Medicare Summary Notice.</li>
<li><strong>Marketplace (ACA) or job-based plan:</strong> 180 days from when you receive the denial.</li>
<li><strong>Medicaid managed care:</strong> 60 days from the date on the notice.</li>
</ul>
<p>If your letter states its own deadline, use whichever date comes first. Our <a href="/deadline/">free deadline calculator</a> does the math for you.</p>

<h2>Step 2: Find the real reason</h2>
<p>Every appeal has to answer the reason the plan gave. Look for the sentence that starts "We denied this because…" and for any code like CO-197 or CO-50. Most denials fall into one of these groups:</p>
<ul>
<li><a href="/guides/not-medically-necessary-denial/">Not medically necessary</a></li>
<li><a href="/guides/prior-authorization-denial/">No prior authorization</a></li>
<li><a href="/guides/not-covered-denial/">Not a covered benefit</a></li>
<li><a href="/guides/out-of-network-denial/">Out of network</a></li>
<li>Missing or wrong information, which the provider's billing office can often fix with a corrected claim. <a href="/guides/billing-coding-error-denial/">What to do</a></li>
</ul>
<p>Not sure what your letter says? Read <a href="/guides/how-to-read-a-denial-letter/">how to read a denial letter</a>.</p>

<h2>Step 3: Decide if it's urgent</h2>
<p>If waiting could seriously harm your health, for example during ongoing treatment, call your plan today and ask for an <a href="/guides/urgent-expedited-appeal/"><strong>expedited (fast) appeal</strong></a>. Plans generally have to decide those within 72 hours.</p>
<p class="answer"><strong>On Medicare and being discharged?</strong> If you're being discharged from the hospital, or your skilled nursing, home health or rehab care is ending, don't call your plan. Call the Quality Improvement Organization (QIO) listed on your notice right away. For a hospital discharge, call before you leave the hospital.</p>

<h2>Step 4: Gather what answers the reason</h2>
<ul>
<li>A copy of the denial letter.</li>
<li>For medical necessity denials: a <strong><a href="/guides/letter-of-medical-necessity/">letter of medical necessity</a></strong> from your doctor that answers the plan's reason point by point, plus office notes and test results.</li>
<li>For coverage denials: the page of your plan documents that covers the service.</li>
<li>You can ask the plan for free copies of the documents and the clinical criteria it used to deny you.</li>
</ul>

<h2>Step 5: Write and send the appeal</h2>
<p>Keep it short and specific. Name the claim, quote the reason, answer it, list what you enclosed, and ask the plan to overturn the denial. Send it to the appeals address on the denial letter, and keep a copy and proof of the date you sent it.</p>

<h2>Step 6: If the plan says no again</h2>
<p>Most plans have a next level. For Marketplace and many job-based plans, that's an <a href="/guides/external-review/">independent external review</a>, where reviewers outside your insurance company decide. In Medicare Advantage, a denial of a medical service that the plan upholds is sent on to an independent reviewer automatically. For <a href="/guides/prescription-drug-denial/">prescription drugs</a>, you have to request it yourself. <a href="/states/">Find your state's program</a>.</p>
<p>Helping a parent, spouse or friend? See <a href="/guides/appeal-for-a-family-member/">appealing for a family member</a>.</p>
<p>Want to see exactly what the plan relied on? See <a href="/guides/request-claim-file-and-criteria/">how to request your claim file and the criteria</a>.</p>
""",
"faq": [
("How long do I have to appeal a health insurance denial?",
 "It depends on your plan: 65 days for Medicare Advantage, 120 days for Original Medicare, 180 days for Marketplace and most job-based plans, and 60 days for Medicaid managed care. If your letter states a different deadline, use the earlier date."),
("Do I need a lawyer to appeal?",
 "No. Most appeals are filed by patients or family members with a letter and supporting records. For complicated cases, free help is available from your state insurance department's consumer line or, for Medicare, your State Health Insurance Assistance Program (SHIP)."),
("What are my chances of winning?",
 "There is no single number. In KFF's 2024 data, insurers upheld 66% of appealed Marketplace denials, so about a third were not upheld on that appeal. In Medicare Advantage, 80.7% of appealed prior authorization denials were fully or partly overturned."),
],
"related": ["how-to-read-a-denial-letter", "not-medically-necessary-denial", "external-review"],
"sources": ["kff_aca", "kff_ma", "cms_partc", "cfr_405942", "erisa", "cfr_438402", "hcgov_internal"],
},
# ---------------------------------------------------------------------------
{
"slug": "how-to-read-a-denial-letter",
"tags": ["start"],
"title": "How to Read a Health Insurance Denial Letter (Line by Line)",
"h1": "How to read a health insurance denial letter",
"desc": "Where to find the five things that matter on a denial letter: the date, the reason, the codes, the deadline and the appeals address.",
"minutes": 5,
"short": "<p><strong>Short answer:</strong> Find five things: the <strong>date of the notice</strong>, the <strong>reason</strong> for the denial, any <strong>codes</strong> (like CO-197), the <strong>deadline</strong> to appeal, and the <strong>address</strong> where appeals go. Those five tell you what to argue and when it's due.</p>",
"body": """
<h2>1. The date of the notice</h2>
<p>Usually near the top, labeled "Notice date," "Date of this notice," or just a date under the letterhead. Your appeal deadline almost always counts from this date or from the day you received the letter. Write down both.</p>

<h2>2. The reason</h2>
<p>Look for a section called "Why we denied your request," "Reason for denial," or "Explanation." Copy the exact words. Your appeal has to answer this sentence, not the denial in general.</p>

<h2>3. The codes</h2>
<p>Some Explanation of Benefits forms, and most provider billing statements, show a code made of two letters and a number, such as <strong>CO-197</strong>. Your plan's own letter may use its own codes instead. The letters are a "group code." CO means the provider's contract with the plan applies, and PR means the amount is patient responsibility. The number is a standard Claim Adjustment Reason Code. A few common ones:</p>
<ul>
<li><strong>197:</strong> prior authorization was missing. <a href="/guides/prior-authorization-denial/">What to do</a></li>
<li><strong>50:</strong> the plan says the service wasn't medically necessary. <a href="/guides/not-medically-necessary-denial/">What to do</a></li>
<li><strong>96:</strong> non-covered charge. <a href="/guides/not-covered-denial/">What to do</a></li>
<li><strong>16:</strong> the claim is missing information or has a billing error, which the provider's billing office can often fix. <a href="/guides/billing-coding-error-denial/">What to do</a></li>
<li><strong>29:</strong> the claim was filed after the plan's time limit. That's usually the provider's problem to fix, not yours. <a href="/guides/timely-filing-denial/">What to do</a></li>
</ul>

<h2>4. The deadline</h2>
<p>Look in "Your appeal rights" or "If you disagree." It will say something like "within 65 days of the date of this notice" or "within 180 days of receiving this notice." If it counts from when you <em>received</em> the letter, note the day it arrived, or count from the notice date to be safe. <a href="/deadline/">Check your deadline here</a>.</p>

<h2>5. The appeals address</h2>
<p>The letter tells you where to send an appeal, and sometimes a fax number or online portal. Send it there, not to the general customer service address.</p>

<h2>Also worth noting</h2>
<ul>
<li><strong>Plan type.</strong> "Medicare Advantage," "Marketplace," "employer plan," or "Medicaid" changes your deadline and your next steps.</li>
<li><strong>Who decided.</strong> Some letters say a physician reviewer made the decision. That helps you ask for a reviewer in the same specialty on appeal.</li>
<li><strong>Urgent language.</strong> If you're in ongoing treatment, ask for an expedited (72-hour) appeal.</li>
</ul>
<p>Want to see exactly what the plan relied on? See <a href="/guides/request-claim-file-and-criteria/">how to request your claim file and the criteria</a>.</p>
<p>Only have an Explanation of Benefits? See <a href="/guides/eob-vs-denial-letter/">EOB vs. denial letter: how to tell the difference</a>.</p>
<p>Looking up a code? See <a href="/guides/denial-codes-explained/">our denial code cheat sheet</a>.</p>
""",
"faq": [
("What does CO mean on a denial?",
 "CO is a group code meaning 'contractual obligation': the adjustment is governed by the provider's contract with the plan. PR means 'patient responsibility.' The number after it is the standard reason code."),
("Is an Explanation of Benefits (EOB) the same as a denial letter?",
 "Not exactly. An EOB explains how a claim was processed and may show a denial and its codes. A formal denial notice also explains your appeal rights and deadline. If you only have an EOB, call the plan and ask for the written denial notice."),
],
"related": ["how-to-appeal-a-health-insurance-denial", "prior-authorization-denial", "not-medically-necessary-denial"],
"sources": ["x12", "erisa", "cms_partc"],
},
# ---------------------------------------------------------------------------
{
"slug": "medicare-advantage-appeal",
"tags": ["plan:medicare_advantage"],
"title": "Medicare Advantage Denial Appeal: 65-Day Deadline & Steps",
"h1": "How to appeal a Medicare Advantage denial",
"desc": "Medicare Advantage gives you 65 days to ask for a reconsideration. Here's how to file, how fast the plan must answer, and what happens if it says no again.",
"minutes": 6,
"short": "<p><strong>Short answer:</strong> Ask your plan for a <strong>reconsideration</strong> within <strong>65 days</strong> of the date on the denial notice. If it's urgent, ask for a fast decision within 72 hours. If the plan still says no, it must send your case to an independent reviewer automatically.</p>",
"body": """
<h2>The odds are on your side</h2>
<p>In 2024, Medicare Advantage insurers fully or partly denied 4.1 million prior authorization requests (7.7%). Only 11.5% of those denials were appealed, but <strong>80.7% of the appealed denials were fully or partly overturned</strong>.</p>

<h2>Your deadline: 65 days</h2>
<p>You have 65 days from the date of the notice to request a reconsideration. If you miss it, you can ask for more time if you have a good reason. Don't count on that; file on time. <a href="/deadline/">Calculate your date</a>.</p>

<h2>How fast the plan must decide</h2>
<ul>
<li><strong>Expedited (urgent):</strong> 72 hours. If your doctor says waiting could seriously harm your health, the plan must speed it up.</li>
<li><strong>Service you haven't received yet:</strong> 30 days (the plan can extend up to 14 days in some cases).</li>
<li><strong>Part B drug:</strong> 7 days.</li>
<li><strong>Payment for care you already got:</strong> 60 days.</li>
</ul>

<h2>How to file</h2>
<ol>
<li>Follow the instructions on the denial notice. Most plans accept a written request by mail or fax, and some take requests by phone or online.</li>
<li>Write a short letter that names the service, quotes the plan's reason, and answers it.</li>
<li>Include a letter from your doctor and the records that support it. For a "not medically necessary" denial, this is the most important piece. <a href="/guides/not-medically-necessary-denial/">See how to answer it</a>.</li>
<li>Keep a copy and proof of the date you sent it.</li>
</ol>
<p>Your doctor can also request the reconsideration for you on a request for a service.</p>

<h2>If the plan says no again</h2>
<p>If the plan upholds its denial, fully or partly, it must automatically forward your case to an <strong>Independent Review Entity</strong>, an outside reviewer Medicare contracts with. You don't need to file anything for this step. Further levels exist after that, including a hearing before an administrative law judge for cases above a set dollar amount.</p>
<p class="answer"><strong>Prescription drug denials work differently.</strong> Everything on this page applies to medical services and Part B drugs. If your plan denied a <strong>prescription (Part D) drug</strong>, the steps and timelines are different, and if the plan says no again you must request the independent review yourself, within 65 days of the plan's decision.</p>

<h2>Free help</h2>
<p>Your State Health Insurance Assistance Program (SHIP) gives free, unbiased Medicare counseling and can help with appeals.</p>
<p>Helping a parent, spouse or friend? See <a href="/guides/appeal-for-a-family-member/">appealing for a family member</a>.</p>
""",
"faq": [
("How long does Medicare Advantage have to answer an appeal?",
 "72 hours for an expedited appeal, 30 days for a service you haven't received, 7 days for a Part B drug, and 60 days for a payment request."),
("Is a Medicare Advantage appeal the same as an Original Medicare appeal?",
 "No. Medicare Advantage starts with a reconsideration by your plan (65 days to file). Original Medicare starts with a redetermination by a Medicare contractor (120 days from receiving your Medicare Summary Notice)."),
("What happens if my Medicare Advantage plan denies my appeal?",
 "For medical services and Part B drugs, the plan must automatically send your case to an Independent Review Entity. For prescription (Part D) drug denials, you must request that review yourself within 65 days."),
],
"related": ["not-medically-necessary-denial", "prior-authorization-denial", "original-medicare-appeal"],
"sources": ["cms_partc", "kff_ma", "ship"],
},
# ---------------------------------------------------------------------------
{
"slug": "original-medicare-appeal",
"tags": ["plan:original_medicare"],
"title": "Original Medicare Appeal: How to Request a Redetermination",
"h1": "How to appeal an Original Medicare denial",
"desc": "In Original Medicare, the first appeal is a redetermination, due 120 days after you get your Medicare Summary Notice. Here's how to file and what comes next.",
"minutes": 5,
"short": "<p><strong>Short answer:</strong> Ask for a <strong>redetermination</strong> within <strong>120 days</strong> of receiving your Medicare Summary Notice. Medicare assumes you got it 5 days after its date, so count 125 days from the date printed on it. The contractor usually decides within 60 days.</p>",
"body": """
<h2>Where the denial shows up</h2>
<p>Original Medicare tells you about denied claims on your <strong>Medicare Summary Notice (MSN)</strong>, which comes every few months, or sooner on Medicare.gov. Find the claim, the reason, and the date of the notice.</p>

<h2>Your deadline: 120 days from receipt</h2>
<p>You have 120 days from the day you receive the MSN. Unless you can show otherwise, Medicare presumes you received it 5 days after the date on it. Counting 125 days from the printed date keeps you safe. <a href="/deadline/">Calculate it here</a>.</p>

<h2>How to file a redetermination</h2>
<ol>
<li>Circle the denied item on your MSN, write why you disagree, sign it, and send a copy to the contractor address on the MSN. Or use form CMS-20027, or a letter.</li>
<li>Include your name, Medicare number, the item or service, the dates of service, and why you think it should be paid.</li>
<li>Add any records that support you, such as a letter from your doctor.</li>
<li>Keep copies of everything.</li>
</ol>

<h2>What happens next</h2>
<ul>
<li><strong>Level 1, redetermination:</strong> the Medicare Administrative Contractor usually decides within 60 days.</li>
<li><strong>Level 2, reconsideration:</strong> if you disagree, ask a Qualified Independent Contractor within 180 days of the redetermination decision.</li>
<li>Further levels include an administrative law judge hearing for cases above a set dollar amount.</li>
</ul>

<h2>Free help</h2>
<p>Your State Health Insurance Assistance Program (SHIP) offers free, one-on-one Medicare counseling.</p>
<p>Being discharged from the hospital or a skilled nursing facility? That uses a different, faster process: see <a href="/guides/hospital-discharge-appeal/">hospital discharge appeals</a> and <a href="/guides/skilled-nursing-facility-denial/">skilled nursing facility stays cut short</a>. Medical equipment denied? See <a href="/guides/durable-medical-equipment-denial/">durable medical equipment denials</a>.</p>
<p>Helping a parent, spouse or friend? See <a href="/guides/appeal-for-a-family-member/">appealing for a family member</a>.</p>
""",
"faq": [
("How long do I have to appeal an Original Medicare claim?",
 "120 days from the day you receive the Medicare Summary Notice. Medicare presumes you received it 5 days after its date."),
("What is a redetermination?",
 "It's the first level of appeal in Original Medicare: a new look at your claim by the Medicare Administrative Contractor that processed it."),
],
"related": ["medicare-advantage-appeal", "how-to-appeal-a-health-insurance-denial", "how-to-read-a-denial-letter"],
"sources": ["cfr_405942", "medicare_appeals", "cms_redet", "ship"],
},
# ---------------------------------------------------------------------------
{
"slug": "aca-marketplace-appeal",
"tags": ["plan:aca_marketplace"],
"title": "Marketplace (ACA) Plan Denial Appeal: 180 Days & Next Steps",
"h1": "How to appeal a Marketplace (ACA) plan denial",
"desc": "If your HealthCare.gov or state Marketplace plan denied a claim, you have 180 days for an internal appeal, then the right to an independent external review.",
"minutes": 6,
"short": "<p><strong>Short answer:</strong> File an <strong>internal appeal</strong> with your insurer within <strong>180 days</strong> of receiving the denial. If the insurer says no again, you can ask for an <strong>independent external review</strong>, and that decision is binding on the insurer.</p>",
"body": """
<h2>Why appeal</h2>
<p>In 2024, Marketplace insurers on HealthCare.gov denied about 19% of in-network claims, yet consumers appealed fewer than 1% of the denials. Insurers upheld 66% of appealed denials, so about a third were not upheld at that first step. External review is a separate chance after that.</p>

<h2>Step 1: Internal appeal, within 180 days</h2>
<p>You have 180 days from receiving the denial notice to ask your insurer to reconsider. <a href="/deadline/">Check your date</a>. The insurer must decide:</p>
<ul>
<li><strong>Urgent care:</strong> within 72 hours.</li>
<li><strong>Service not yet received:</strong> within 30 days.</li>
<li><strong>Service already received:</strong> within 60 days.</li>
</ul>
<p>You have the right to see your claim file and the documents the insurer relied on, free of charge, and to submit your own evidence.</p>

<h2>Step 2: External review</h2>
<p>If the internal appeal fails, you can ask for an <a href="/guides/external-review/">external review</a> by an independent reviewer. Depending on your state, it's run by the state or by the federal process. You generally have 4 months from the final denial, though some states allow longer. <a href="/states/">Find your state</a>.</p>
<p>If your situation is urgent, you can ask for an expedited external review at the same time as an urgent internal appeal.</p>

<h2>What to send</h2>
<ul>
<li>A short letter naming the claim, quoting the reason, and answering it.</li>
<li>Your doctor's letter and records for medical necessity denials. <a href="/guides/not-medically-necessary-denial/">How to answer that reason</a>.</li>
<li>A copy of the denial and of your insurance card.</li>
</ul>
""",
"faq": [
("How long do I have to appeal a Marketplace plan denial?",
 "180 days from receiving the denial notice for the internal appeal. After a final denial, you generally have 4 months to request external review, longer in some states."),
("Is the external review decision final?",
 "If the external reviewer overturns the denial, the insurer must accept it and pay or cover the service."),
],
"related": ["external-review", "employer-plan-appeal", "not-medically-necessary-denial"],
"sources": ["kff_aca", "erisa", "hcgov_internal", "hcgov_external", "cms_ext"],
},
# ---------------------------------------------------------------------------
{
"slug": "employer-plan-appeal",
"tags": ["plan:employer"],
"title": "Employer Health Plan Denial: How to Appeal (180 Days)",
"h1": "How to appeal a denial from a health plan through your job",
"desc": "Job-based health plans must give you 180 days to appeal a denied claim. Here's how the process works, including external review for self-funded plans.",
"minutes": 6,
"short": "<p><strong>Short answer:</strong> You have <strong>180 days</strong> from receiving the denial to file an appeal with the plan. If it still says no, most plans then offer an <strong>independent external review</strong>. Your denial letter says which review process applies.</p>",
"body": """
<h2>Step 1: The plan's internal appeal</h2>
<p>Federal rules give you at least 180 days after you receive a denial to appeal. <a href="/deadline/">Check your date</a>. The plan must decide:</p>
<ul>
<li><strong>Urgent care:</strong> within 72 hours.</li>
<li><strong>Service not yet received:</strong> within 30 days (15 days per level if the plan has two levels).</li>
<li><strong>Service already received:</strong> within 60 days (30 days per level if two levels).</li>
</ul>
<p>You're entitled to free copies of the documents and records relevant to your claim, including the plan provisions and any clinical criteria used.</p>

<h2>Step 2: External review, and which kind</h2>
<p>Which external review you get depends on how the plan is funded:</p>
<ul>
<li><strong>Fully insured plans</strong> (the employer buys coverage from an insurance company) usually use your <a href="/states/">state's external review program</a>.</li>
<li><strong>Self-funded plans</strong> (common at large employers) usually use an accredited independent reviewer that the plan hires under federal rules. Plans run by government employers may use the federal HHS process instead.</li>
</ul>
<p>Your final denial letter must explain the external review option and deadline. If you aren't sure, ask your HR or benefits office whether the plan is "fully insured" or "self-funded."</p>
<p>Why the difference matters, and how to tell which you have: <a href="/guides/self-funded-employer-plans/">self-funded employer plans</a>.</p>
<p>Plans that were in place before March 23, 2010 and haven't changed much ("grandfathered" plans) may not have to offer external review.</p>

<h2>What to send</h2>
<ul>
<li>A short letter that quotes the reason and answers it.</li>
<li>For coverage disputes, the page of the Summary Plan Description (SPD) that supports you. <a href="/guides/not-covered-denial/">How to answer a "not covered" denial</a>.</li>
<li>For medical necessity, your doctor's letter and records.</li>
</ul>
<p>Think the plan isn't following the rules? See <a href="/guides/state-insurance-department-complaint/">how to file a complaint with your state insurance department</a>.</p>
""",
"faq": [
("How long do I have to appeal an employer health plan denial?",
 "At least 180 days from receiving the denial. Check your letter, and use the earlier date if it states a shorter one."),
("What's the difference between fully insured and self-funded?",
 "A fully insured plan is bought from an insurance company and is regulated by your state. A self-funded plan pays claims from the employer's own funds and follows federal rules; its external review is usually done by an independent reviewer the plan hires."),
],
"related": ["external-review", "not-covered-denial", "aca-marketplace-appeal"],
"sources": ["erisa", "hcgov_external", "cms_ext"],
},
# ---------------------------------------------------------------------------
{
"slug": "medicaid-appeal",
"tags": ["plan:medicaid"],
"title": "Medicaid Plan Denial Appeal: 60 Days, Then a Fair Hearing",
"h1": "How to appeal a Medicaid managed care denial",
"desc": "If your Medicaid plan denies or cuts a service, you have 60 days to appeal, then a state fair hearing. Act within 10 days to keep services.",
"minutes": 5,
"short": "<p><strong>Short answer:</strong> Appeal to your Medicaid plan within <strong>60 days</strong> of the date on the notice. If the plan is stopping or reducing a service you already get, appeal <strong>within 10 days</strong> and ask to keep your benefits while you appeal. If the plan says no again, ask for a <strong>state fair hearing</strong>.</p>",
"body": """
<h2>Your deadline: 60 days</h2>
<p>Medicaid managed care plans must give you 60 days from the date on the notice to file an appeal. <a href="/deadline/">Calculate your date</a>.</p>

<h2>Keeping your services during the appeal</h2>
<p>If the plan is ending, cutting, or suspending a service you're already receiving, you can usually keep getting it while you appeal. You need to file the appeal and ask to continue benefits on time, within 10 days of when the notice was sent or by the date the change takes effect, whichever is later. Your notice gives the exact date.</p>
<p>If you lose the appeal, the plan may be allowed to recover the cost of services you received while the appeal was pending. Ask the plan or a legal aid office about this before you decide.</p>

<h2>How fast the plan must decide</h2>
<ul>
<li><strong>Standard appeal:</strong> no more than 30 days (the plan can extend up to 14 days if you ask or it shows the delay is in your interest).</li>
<li><strong>Expedited appeal</strong> (when waiting could seriously harm your health): 72 hours.</li>
</ul>

<h2>Next: the state fair hearing</h2>
<p>If the plan upholds its decision, you can ask your state Medicaid agency for a <strong>state fair hearing</strong>. States set the deadline, between 90 and 120 days from the plan's decision, and your notice will say which. Some states also offer an external medical review.</p>
<p>To keep receiving a service through the fair hearing, you must request the hearing and ask to continue benefits within 10 days of the plan's appeal decision.</p>
<p>What happens at the hearing itself? See <a href="/guides/medicaid-fair-hearing/">Medicaid fair hearings: what to expect and how to prepare</a>.</p>

<h2>Free help</h2>
<p>Your state's Medicaid ombudsman or legal aid office can often help for free. The number is usually on your plan's notice.</p>
<p>Helping a parent, spouse or friend? See <a href="/guides/appeal-for-a-family-member/">appealing for a family member</a>.</p>
""",
"faq": [
("How long do I have to appeal a Medicaid denial?",
 "60 days from the date on the notice for an appeal to your managed care plan. To keep an existing service during the appeal, file much sooner, generally within 10 days."),
("What is a state fair hearing?",
 "A hearing run by your state Medicaid agency, not the plan, where an impartial hearing officer decides. You can request it after the plan upholds its denial."),
],
"related": ["how-to-appeal-a-health-insurance-denial", "how-to-read-a-denial-letter", "not-medically-necessary-denial"],
"sources": ["cfr_438402", "cfr_438408", "cfr_438420"],
},
# ---------------------------------------------------------------------------
{
"slug": "prior-authorization-denial",
"tags": ["reason:prior_auth"],
"title": "Denied for No Prior Authorization (CO-197)? How to Appeal",
"h1": "Denied because prior authorization wasn't obtained",
"desc": "A CO-197 'no prior authorization' denial is often winnable. Emergency care generally needs no prior authorization, and the provider often owns the mistake.",
"minutes": 5,
"short": "<p><strong>Short answer:</strong> If it was an <strong>emergency</strong>, say so. Most plans can't require prior authorization for emergency care. If it was scheduled care, ask the plan to review it for <strong>retroactive authorization</strong> on its medical merits, and get the provider who ordered it involved, since getting approval was usually their job.</p>",
"body": """
<h2>What the codes mean</h2>
<p>These Claim Adjustment Reason Codes usually mean an approval was missing or didn't match:</p>
<ul>
<li><strong>197:</strong> precertification, authorization, or notification absent.</li>
<li><strong>15:</strong> authorization number missing, invalid, or doesn't apply.</li>
<li><strong>198:</strong> precertification or authorization exceeded.</li>
</ul>

<h2>If it was emergency care</h2>
<p>Under federal rules, Marketplace and most job-based plans can't require prior authorization for emergency services, whether or not the hospital is in network. Your appeal should say plainly: this was emergency care, here's what was happening, and emergency services don't require prior authorization. Ask the plan to process it as emergency care. The standard is whether a reasonable person with average health knowledge would have believed it was an emergency, not the final diagnosis.</p>

<h2>If it was scheduled care</h2>
<ul>
<li><strong>Ask for retroactive review.</strong> Ask the plan to review the service on its medical merits as if authorization had been requested.</li>
<li><strong>Point to who was responsible.</strong> Getting approval is usually the ordering provider's job. If the provider is in network, its contract with the plan often bars it from billing you for its own missed authorization. Ask the provider's billing office directly.</li>
<li><strong>If the provider did ask,</strong> get the date of their request. A plan that didn't answer a timely request has a problem of its own.</li>
</ul>

<h2>Medicare Advantage</h2>
<p>In Medicare Advantage, appeals of prior authorization denials succeed often. In 2024, 80.7% of appealed prior authorization denials were fully or partly overturned. <a href="/guides/medicare-advantage-appeal/">How to appeal in Medicare Advantage</a>.</p>
<p>Denied an MRI or CT scan? See <a href="/guides/mri-ct-scan-denial/">how to appeal an imaging denial</a>. Denied a genetic test or fertility treatment? See <a href="/guides/genetic-testing-denied/">genetic testing denied</a> and <a href="/guides/fertility-treatment-denied/">fertility treatment denied</a>.</p>
<p>Want your doctor to talk to the plan's reviewer directly? See <a href="/guides/peer-to-peer-review/">how to request a peer-to-peer review</a>.</p>
""",
"faq": [
("What does denial code CO-197 mean?",
 "CO-197 means precertification, authorization, or notification was absent: the plan says no approval was on file before the service. CO means the provider's contract with the plan governs the adjustment."),
("Can I be billed if my in-network provider didn't get prior authorization?",
 "Often not. Many network contracts bar providers from billing patients when they failed to get a required authorization. Ask the provider's billing office and your plan before paying."),
("Does emergency care need prior authorization?",
 "Generally no. Federal rules bar Marketplace and most job-based plans from requiring prior authorization for emergency services."),
],
"related": ["medicare-advantage-appeal", "out-of-network-denial", "how-to-read-a-denial-letter"],
"sources": ["x12", "cfr_147138", "kff_ma", "erisa"],
},
# ---------------------------------------------------------------------------
{
"slug": "not-medically-necessary-denial",
"tags": ["reason:medical_necessity"],
"title": "Denied as Not Medically Necessary? How to Win the Appeal",
"h1": "Denied as “not medically necessary”",
"desc": "A 'not medically necessary' (CO-50) denial is a judgment call, and those get reversed. The key: a doctor's letter that answers the plan's criteria.",
"minutes": 6,
"short": "<p><strong>Short answer:</strong> Get a <strong>letter of medical necessity</strong> from your doctor that answers the plan's stated reason point by point, attach the records that prove it, and ask for the <strong>clinical criteria</strong> the plan used. Ask for a reviewer in the same specialty, and ask your doctor to request a <strong>peer-to-peer</strong> call with the plan's reviewer.</p>",
"body": """
<h2>What the plan is really saying</h2>
<p>"Not medically necessary" means a reviewer decided your records didn't meet the plan's rules for that service. Often the denial names exactly what was missing, for example "at least six weeks of conservative treatment before advanced imaging." Common codes:</p>
<ul>
<li><strong>50:</strong> not deemed a medical necessity by the payer.</li>
<li><strong>56:</strong> not deemed proven to be effective by the payer.</li>
</ul>

<h2>The four things that win these</h2>
<ol>
<li><strong>A <a href="/guides/letter-of-medical-necessity/">letter of medical necessity</a></strong> from the doctor who ordered the service. It should quote the plan's reason and answer it directly: what you've already tried, for how long, what happened, and why this service is needed now.</li>
<li><strong>The records that prove it:</strong> office notes, test results, and a list of earlier treatments with dates.</li>
<li><strong>The plan's own criteria.</strong> Ask for a free copy of the clinical policy used to deny you, then show how you meet it.</li>
<li><strong>The right reviewer.</strong> Ask that the appeal be decided by a physician in the same or a similar specialty who wasn't part of the first decision, and ask your doctor to request a peer-to-peer review.</li>
</ol>

<h2>Give your doctor's office what it needs</h2>
<p>Doctors' offices handle many of these. Make it easy: give them the denial letter, the exact reason quoted, your deadline, and the date you need their letter by, about two weeks before the deadline.</p>

<h2>If it's urgent</h2>
<p>If waiting could seriously harm your health, ask for an expedited appeal. Plans generally decide those within 72 hours.</p>

<h2>If the plan says no again</h2>
<p>Medical necessity denials are exactly what <a href="/guides/external-review/">independent external review</a> is for. In Medicare Advantage, the plan sends upheld denials of medical services to an independent reviewer automatically.</p>
<p>Denied mental health or substance use treatment? See <a href="/guides/mental-health-parity-denial/">how to use parity rules</a>.</p>
<p>Denied physical therapy or home health care? See <a href="/guides/physical-therapy-denial/">physical therapy denials</a> and <a href="/guides/home-health-care-denial/">home health care denials</a>.</p>
<p>Want to see exactly what the plan relied on? See <a href="/guides/request-claim-file-and-criteria/">how to request your claim file and the criteria</a>.</p>
<p>Want your doctor to talk to the plan's reviewer directly? See <a href="/guides/peer-to-peer-review/">how to request a peer-to-peer review</a>.</p>
""",
"faq": [
("What is a letter of medical necessity?",
 "A letter from your doctor explaining why a service is needed for your condition, ideally answering the plan's specific reason for the denial and pointing to your records."),
("What is a peer-to-peer review?",
 "A phone call between your doctor and the plan's medical reviewer to discuss the case. Many plans offer it, and it can resolve a denial quickly."),
("What does denial code CO-50 mean?",
 "CO-50 means the payer did not deem the service a medical necessity. CO means the provider's contract with the plan governs the adjustment."),
],
"related": ["external-review", "medicare-advantage-appeal", "prior-authorization-denial"],
"sources": ["x12", "erisa", "cms_partc", "hcgov_external"],
},
# ---------------------------------------------------------------------------
{
"slug": "not-covered-denial",
"tags": ["reason:not_covered"],
"title": "Denied as Not Covered (CO-96)? How to Appeal an Exclusion",
"h1": "Denied as “not a covered benefit”",
"desc": "A 'not covered' (CO-96) denial is a fight over the plan's own words. How to use your plan documents, and what to do about 'experimental' denials.",
"minutes": 5,
"short": "<p><strong>Short answer:</strong> Ask the plan which <strong>exact provision</strong> it relied on, then read that section of your plan documents. Appeal by showing the service fits a covered category, or that the exclusion doesn't apply to your situation. For “experimental” denials, your doctor's evidence matters most.</p>",
"body": """
<h2>What the codes mean</h2>
<ul>
<li><strong>96:</strong> non-covered charge.</li>
<li><strong>204:</strong> not covered under the patient's current benefit plan.</li>
<li><strong>119:</strong> benefit maximum for this period has been reached.</li>
<li><strong>55:</strong> procedure deemed experimental or investigational by the payer.</li>
</ul>

<h2>Get the plan's words</h2>
<p>Ask for the specific plan provision the denial relies on. You're entitled to free copies of the documents relevant to your claim. Then read your <strong>Summary of Benefits and Coverage</strong>, and for job-based plans the <strong>Summary Plan Description</strong>, around that section.</p>

<h2>Ways these get overturned</h2>
<ul>
<li><strong>Wrong category.</strong> The service may be covered under a different benefit. For example, a device may be excluded under one heading but covered as part of treatment under another.</li>
<li><strong>Exception language.</strong> Many exclusions carry exceptions, such as "except when medically necessary for…" Quote them.</li>
<li><strong>Limit miscounted.</strong> For "maximum reached," ask for the count of visits or units the plan applied and check it against your records.</li>
<li><strong>"Experimental" that isn't.</strong> If the treatment is FDA-approved for your condition or is standard care under medical guidelines, your doctor's letter should say so and cite the evidence. <a href="/guides/experimental-investigational-denial/">How to appeal an “experimental” denial</a>.</li>
</ul>

<h2>Be realistic</h2>
<p>Some exclusions are clear and hold up, for example a plan that plainly excludes hearing aids for adults. Even then, a short appeal costs little and creates a record. And some states now require certain plans to cover services that the plan document excludes, so check with your state insurance department.</p>

<h2>Next steps</h2>
<p>External review generally covers denials based on medical judgment, including "experimental" denials. Pure contract disputes may be handled differently depending on your state. <a href="/states/">Check your state</a>.</p>
<p>Denied IVF or other fertility care? See <a href="/guides/fertility-treatment-denied/">fertility treatment denied</a>.</p>
<p>Dental or eye care denied by your medical plan or Medicare? See <a href="/guides/dental-vision-denied-medical-plan/">dental or vision care denied</a>.</p>
""",
"faq": [
("What does denial code CO-96 mean?",
 "CO-96 means non-covered charge: the plan says the service isn't a covered benefit. CO means the provider's contract with the plan governs the adjustment."),
("Can I appeal an exclusion in my plan?",
 "Yes. You can argue the service fits a covered category or that the exclusion doesn't apply. Ask the plan for the exact provision it used first."),
],
"related": ["employer-plan-appeal", "external-review", "how-to-read-a-denial-letter"],
"sources": ["x12", "erisa", "hcgov_external"],
},
# ---------------------------------------------------------------------------
{
"slug": "out-of-network-denial",
"tags": ["reason:out_of_network"],
"title": "Out-of-Network Denial or Surprise Bill? Know Your Rights",
"h1": "Denied or billed because a provider was out of network",
"desc": "The No Surprises Act limits surprise out-of-network bills for emergencies, many services at in-network hospitals, and air ambulances. How to use it.",
"minutes": 5,
"short": "<p><strong>Short answer:</strong> For <strong>emergency care</strong>, and for many out-of-network clinicians at an <strong>in-network hospital or facility</strong>, federal law limits you to in-network cost sharing and bars balance billing. Appeal to your plan to reprocess the claim, and contact the No Surprises Help Desk at <strong>1-800-985-3059</strong> if you're billed anyway.</p>",
"body": """
<h2>When you're protected</h2>
<p>Since January 1, 2022, the federal No Surprises Act protects people in most private health plans from surprise bills for:</p>
<ul>
<li><strong>Emergency services,</strong> even at an out-of-network hospital or from out-of-network doctors there.</li>
<li><strong>Non-emergency services from out-of-network providers at an in-network hospital or surgery center,</strong> Some providers can ask you to sign away this protection in advance, but never for emergency medicine, anesthesiology, pathology, radiology, neonatology, assistant surgeons, hospitalists, intensivists, or diagnostic services such as lab work, and never when no in-network provider was available.</li>
<li><strong>Air ambulance</strong> services from out-of-network providers.</li>
</ul>
<p>In these cases you pay no more than your in-network cost sharing, and the provider can't bill you the difference.</p>

<h2>What to do</h2>
<ol>
<li><strong>Appeal to your plan</strong> and ask it to reprocess the claim at in-network cost sharing under the No Surprises Act.</li>
<li><strong>Tell the provider</strong> in writing that the bill is covered by the No Surprises Act, and don't pay the balance-billed amount while it's sorted out.</li>
<li><strong>File a complaint</strong> with the No Surprises Help Desk (1-800-985-3059) if you're balance billed.</li>
<li><strong>If the plan won't fix it,</strong> disputes over whether the plan followed the No Surprises Act can go to <a href="/guides/external-review/">independent external review</a>.</li>
</ol>

<h2>When there was no in-network option</h2>
<p>If you used an out-of-network provider because no in-network provider was reasonably available, ask your plan for a <strong>network adequacy exception</strong>, meaning coverage at in-network rates. Describe how far you'd have had to travel or how long you'd have had to wait.</p>

<h2>Codes you may see</h2>
<ul>
<li><strong>242:</strong> services not provided by network/primary care providers.</li>
<li><strong>243:</strong> services not authorized by network/primary care providers.</li>
</ul>
<p>Got a bill for an ambulance ride? See <a href="/guides/ambulance-claim-denied/">ambulance claim denied</a>.</p>
<p>Had surgery at an in-network hospital? See <a href="/guides/out-of-network-bill-in-network-surgery/">out-of-network bills after in-network surgery</a>.</p>
""",
"faq": [
("Does the No Surprises Act cover ground ambulances?",
 "No. The federal protections cover air ambulances, not ground ambulances, though some states have their own ground ambulance protections."),
("What number do I call about a surprise medical bill?",
 "The federal No Surprises Help Desk: 1-800-985-3059."),
],
"related": ["prior-authorization-denial", "aca-marketplace-appeal", "employer-plan-appeal"],
"sources": ["nsa", "nsa_helpdesk", "x12"],
},
# ---------------------------------------------------------------------------
{
"slug": "external-review",
"tags": ["start"],
"title": "External Review of a Health Insurance Denial: How It Works",
"h1": "How to request an independent external review",
"desc": "After your insurer's final no, an independent reviewer can overturn it, and the insurer must follow the decision. Who qualifies, deadlines, how to file.",
"minutes": 6,
"short": "<p><strong>Short answer:</strong> After your insurer denies your internal appeal, you can ask an <strong>independent reviewer</strong> to decide. You usually have <strong>4 months</strong> from the final denial (longer in some states). If the reviewer sides with you, the insurer must pay or cover the service.</p>",
"body": """
<h2>Who can use it</h2>
<p>External review applies to Marketplace plans and most job-based plans, for denials based on medical judgment (such as medical necessity, appropriateness, level of care, or "experimental" treatment) for rescissions of coverage, and for disputes about whether the plan followed the No Surprises Act. Some older "grandfathered" plans are exempt.</p>
<p>It doesn't apply to Medicare or Medicaid, which have their own processes. In Medicare Advantage, upheld denials of medical services go to an independent reviewer automatically; for prescription drugs you request it yourself. <a href="/guides/medicare-advantage-appeal/">See how</a>.</p>

<h2>State program or federal process</h2>
<p>Most states run their own external review program for plans they regulate. Five states, Alabama, Florida, Georgia, Texas and Wisconsin, use the federal process for many plans, and self-funded employer plans in every state generally use an accredited independent reviewer the plan hires under federal rules. Your final denial letter should tell you which applies. <a href="/states/">Find your state's program</a>.</p>
<p>Not sure how your job-based plan is funded? See <a href="/guides/self-funded-employer-plans/">self-funded employer plans</a>.</p>

<h2>Deadlines and timing</h2>
<ul>
<li><strong>To file:</strong> generally 4 months from the final internal denial. Some states allow more, such as 6 months or 12 months, and a few allow less. Check your state's page.</li>
<li><strong>Standard decision:</strong> usually within 45 days.</li>
<li><strong>Expedited decision:</strong> within 72 hours when waiting could seriously jeopardize your health. You can request it at the same time as an <a href="/guides/urgent-expedited-appeal/">urgent internal appeal</a>.</li>
</ul>

<h2>The federal process</h2>
<p>The HHS-administered federal process is run by MAXIMUS Federal Services. You can file online through the federal external review portal, or call 1-888-866-6205. There's no fee.</p>

<h2>What to send</h2>
<ul>
<li>The final denial letter.</li>
<li>Your internal appeal and everything you sent with it.</li>
<li>Your doctor's letter of medical necessity, if you have one. New evidence can help.</li>
</ul>
<p>Think the plan isn't following the rules? See <a href="/guides/state-insurance-department-complaint/">how to file a complaint with your state insurance department</a>.</p>
""",
"faq": [
("Is external review free?",
 "In most states, and in the federal process, yes. A few states charge a small fee, generally $25 or less, that may be waived or refunded."),
("Does the insurer have to follow the external review decision?",
 "Yes. If the independent reviewer overturns the denial, the insurer must provide coverage or payment."),
("How long do I have to request external review?",
 "Generally 4 months after your insurer's final internal denial. Some states allow longer; check your state's page."),
],
"related": ["aca-marketplace-appeal", "employer-plan-appeal", "not-medically-necessary-denial"],
"sources": ["hcgov_external", "cms_ext", "erisa"],
},
# ---------------------------------------------------------------------------
{
"slug": 'urgent-expedited-appeal',
"tags": ['start'],
"reviewed": ('2026-10-19', 'October 19, 2026'),
"title": 'Urgent Insurance Appeal: How to Get a Decision in 72 Hours',
"h1": 'How to get an urgent (expedited) appeal',
"desc": "If waiting for a normal appeal could harm your health, you can ask for an expedited appeal. Most plans must decide within 72 hours. Here's how to ask.",
"minutes": 6,
"short": "<p><strong>Short answer:</strong> If waiting weeks for a decision could seriously harm your life, health, or recovery, call your plan and say: <strong>“I'm requesting an expedited appeal.”</strong> Job-based, Marketplace, Medicare Advantage, Medicare drug and Medicaid managed care plans generally have to decide urgent appeals within <strong>72 hours</strong>. Ask your doctor to back the request. In job-based and Marketplace plans, if a doctor who knows your condition says it's urgent, the plan must treat it as urgent.</p>",
"body": """
<p class="answer"><strong>Is your health in danger right now?</strong> An appeal is not emergency care. Call 911 or go to the nearest emergency room. Sort out the insurance afterward.</p>

<h2>What counts as urgent</h2>
<p>A standard appeal can take weeks: often up to 30 days, or up to 60 for a bill you already received. You can ask for a fast one when the normal timeline could seriously jeopardize your life, your health, or your ability to regain maximum function. In job-based and Marketplace plans, a request also counts as urgent when a doctor who knows your condition says waiting would leave you in severe pain that can't be managed without the care.</p>
<p>Common examples are a cancer treatment or surgery that can't wait, a medication you'd otherwise have to stop, or care that's being cut off partway through.</p>
<p>You don't have to prove it alone. The rules give your doctor's opinion real weight:</p>
<ul>
<li><strong>Job-based and Marketplace plans:</strong> if a physician with knowledge of your medical condition says your claim involves urgent care, the plan must treat it as urgent.</li>
<li><strong>Medicare Advantage:</strong> if a physician requests the expedited appeal, the plan is required to expedite it.</li>
</ul>

<h2>How fast your plan has to decide</h2>
<ul>
<li><strong>Job-based and Marketplace plans:</strong> urgent appeals are decided within 72 hours. If you go on to an independent external review, an expedited external review is also decided within 72 hours.</li>
<li><strong>Medicare Advantage (medical services and Part B drugs):</strong> expedited appeals are decided within 72 hours. If the plan says no, it must send your case to an independent reviewer automatically.</li>
<li><strong>Medicare prescription drug (Part D) plans:</strong> an urgent request for a drug is decided within 24 hours, and an expedited appeal of a denial is decided within 72 hours.</li>
<li><strong>Medicaid managed care:</strong> expedited appeals are decided within 72 hours. The plan can extend that by up to 14 days if you ask, or if it shows the state that it needs more information and that the delay is in your interest.</li>
<li><strong>Original Medicare:</strong> the main fast-appeal process is for when covered care is ending. See the next section.</li>
</ul>

<h2>Medicare: care ending too soon</h2>
<p>If you have Original Medicare and you're being discharged from the hospital, or your skilled nursing, home health, comprehensive outpatient rehabilitation facility (CORF) or hospice care is ending, use the <strong>fast appeal</strong> to the Beneficiary and Family Centered Care Quality Improvement Organization (BFCC-QIO), not a regular appeal. Follow the instructions on the notice you were given.</p>
<ul>
<li><strong>Hospital:</strong> ask no later than the day you're scheduled to be discharged. If you ask on time, you can stay in the hospital while the QIO reviews it, and you won't pay for that time except your usual coinsurance or deductibles.</li>
<li><strong>Other care:</strong> ask no later than noon the day before the end date on your notice.</li>
</ul>
<p>If you're in a Medicare Advantage plan, different rules apply. Ask your plan for an appeal, and follow the instructions on any notice it gives you.</p>
<p>Home health care ending or denied? See <a href="/guides/home-health-care-denial/">home health care denied</a>. Being discharged from the hospital or a nursing facility? See <a href="/guides/hospital-discharge-appeal/">hospital discharge appeals</a> and <a href="/guides/skilled-nursing-facility-denial/">skilled nursing facility stays cut short</a>.</p>

<h2>How to ask, step by step</h2>
<ol>
<li><strong>Call the plan.</strong> Use the appeals or member services number on your denial letter or ID card. Say the words “expedited appeal” or “urgent appeal.” In job-based, Marketplace and Medicare Advantage plans, you can make an expedited request by phone instead of in writing.</li>
<li><strong>Get your doctor involved the same day.</strong> Ask the office to call or fax the plan saying that waiting could seriously jeopardize your health, and why. In job-based and Marketplace plans, a health care professional who knows your condition can act for you on an urgent claim.</li>
<li><strong>Write down everything.</strong> Get the date and time, the name of the person you spoke to, and a reference number. Note when the 72 hours run out.</li>
<li><strong>Send the papers fast.</strong> Fax or upload the denial letter and your doctor's statement, and keep proof of when you sent them. In job-based and Marketplace plans, if the plan needs more information on an urgent request, it has to tell you within 24 hours and give you at least 48 hours to provide it.</li>
<li><strong>If the plan says no, go to the next level right away.</strong> For most job-based and Marketplace plans and most medical-necessity denials, you can ask for an <a href="/guides/external-review/">expedited external review</a> as soon as you've filed an expedited internal appeal; you don't have to wait for the plan's answer. <a href="/states/">Find your state's program</a>.</li>
</ol>

<h2>If treatment you're already getting is being cut off</h2>
<p>In job-based and Marketplace plans, benefits for an ongoing course of treatment can't be reduced or ended without advance notice and a chance to appeal first. If you get notice that ongoing treatment will stop, appeal right away and ask for it to continue while the appeal is decided.</p>

<h2>If it isn't urgent</h2>
<p>If the plan decides your request doesn't qualify, it's handled as a standard appeal. Your appeal deadline still applies, so <a href="/deadline/">check your deadline</a> and keep going.</p>
""",
"faq": [('How long does an expedited insurance appeal take?', 'Generally no more than 72 hours for job-based, Marketplace, Medicare Advantage, Medicare Part D and Medicaid managed care plans. Some plans can extend that in limited cases.'), ('Can I ask for an urgent appeal by phone?', 'Yes for job-based, Marketplace and Medicare Advantage plans: expedited requests can be made by phone or in writing. Write down the date, the person you spoke to, and a reference number.'), ('Who decides whether my appeal is urgent?', "Your doctor's opinion carries a lot of weight. In job-based and Marketplace plans, if a physician who knows your condition says the claim is urgent, the plan must treat it that way. In Medicare Advantage, if a physician asks for the expedited appeal, the plan must expedite it.")],
"related": ['how-to-appeal-a-health-insurance-denial', 'external-review', 'medicare-advantage-appeal'],
"sources": ['erisa_lii', 'cfr_147136', 'cms_partc', 'cms_partd_flow', 'cfr_438408_lii', 'medicare_fast'],
},
# ---------------------------------------------------------------------------
{
"slug": 'prescription-drug-denial',
"tags": ['reason:drug'],
"reviewed": ('2026-10-19', 'October 19, 2026'),
"title": 'Prescription Drug Denied? How to Get a Formulary Exception',
"h1": 'Prescription drug denied: how to ask for an exception',
"desc": "Your plan won't cover a drug, or wants you to try a cheaper one first? Ask for an exception. Many plans must decide within 72 hours, or 24 if it's urgent.",
"minutes": 6,
"short": "<p><strong>Short answer:</strong> Ask your plan for an <strong>exception</strong>, and have your prescriber send a statement saying why you need this drug. Marketplace plans must decide within <strong>72 hours</strong>, or <strong>24 hours</strong> when your health is at serious risk, and if they say no you can ask for an independent review on the same timeline. Medicare drug plans decide exception requests within 72 hours, or 24 hours when expedited, counted from when they get your prescriber's statement.</p>",
"body": """
<h2>Why drug claims get denied</h2>
<p>Most drug denials aren't a final “no.” They usually mean one of these:</p>
<ul>
<li><strong>Not on the formulary:</strong> the drug isn't on the plan's list of covered drugs.</li>
<li><strong>Prior authorization:</strong> the plan wants approval before it pays.</li>
<li><strong>Step therapy:</strong> the plan wants you to try a different drug first.</li>
<li><strong>Quantity limit:</strong> the plan covers less than your prescription calls for.</li>
<li><strong>Higher cost tier:</strong> the drug is covered, but at a cost you can't afford.</li>
</ul>
<p>In Medicare drug plans, every one of these can be challenged with an exception request backed by your prescriber. In Marketplace plans, the exception process covers drugs that aren't on the list; for the others, file a regular appeal. Denied a GLP-1 such as Ozempic, Wegovy, Mounjaro or Zepbound? See <a href="/guides/glp1-drug-denial/">GLP-1 drug denials</a>.</p>

<h2>Marketplace plans and other plans that cover essential health benefits</h2>
<p>Plans that must cover essential health benefits (most individual and small-group plans, including Marketplace plans) have to offer an exceptions process for drugs they don't otherwise cover. You, someone acting for you, or your prescriber can make the request.</p>
<ul>
<li><strong>Standard request:</strong> the plan must decide and tell you within 72 hours. If it approves, it must cover the drug for the length of the prescription, including refills.</li>
<li><strong>Urgent request:</strong> say it's urgent when you ask. When your health condition may seriously jeopardize your life, health, or ability to regain maximum function, or you're in the middle of a course of treatment with the drug, the plan must decide within 24 hours. An approval lasts as long as the urgent situation does.</li>
<li><strong>If the plan says no:</strong> you can have the denial reviewed by an independent review organization, which must decide within 72 hours, or 24 hours for an urgent request.</li>
<li><strong>Your costs count:</strong> if an exception is granted, what you pay for the drug counts toward the plan's annual out-of-pocket maximum.</li>
</ul>
<p>Small-employer plans generally follow the same rules. Large or self-funded employer plans may not, so ask the plan what exception process it uses. You can always file a regular appeal. You generally have at least 180 days to appeal, and urgent appeals are decided within 72 hours. <a href="/guides/employer-plan-appeal/">How to appeal a job-based plan</a>.</p>

<h2>Medicare drug plans (Part D)</h2>
<p>In Medicare, you ask the plan for a <strong>coverage determination</strong>. That includes two kinds of exceptions:</p>
<ul>
<li><strong>Formulary exception:</strong> to get a drug that isn't on the plan's list, or to waive a rule on a covered drug, such as step therapy, prior authorization, or a quantity limit.</li>
<li><strong>Tiering exception:</strong> to get a non-preferred drug at the lower cost of a preferred tier.</li>
</ul>
<p>Your prescriber has to send the plan a supporting statement, either by phone or in writing. The plan's clock starts when it receives that statement, so ask the office to send it the same day you make the request.</p>
<ul>
<li><strong>Decision:</strong> within 72 hours for a standard request, or 24 hours for an expedited one. Requests to be paid back for a drug you already bought are decided within 14 days.</li>
<li><strong>If the plan says no:</strong> ask the plan for a <strong>redetermination</strong> within 65 days of the notice. It's decided within 7 days (14 days if you already paid), or 72 hours if expedited.</li>
<li><strong>Next level:</strong> if the plan still says no, you can ask for review by an independent review entity, which decides within 7 days, or 72 hours if expedited. Unlike medical services in Medicare Advantage, drug denials generally are not sent there automatically; you usually have to ask.</li>
</ul>

<h2>What your prescriber's statement should say</h2>
<p>A strong statement answers the plan's reason directly. Ask your doctor to cover whichever of these apply:</p>
<ul>
<li>The covered or preferred drugs would not be as effective for you, would cause side effects, or both.</li>
<li>Which drugs you've already tried, the dates, and what happened.</li>
<li>Why the dose or quantity prescribed is medically necessary.</li>
<li>Whether waiting could seriously harm your health. If so, ask for an expedited decision.</li>
</ul>

<h2>Step by step</h2>
<ol>
<li>Find the exact reason on the denial or pharmacy notice: not covered, prior authorization, step therapy, quantity, or tier.</li>
<li>Call the plan, or use its online form, and ask for an exception. Say “expedited” if waiting could hurt you. If it's truly urgent, read <a href="/guides/urgent-expedited-appeal/">how to get an urgent appeal</a>.</li>
<li>Ask your prescriber to send the supporting statement the same day.</li>
<li>Write down the date, the person you spoke to, and a reference number, and note when the decision is due.</li>
<li>If the answer is no, appeal right away, and <a href="/deadline/">check your deadline</a>.</li>
</ol>
""",
"faq": [('How long does a formulary exception take?', "Marketplace plans must decide within 72 hours, or 24 hours for urgent requests. Medicare drug plans decide within 72 hours, or 24 hours if expedited, counted from when they receive your prescriber's supporting statement."), ('Can I get an exception to step therapy?', "Yes. In Medicare drug plans, a formulary exception can waive step therapy, prior authorization or a quantity limit. Your prescriber's statement should explain why the drugs you're asked to try first wouldn't work as well for you or would cause side effects."), ('What if my exception request is denied?', 'Appeal. In Marketplace plans you can ask for an independent review, decided within 72 hours, or 24 for urgent requests. In Medicare drug plans, ask for a redetermination within 65 days of the notice.')],
"related": ['prior-authorization-denial', 'urgent-expedited-appeal', 'medicare-advantage-appeal'],
"sources": ['cfr_156122', 'cms_partd_exceptions', 'cms_partd_flow', 'erisa_lii'],
},
# ---------------------------------------------------------------------------
{
"slug": 'mental-health-parity-denial',
"tags": ['reason:mental_health'],
"reviewed": ('2026-10-26', 'October 26, 2026'),
"title": 'Mental Health or Addiction Treatment Denied? Using Parity Rules',
"h1": 'Mental health or substance use treatment denied: how to use parity rules',
"desc": "Federal parity law says most plans can't limit mental health and addiction care more strictly than medical care. How to spot a parity problem and appeal.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> Most job-based and individual health plans that cover mental health or substance use care can't make that care <strong>harder to get</strong> than comparable medical and surgical care. That covers copays and deductibles, visit and day limits, and rules like prior authorization and medical necessity criteria. Appeal the denial, and ask the plan in writing for the <strong>medical necessity criteria</strong> it used and its <strong>comparison</strong> of how those rules apply to medical care. Denials based on medical judgment can go to an independent external review.</p>",
"body": """
<p class="answer"><strong>In crisis right now?</strong> Call or text 988, the Suicide &amp; Crisis Lifeline, or call 911. Sort out the insurance afterward.</p>

<h2>What “parity” means</h2>
<p>The federal Mental Health Parity and Addiction Equity Act (MHPAEA) doesn't require a plan to cover mental health or substance use disorder care. But if a plan does cover it, the limits it puts on that care can't be more restrictive than the predominant limits it puts on medical and surgical care in the same category, such as inpatient, outpatient, emergency care or prescription drugs. Marketplace plans have to cover mental health and substance use services as essential health benefits.</p>
<p>Parity applies to three kinds of limits:</p>
<ul>
<li><strong>Money limits (financial requirements):</strong> deductibles, copayments, coinsurance and out-of-pocket maximums.</li>
<li><strong>Number limits (quantitative treatment limitations):</strong> caps on the number of visits or days covered.</li>
<li><strong>Rule-based limits (nonquantitative treatment limitations):</strong> things like prior authorization, medical necessity criteria, “fail first” rules and network standards. The plan's processes, evidence and standards for these have to be comparable to, and applied no more strictly than, those it uses for medical and surgical care.</li>
</ul>
<p>That third group is where most real-world disputes happen. A plan can require prior authorization for therapy. What it can't do is use a stricter process for mental health care than it uses for comparable medical care.</p>

<h2>Which plans have to follow parity</h2>
<ul>
<li><strong>Most job-based plans,</strong> including self-funded plans of larger employers. Self-insured employer plans covering 50 or fewer employees are exempt.</li>
<li><strong>Individual and small-group insurance,</strong> including Marketplace plans.</li>
<li><strong>Medicaid managed care, CHIP, and Medicaid Alternative Benefit Plans.</strong> If you have Medicaid, use your state's process: <a href="/guides/medicaid-appeal/">how to appeal a Medicaid denial</a>. These parity rules generally don't reach other Medicaid behavioral health services paid fee-for-service.</li>
<li><strong>State and local government employer plans.</strong> Self-funded plans used to be able to opt out of parity, but new opt-outs ended in December 2022 and existing ones could not be renewed after June 2023 (some plans under union contracts can keep one until the last contract ends). CMS, not the Department of Labor, handles parity for these plans.</li>
</ul>
<p>Other exceptions include retiree-only plans. <strong>Medicare is not covered by the parity law</strong>, either Original Medicare or Medicare Advantage. Medicare denials still have their own appeal rights: <a href="/guides/medicare-advantage-appeal/">Medicare Advantage</a> or <a href="/guides/original-medicare-appeal/">Original Medicare</a>.</p>

<h2>Signs a denial might be a parity problem</h2>
<p>Federal regulators publish a list of “warning signs”: plan rules that call for a closer look to see whether they meet parity. These are not automatic violations. They are signals that the plan should be able to show it treats medical care the same way. Examples from that list:</p>
<ul>
<li>Requiring preauthorization for <strong>all</strong> mental health or substance use care.</li>
<li>Requiring that you first fail to make progress in less-intensive outpatient care before intensive outpatient treatment is covered.</li>
<li>Requiring a likelihood of improvement before covering residential treatment.</li>
<li>Requiring individual treatment plans to be submitted on a regular basis.</li>
<li>Excluding residential treatment for substance use disorders.</li>
<li>Geographic limits on mental health or substance use treatment that don't apply to medical care.</li>
<li>Requiring mental health or substance use facilities to be state-licensed when the plan doesn't require the same of medical facilities.</li>
</ul>
<p>Ask yourself: would the plan apply the same rule to a comparable medical service, like a stay in a skilled nursing or rehab facility after surgery? If you can't tell, that's exactly what to ask the plan.</p>

<h2>Your right to see the plan's rules</h2>
<p>You don't have to guess. You have the right to ask for:</p>
<ul>
<li><strong>The medical necessity criteria</strong> for mental health and substance use benefits. The plan has to make them available on request to current or potential members and to contracting providers.</li>
<li><strong>The reason for the denial</strong>, in writing.</li>
<li><strong>Your claim documents</strong>, free of charge: all documents, records and other information relevant to your claim.</li>
<li><strong>The plan's comparative analysis</strong> for job-based plans covered by ERISA: the plan's written comparison of how it designs and applies a rule like prior authorization to mental health care versus medical care. Members, and their authorized representatives, are entitled to it on request.</li>
</ul>
<p>Put the request in writing, keep a copy, and note the date you sent it. You can use plain wording like this:</p>
<p class="answer">“I am requesting, free of charge: (1) the medical necessity criteria used to deny my claim for [service] on [date]; (2) all documents, records and other information relevant to this claim; and (3) the comparative analysis of the nonquantitative treatment limitations applied to this benefit, including how the plan applies the same type of limit to comparable medical/surgical benefits.”</p>

<h2>How to appeal, step by step</h2>
<ol>
<li><strong>Find your deadline.</strong> For job-based and Marketplace plans you generally have at least 180 days from receiving the denial to file an internal appeal. Don't wait for the documents you requested to arrive before filing. <a href="/deadline/">Check your deadline</a>.</li>
<li><strong>Decide if it's urgent.</strong> If you're in residential or inpatient treatment, or waiting could seriously harm your health, ask for an <a href="/guides/urgent-expedited-appeal/">expedited appeal</a>. Urgent appeals are generally decided within 72 hours.</li>
<li><strong>Answer the stated reason.</strong> Most mental health denials say the care is “not medically necessary” or isn't the right level of care. Ask your clinician for a letter that answers the plan's criteria point by point. <a href="/guides/not-medically-necessary-denial/">What a strong medical necessity appeal includes</a>.</li>
<li><strong>Raise parity in plain words.</strong> In your appeal letter, say you believe the denial may violate the Mental Health Parity and Addiction Equity Act, name the rule you're challenging (for example, a progress requirement for intensive outpatient care), and ask the plan to show that it applies the same rule to comparable medical care.</li>
<li><strong>Keep records.</strong> Write down every call: date, name, and reference number.</li>
<li><strong>If the plan says no again, ask for external review.</strong> Denials that involve medical judgment, including medical necessity and level of care, can go to an <a href="/guides/external-review/">independent external reviewer</a>. You generally have 4 months after the final internal denial. <a href="/states/">Find your state's program</a>.</li>
</ol>

<h2>Where to get help or complain</h2>
<ul>
<li><strong>Job-based plans:</strong> the Department of Labor's Employee Benefits Security Administration (EBSA) has benefits advisors at 1-866-444-3272 or askebsa.dol.gov.</li>
<li><strong>Insurance bought on your own, or a fully insured employer plan:</strong> your state insurance department generally has authority over the insurer. <a href="/states/">Find your state</a>.</li>
<li><strong>State and local government employer plans:</strong> CMS handles parity questions and complaints.</li>
</ul>

<h2>A note on the federal rules in 2026</h2>
<p>New federal parity rules were issued in September 2024. On May 15, 2025, the Departments of Labor, Health and Human Services, and the Treasury said they would not enforce the parts of that rule that were new while a lawsuit over it is pending, plus 18 months. The Departments have also said they are reconsidering the 2024 rule, so its future is uncertain. The parity law itself, including the 2021 requirement that plans do comparative analyses, and the earlier 2013 rules are still in effect. Your rights described above come from the law and those earlier rules.</p>
<p>Autism treatment or ABA therapy denied? See <a href="/guides/autism-aba-therapy-denied/">autism or ABA therapy denied</a>.</p>
""",
"faq": [
("Does parity mean my plan has to cover mental health care?",
 "The federal parity law itself doesn't require a plan to cover mental health or substance use care. But if it does, the limits can't be stricter than those on comparable medical care. Marketplace plans must cover mental health and substance use services as essential health benefits."),
("Does the parity law apply to Medicare?",
 "No. The federal parity law doesn't apply to Original Medicare or Medicare Advantage. You can still appeal a Medicare denial through Medicare's own appeal process."),
("How do I get the criteria my plan used to deny mental health treatment?",
 "Ask in writing. Plans must make their medical necessity criteria for mental health and substance use benefits available on request, and must give you free copies of the documents relevant to your claim."),
],
"related": ['not-medically-necessary-denial', 'employer-plan-appeal', 'external-review'],
"sources": ['dol_mh', 'cfr_2590712', 'usc_1185a', 'hcgov_mh', 'kff_parity', 'medicaid_parity', 'cms_nonfed', 'dol_warning', 'dol_parity_kyr', 'dol_faq45', 'erisa_ecfr', 'ebsa_filing', 'hcgov_internal', 'cfr_147136', 'hcgov_external', 'ebsa_pao', 'cms_optout', 'dol_parity_2024', 'dol_parity_enf', 'samhsa_988'],
},
# ---------------------------------------------------------------------------
{
"slug": 'glp1-drug-denial',
"tags": ['reason:drug'],
"reviewed": ('2026-10-26', 'October 26, 2026'),
"title": 'GLP-1 Denied (Ozempic, Wegovy, Mounjaro, Zepbound)? How to Appeal',
"h1": 'GLP-1 drug denied: Ozempic, Wegovy, Mounjaro or Zepbound',
"desc": "Why plans deny GLP-1 drugs, what each one is FDA-approved for, how Medicare's 2026 GLP-1 Bridge works, and how to appeal or ask for an exception.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> First find out <strong>which kind of no</strong> you got. If your plan covers the drug but says you didn't meet its criteria (prior authorization, step therapy, BMI or diagnosis), ask for the written criteria and have your prescriber send the records that meet them. If your plan <strong>excludes</strong> weight-loss drugs, an appeal usually has to show a different covered use, such as diabetes, heart disease risk or sleep apnea. On Medicare, Part D can't cover drugs used for weight loss, but a CMS program called the <strong>Medicare GLP-1 Bridge</strong> covers some of them for $50 a month from July 1, 2026 through December 31, 2027.</p>",
"body": """
<h2>Step 1: Find out which kind of “no” it is</h2>
<p>GLP-1 denials fall into three groups, and each needs a different response:</p>
<ul>
<li><strong>Criteria not met.</strong> The plan covers the drug but wants proof first: prior authorization, trying another drug first (step therapy), a certain diagnosis, or weight and BMI records. This is usually fixable with documentation.</li>
<li><strong>Not on the formulary.</strong> The drug isn't on the plan's list. You can ask for an exception. <a href="/guides/prescription-drug-denial/">How drug exceptions work</a>.</li>
<li><strong>Excluded benefit.</strong> The plan doesn't cover drugs for weight loss at all. An appeal arguing you need to lose weight usually won't change that. What can work is showing the drug is prescribed for a different, covered condition.</li>
</ul>
<p>Read the denial for the exact wording, or call and ask: “Is this drug excluded, or did I not meet the criteria? Please send me the criteria you used.” Job-based plans have to tell you the specific reason, the plan provision they relied on, and what information would complete the claim. They also have to give you, free on request, any internal rule or guideline they used and the documents relevant to your claim.</p>

<h2>Step 2: Match the drug to its FDA-approved use</h2>
<p>Plans often cover these drugs for some uses and not others, so the diagnosis on the prescription matters. Here's what the FDA has approved each one for:</p>
<ul>
<li><strong>Ozempic (semaglutide):</strong> blood sugar control in adults with type 2 diabetes; lowering the risk of major heart events in adults with type 2 diabetes and heart disease; and lowering the risk of kidney decline, kidney failure and cardiovascular death in adults with type 2 diabetes and chronic kidney disease. It is not approved for weight loss.</li>
<li><strong>Wegovy (semaglutide):</strong> long-term weight management in adults and children 12 and older with obesity, and adults with overweight plus at least one weight-related condition; lowering the risk of heart attack, stroke and cardiovascular death in adults with heart disease and obesity or overweight; and, in adults, a serious liver disease called MASH (without cirrhosis) with moderate to advanced scarring.</li>
<li><strong>Mounjaro (tirzepatide):</strong> blood sugar control in adults and children 10 and older with type 2 diabetes.</li>
<li><strong>Zepbound (tirzepatide):</strong> long-term weight management in adults with obesity, or overweight plus at least one weight-related condition; and moderate to severe obstructive sleep apnea in adults with obesity.</li>
</ul>
<p>If you have one of these other conditions, make sure your prescriber's request and records say so. A request for Zepbound for sleep apnea, or Wegovy for heart disease risk, can be treated differently from a request for weight loss.</p>

<h2>Job-based and Marketplace plans</h2>
<p>Coverage for weight loss is far from universal. In KFF's 2026 survey of employers, 18% of firms with 200 or more workers that offer health benefits covered GLP-1s for weight loss. Among those that did, 40% required people to meet with a dietitian, case manager or therapist, or join a lifestyle program. In KFF's look at 2024 HealthCare.gov plans, Wegovy was covered by just 1% of plans' drug lists, and all of the plans that covered GLP-1s approved for obesity required prior authorization.</p>
<p>What to do:</p>
<ol>
<li><strong>Get the criteria.</strong> Ask for the written prior authorization or coverage policy for the drug, then go through it line by line with your prescriber.</li>
<li><strong>Send the missing pieces.</strong> Common ones: your diagnosis, height, weight and BMI history, related conditions, other drugs you've tried and what happened, and proof of any required lifestyle program.</li>
<li><strong>If the drug isn't on the list,</strong> plans that must cover essential health benefits (most individual and small-group plans, including Marketplace plans) have to offer an exception process. A standard request is decided within 72 hours, or 24 hours when your health is seriously at risk, and if it's denied you can ask for an independent review.</li>
<li><strong>Appeal in writing</strong> if the answer is still no. For job-based and Marketplace plans you generally have at least 180 days. <a href="/deadline/">Check your deadline</a>. Denials based on medical judgment can then go to <a href="/guides/external-review/">external review</a>.</li>
</ol>

<h2>Medicare: what Part D can and can't cover</h2>
<p>By law, Medicare drug plans (Part D) can't cover drugs when they're used for weight loss, even for obesity. That rule is about the <strong>use</strong>, not the drug. Part D plans must keep covering GLP-1 drugs for uses Medicare can cover, such as type 2 diabetes, Zepbound for moderate to severe sleep apnea in adults with obesity, and Wegovy to lower heart attack and stroke risk in adults with heart disease and obesity or overweight. For those uses, plans follow their normal rules, including prior authorization, and their normal formulary exception process. If your plan denies one of these, ask for a coverage determination and appeal: <a href="/guides/prescription-drug-denial/">how Medicare drug exceptions and appeals work</a>.</p>

<h2>The Medicare GLP-1 Bridge (July 2026 to December 2027)</h2>
<p>The Medicare GLP-1 Bridge is a short-term CMS program that runs from July 1, 2026 through December 31, 2027. It runs outside the regular Part D benefit. According to Medicare.gov:</p>
<ul>
<li><strong>Drugs:</strong> Foundayo tablets, Wegovy injections or tablets, and Zepbound KwikPen. Single-dose Zepbound vials or pens aren't covered.</li>
<li><strong>Cost:</strong> a $50 copayment for a one-month supply. It doesn't count toward your Part D deductible or out-of-pocket limit.</li>
<li><strong>Who qualifies:</strong> adults 18 and older with a BMI of 35 or higher; or a BMI of 30 or higher with diastolic heart failure, uncontrolled high blood pressure, or chronic kidney disease stage 3a or higher; or a BMI of 27 or higher with prediabetes, a prior heart attack or stroke, or symptomatic peripheral artery disease.</li>
<li><strong>Who doesn't:</strong> people already getting a GLP-1 through Part D, and people with type 2 diabetes, moderate to severe sleep apnea, or fatty liver disease. For those conditions, Medicare says your Part D plan might cover your GLP-1.</li>
<li><strong>Paperwork:</strong> your provider must certify that you're using the drug as part of a lifestyle program. An approval lasts through December 31, 2027, including refills and dose changes, unless you switch to a different GLP-1 drug.</li>
</ul>
<p>CMS says the Bridge doesn't change your Part D appeal rights. Medicare.gov doesn't describe a separate appeal process for the Bridge, so if a Bridge request is turned down, call 1-800-MEDICARE and ask what to do next. What happens after 2027 hasn't been announced; CMS has delayed a planned longer-term program called BALANCE, which had been set to start in Part D in January 2027. Free one-on-one help is available from your <a href="https://www.shiphelp.org/" rel="noopener">State Health Insurance Assistance Program (SHIP)</a>.</p>

<h2>Medicaid</h2>
<p>State Medicaid programs choose whether to cover drugs for weight loss, but they must cover drugs approved for diabetes. KFF counted 13 state Medicaid programs covering GLP-1s for obesity under fee-for-service as of January 2026, and coverage usually comes with prior authorization. Check your state's preferred drug list, and if you're denied, <a href="/guides/medicaid-appeal/">appeal through Medicaid</a>.</p>

<h2>What your prescriber's request should include</h2>
<ul>
<li>The diagnosis the drug is being prescribed for, matching an FDA-approved use.</li>
<li>Your weight, height and BMI history, with dates.</li>
<li>Related conditions, such as heart disease, sleep apnea, prediabetes or kidney disease, with the records that show them.</li>
<li>Drugs you've already tried, the dates, and why they didn't work or weren't safe for you.</li>
<li>Any lifestyle, nutrition or exercise program you're part of.</li>
<li>Whether stopping or delaying the drug could seriously harm your health. If so, ask for an <a href="/guides/urgent-expedited-appeal/">expedited decision</a>.</li>
</ul>

<h2>Compounded and cash-price options</h2>
<p>The FDA declared the shortages of tirzepatide injection (first on October 2, 2024, confirmed December 19, 2024) and semaglutide injection (February 21, 2025) resolved. The FDA notes that compounded drugs are not FDA-approved. If you pay cash through a discount program such as TrumpRx, KFF notes those payments don't count toward your insurance deductible or out-of-pocket maximum.</p>
<p>Weight-loss surgery denied? See <a href="/guides/bariatric-surgery-denied/">bariatric surgery denied</a>.</p>
""",
"faq": [
("Why was Ozempic approved for my friend but denied for me?",
 "Ozempic is FDA-approved for type 2 diabetes and related heart and kidney risk, not for weight loss. Plans often cover it only with a type 2 diabetes diagnosis. Wegovy and Zepbound are the versions approved for weight management, and many plans exclude or restrict them."),
("Does Medicare cover Wegovy or Zepbound?",
 "Part D can't cover drugs used for weight loss, but it can cover Wegovy to lower heart attack and stroke risk in adults with heart disease and obesity or overweight, and Zepbound for moderate to severe sleep apnea. From July 1, 2026 through December 31, 2027, the Medicare GLP-1 Bridge covers Wegovy, Zepbound KwikPen and Foundayo for eligible people for a $50 monthly copay."),
("Can I appeal if my plan excludes weight-loss drugs?",
 "You can always appeal, but an exclusion is hard to overturn by arguing you need to lose weight. Ask whether the drug could be covered for another FDA-approved use you have, such as diabetes, heart disease risk or sleep apnea, and have your prescriber document it."),
],
"related": ['prescription-drug-denial', 'prior-authorization-denial', 'medicare-advantage-appeal'],
"sources": ['fda_ozempic', 'fda_wegovy', 'fda_mounjaro', 'fda_zepbound', 'erisa_ecfr', 'cfr_156122', 'hcgov_internal', 'kff_ehbs2026', 'kff_mkt_glp1', 'cms_partd_ch6', 'cms_bridge_faq', 'cms_bridge', 'medicare_wl', 'kff_bridge', 'kff_medicaid_glp1', 'fda_glp1_compound', 'kff_trumprx', 'ship'],
},
# ---------------------------------------------------------------------------
{
"slug": 'experimental-investigational-denial',
"tags": ['reason:experimental'],
"reviewed": ('2026-10-26', 'October 26, 2026'),
"title": 'Denied as Experimental or Investigational? How to Appeal',
"h1": 'Denied as “experimental” or “investigational”',
"desc": "An 'experimental' denial is a medical judgment, and you can challenge it with evidence and an independent review. Plus your clinical trial coverage rights.",
"minutes": 7,
"short": "<p><strong>Short answer:</strong> An “experimental or investigational” denial is a <strong>medical judgment</strong>, so you can fight it with evidence. Ask the plan for the clinical reasoning and the policy it used, have your doctor answer it with FDA status, medical guidelines and studies, and appeal. If the plan says no again, most plans' denials of this kind can go to an <strong>independent external review</strong>. If you're in a clinical trial, most plans still have to cover your <strong>routine care</strong>.</p>",
"body": """
<h2>What the denial means</h2>
<p>The plan is saying the treatment, drug or device hasn't been proven enough for it to pay. On a claim, you may see reason code <strong>55</strong>: “Procedure/treatment/drug is deemed experimental/investigational by the payer.” Notice the last words: <em>by the payer</em>. It's the plan's judgment under its own policy, not a final ruling on your treatment.</p>
<p>Common situations:</p>
<ul>
<li><strong>An off-label drug.</strong> The drug is FDA-approved, but for a different condition. Doctors generally may prescribe a drug for an unapproved use when they judge it medically appropriate; the FDA just hasn't reviewed that use.</li>
<li><strong>A newer test, procedure or device</strong> the plan's policy hasn't caught up with.</li>
<li><strong>Care connected to a clinical trial.</strong> See the clinical trials section below. You may have more rights than you think.</li>
</ul>

<h2>What the plan has to tell you</h2>
<p>For job-based plans, when a denial is based on an experimental-treatment exclusion or medical necessity, the denial notice must either explain the scientific or clinical judgment behind it, applying the plan's terms to your medical situation, or tell you that explanation is available free on request. Ask for it. You can also ask for free copies of all documents, records and other information relevant to your claim, including the medical policy the plan used.</p>
<p>On appeal, a plan deciding whether something is experimental or investigational must consult a health care professional with appropriate training and experience in that field of medicine. Ask that your appeal be reviewed by a specialist in your condition.</p>

<h2>How to build the appeal</h2>
<ol>
<li><strong>Get the plan's policy.</strong> Find the exact language it relied on and the evidence standard it uses.</li>
<li><strong>Ask your doctor for a detailed letter.</strong> The strongest letters address the plan's reasoning directly and include:
<ul>
<li>The treatment's FDA status, and for a drug, whether your use is on the label.</li>
<li>Medical society guidelines or standard-of-care references that support it for your condition.</li>
<li>Published studies, with copies or citations.</li>
<li>Why standard treatments have failed, aren't appropriate, or carry more risk for you.</li>
</ul></li>
<li><strong>For an off-label drug, check the compendia.</strong> Medicare contractors decide many off-label drug claims by looking at major drug compendia and medical literature. For example, one Medicare contractor's policy accepts uses rated Category 1 or 2A in the NCCN Drugs and Biologics Compendium. Your doctor can cite these listings for private plans too.</li>
<li><strong>File on time.</strong> Job-based and Marketplace plans generally give you at least 180 days to appeal. <a href="/deadline/">Check your deadline</a>. If treatment can't wait, ask for an <a href="/guides/urgent-expedited-appeal/">expedited appeal</a>.</li>
</ol>

<h2>What to say in your appeal letter</h2>
<p>Keep it short and specific. A simple structure:</p>
<ol>
<li><strong>Identify the claim:</strong> your name, member ID, claim or reference number, the service, and the date of the denial.</li>
<li><strong>Quote the reason:</strong> copy the plan's exact words, including any policy name or number it cited.</li>
<li><strong>Answer it:</strong> for example, “This drug is FDA-approved and is listed in [compendium] for my condition,” or “National guidelines from [medical society] recommend this treatment for patients like me, as my doctor's letter explains.”</li>
<li><strong>Ask for the right reviewer:</strong> request that a physician in the same specialty, who wasn't involved in the first decision, review the appeal.</li>
<li><strong>Ask for the reasoning:</strong> if the denial didn't explain the scientific or clinical judgment, ask for it in writing.</li>
<li><strong>List your enclosures</strong> and ask the plan to reverse the denial.</li>
</ol>
<p>Send it to the appeals address on the denial, and keep a copy and proof of the date you sent it.</p>

<h2>If the plan says no again: external review</h2>
<p>Under federal rules, external review covers denials that involve medical judgment, and the rule specifically lists a plan's decision that a treatment is experimental or investigational. That means an independent reviewer, not your insurer, can make the final call. You generally have 4 months after the final internal denial to ask. If the reviewer overturns the denial, the insurer has to accept the decision. <a href="/guides/external-review/">How external review works</a>.</p>
<p>State external review programs must have procedures for experimental and investigational denials. Some states have their own extra steps. For example:</p>
<ul>
<li><strong>New York</strong> allows external appeals of experimental or investigational denials, and asks for a form from your physician. The attestation includes a statement that standard health services or procedures have been ineffective or would be medically inappropriate.</li>
<li><strong>California's</strong> Independent Medical Review program reviews denials of treatment as medically unnecessary or experimental/investigational.</li>
</ul>
<p><a href="/states/">Find your state's external review program</a>.</p>

<h2>Clinical trials: what most plans must cover</h2>
<p>Under the Affordable Care Act, non-grandfathered job-based and individual plans can't deny you the chance to take part in an approved clinical trial for cancer or another life-threatening disease or condition, can't deny or limit coverage of your <strong>routine patient costs</strong> in the trial, and can't discriminate against you for taking part.</p>
<ul>
<li><strong>Routine costs</strong> are items and services the plan would normally cover.</li>
<li><strong>Not included:</strong> the investigational item, device or service itself; items and services provided only for the trial's data collection and analysis; and services clearly inconsistent with widely accepted standards of care.</li>
<li>You qualify if you're eligible for the trial under its protocol and either an in-network provider has concluded the trial is appropriate for you, or you provide medical and scientific information showing it is. A plan can require you to use an in-network trial provider if one will accept you.</li>
</ul>
<p>So if the plan denied a routine scan, doctor visit or hospital stay just because you're in a trial, that denial may conflict with federal law. Say so in your appeal.</p>
<p><strong>Medicare</strong> covers the routine costs of qualifying clinical trials, such as care you'd get even without the trial. It doesn't cover the investigational item itself unless Medicare otherwise covers it, items used only for data collection, or items the research sponsor usually provides free. You may pay 20% of the Medicare-approved amount, depending on the treatment.</p>

<h2>A note on Medicare and experimental denials</h2>
<p>Original Medicare covers services that meet accepted standards of medical practice to diagnose or treat your condition. If Medicare or a Medicare Advantage plan denies something as unproven, use Medicare's appeal process: <a href="/guides/original-medicare-appeal/">Original Medicare</a> or <a href="/guides/medicare-advantage-appeal/">Medicare Advantage</a>.</p>
<p>Denied a genetic test? See <a href="/guides/genetic-testing-denied/">genetic testing denied</a>.</p>
""",
"faq": [
("What does denial code 55 mean?",
 "Claim adjustment reason code 55 means the procedure, treatment or drug is deemed experimental or investigational by the payer. It's the plan's judgment under its own policy, and you can appeal it."),
("Can an experimental denial go to external review?",
 "Yes for most job-based and individual plans. Federal rules list a plan's determination that a treatment is experimental or investigational as a medical-judgment denial eligible for independent external review."),
("Will my insurance pay for care during a clinical trial?",
 "Most non-grandfathered plans must cover routine patient costs for people in approved clinical trials for cancer or another life-threatening condition. They don't have to pay for the investigational item itself or for data-collection services."),
],
"related": ['not-covered-denial', 'not-medically-necessary-denial', 'external-review'],
"sources": ['x12', 'fda_offlabel', 'erisa_ecfr', 'lcd_33394', 'cfr_147136_ecfr', 'hcgov_external', 'ny_dfs_ext', 'ca_cdi_imr', 'usc_300gg8', 'dol_faq15', 'ncd_3101', 'medicare_trials', 'medicare_partb'],
},
# ---------------------------------------------------------------------------
{
"slug": 'billing-coding-error-denial',
"tags": ['reason:billing'],
"reviewed": ('2026-11-02', 'November 2, 2026'),
"title": 'Denied for a Billing or Coding Error (CO-16)? How to Get It Fixed',
"h1": 'Denied because of a coding or billing error',
"desc": "A claim denied for a billing or coding mistake usually needs a corrected claim from the provider, not a long appeal. How to spot it, who fixes it, and the Medicare rules.",
"minutes": 7,
"short": "<p><strong>Short answer:</strong> If the denial points to a <strong>billing or coding mistake</strong> (codes like 16, 4, 11 or 181), the fix usually belongs to the <strong>provider's billing office</strong>: they correct the claim and send it again. Get an itemized bill, compare it to your Explanation of Benefits, and call the billing office with the exact code and what looks wrong. In Original Medicare, small clerical mistakes are fixed through a <strong>reopening</strong>, not an appeal. Keep your appeal deadline in view in case the mistake turns out to be something else.</p>",
"body": """
<h2>How to tell it's a billing problem</h2>
<p>Your Explanation of Benefits (EOB) or the provider's statement may show a two-letter group code and a number, such as <strong>CO-16</strong>. The number is a standard Claim Adjustment Reason Code. These point to a mistake on the claim rather than a judgment about your care:</p>
<ul>
<li><strong>16:</strong> “Claim/service lacks information or has submission/billing error(s).”</li>
<li><strong>4:</strong> “The procedure code is inconsistent with the modifier used.”</li>
<li><strong>11:</strong> “The diagnosis is inconsistent with the procedure.”</li>
<li><strong>146:</strong> “Diagnosis was invalid for the date(s) of service reported.”</li>
<li><strong>181:</strong> “Procedure code was invalid on the date of service.”</li>
<li><strong>182:</strong> “Procedure modifier was invalid on the date of service.”</li>
<li><strong>18:</strong> an exact duplicate claim or service. If you got the service once and it was billed twice, the duplicate denial is correct, but make sure the original was paid.</li>
<li><strong>109:</strong> the claim went to the wrong payer or contractor and has to be sent to the right one.</li>
</ul>
<p>Some statements also show a <strong>remark code</strong> that adds detail. For example, <strong>M51</strong> means a missing, incomplete or invalid procedure code, <strong>M76</strong> a missing, incomplete or invalid diagnosis, and <strong>N56</strong> a procedure code that isn't correct or valid for the services or date billed. Not sure what your letter says? Start with <a href="/guides/how-to-read-a-denial-letter/">how to read a denial letter</a>.</p>
<p>If instead the denial says the care wasn't needed, wasn't covered, or needed approval first, that's a different problem with a different fix: see <a href="/guides/not-medically-necessary-denial/">not medically necessary</a>, <a href="/guides/not-covered-denial/">not covered</a> or <a href="/guides/prior-authorization-denial/">prior authorization</a>.</p>

<h2>Step 1: Get the itemized bill and line it up with your EOB</h2>
<p>CMS suggests these checks when you think a medical bill is wrong:</p>
<ul>
<li>Ask for a list of the costs for each item or service you're being billed for.</li>
<li>Make sure the “your share” amount on the EOB matches what's on your bill.</li>
<li>Make sure you weren't billed twice for the same service.</li>
<li>Check whether the billing codes match the care you got. If they don't, contact the provider's billing department.</li>
</ul>
<p>Look for the simple things too: your name, date of birth and member ID, the date of service, the right insurance company, and the provider's name. A wrong digit in an ID or a date can be enough to stop a claim.</p>

<h2>Step 2: Call the provider's billing office</h2>
<p>The provider submitted the claim, so the provider is usually the one who can correct and resubmit it. When you call:</p>
<ol>
<li>Give the date of service, the claim number from your EOB, and the exact reason code and wording.</li>
<li>Say what looks wrong, for example: “The EOB says the diagnosis doesn't match the procedure. Can you check the codes and send a corrected claim?”</li>
<li>Ask them to hold the account while the claim is corrected, so it isn't sent to you as unpaid.</li>
<li>Write down the date, the person's name, and what they promised. Call back in two to three weeks and check your next EOB.</li>
</ol>

<h2>Step 3: Ask your plan to help</h2>
<p>CMS notes that your insurance company may be able to fix billing errors with your provider. Call the member services number on your card, explain what you found, and ask whether the plan can reprocess the claim once it has the corrected information. If the EOB doesn't match the provider's bill, CMS's advice is to contact the provider. If the EOB and the bill match but you still think the plan got it wrong, you can ask your insurance company to reconsider its decision (an internal appeal).</p>

<h2>Original Medicare: reopenings, not appeals, for clerical errors</h2>
<p>Medicare has its own process for small mistakes. Under federal rules, Medicare contractors must treat <strong>clerical errors</strong>, including minor errors and omissions, as <strong>reopenings</strong> rather than appeals. A clerical error includes human or mechanical errors by the person who filed or by the contractor. CMS's examples include transposed procedure or diagnosis codes, and incorrect data such as a provider number, modifier or date of service.</p>
<ul>
<li><strong>Time limit:</strong> a reopening can be requested within 1 year of the initial determination for any reason, or within 4 years for good cause.</li>
<li><strong>How:</strong> CMS's manual says minor errors can be handled by phone or in writing. When a lot of documentation is needed, a written request or an appeal is the better route.</li>
<li><strong>If Medicare won't reopen:</strong> a contractor's choice not to reopen can't be appealed, but you can still appeal the original decision through a redetermination. That deadline is 120 days from when you receive the notice. <a href="/guides/original-medicare-appeal/">How Original Medicare appeals work</a>.</li>
</ul>
<p><strong>“Unprocessable” claims are different.</strong> If a Medicare claim came back with remark code <strong>MA130</strong>, it was returned because it had incomplete or invalid information. No appeal rights apply. The remark code itself tells the provider to “submit a new claim with the complete/correct information.” Medicare's normal 12-month claim filing limit still applies, so ask the provider not to wait. See <a href="/guides/timely-filing-denial/">timely filing denials</a>.</p>

<h2>Your right to an itemized statement in Medicare</h2>
<p>Federal law gives people with Medicare the right to ask, in writing, any doctor, provider or supplier for an itemized statement of items and services Medicare paid for. They must send it within 30 days, and a provider who knowingly fails to can face a civil penalty of up to $100 for each failure. Within 90 days of getting the statement, you can ask Medicare to review it for items that weren't provided or other billing irregularities, such as duplicate charges.</p>
<p>Medicare's guide to the Medicare Summary Notice (MSN) suggests checking each listed service against your receipts and bills. If something doesn't match, ask the provider to contact Medicare's claims office to correct it. If a claim was denied, you can call or write the provider for an itemized statement, and call 1-800-MEDICARE (1-800-633-4227) with questions about a decision on the notice. Free one-on-one help is also available from your <a href="https://www.shiphelp.org/" rel="noopener">State Health Insurance Assistance Program (SHIP)</a>.</p>

<h2>Job-based plans: they must say what's missing</h2>
<p>For job-based plans, the denial notice must describe any additional material or information needed to complete the claim, and explain why it's needed. Use that sentence as the to-do list for the billing office. If the plan instead extends its decision time because information is missing, the notice must describe the information it needs, and for most claims (not urgent care) you get at least 45 days to provide it.</p>

<h2>When a “billing error” is really something else</h2>
<p>Sometimes a corrected claim is denied again for a different reason, or the billing office says the claim was right. Then you're looking at a regular denial. Read the new reason, and if you disagree, file a written appeal before your deadline. Correcting a claim doesn't always stop the appeal clock, so note the date on the original denial. <a href="/deadline/">Check your appeal deadline</a>. Then follow <a href="/guides/how-to-appeal-a-health-insurance-denial/">the six steps to appeal</a>.</p>

<h2>Where to get help</h2>
<ul>
<li><strong>Medicare:</strong> 1-800-MEDICARE (1-800-633-4227) or your local SHIP.</li>
<li><strong>Bills you think are wrong:</strong> CMS's No Surprises Help Desk at 1-800-985-3059.</li>
<li><strong>Job-based and individual plans:</strong> your state's insurance department. <a href="/states/">Find your state</a>.</li>
</ul>
<p>Looking up a code? See <a href="/guides/denial-codes-explained/">our denial code cheat sheet</a>.</p>
""",
"faq": [
("What does denial code CO-16 mean?",
 "CO-16 means the claim or service lacks information or has a submission or billing error. CO stands for “Contractual Obligation.” Usually the provider's billing office has to correct the claim and resubmit it."),
("Can I appeal a Medicare claim that was denied for a coding mistake?",
 "In Original Medicare, clerical errors such as transposed codes or a wrong date of service are fixed through a reopening, not an appeal. A reopening can be requested within 1 year for any reason. If the claim was returned as unprocessable (remark code MA130), there are no appeal rights; the provider must submit a new, corrected claim."),
("How do I get an itemized bill?",
 "Ask the provider's billing office. If you have Medicare, federal law lets you request, in writing, an itemized statement of items and services Medicare paid for, and the provider must send it within 30 days. For a denied claim, Medicare's notice suggests calling or writing the provider for an itemized statement."),
],
"related": ['how-to-read-a-denial-letter', 'timely-filing-denial', 'original-medicare-appeal'],
"sources": ['x12', 'x12_rarc', 'cms_bill_errors', 'cms_bill_innet', 'cfr_405980', 'cfr_405927', 'cms_ch34', 'cms_redet', 'cfr_405926', 'cfr_42444', 'usc_1395b7', 'medicare_msn', 'erisa_ecfr', 'ship'],
},
# ---------------------------------------------------------------------------
{
"slug": 'timely-filing-denial',
"tags": ['reason:timely_filing'],
"reviewed": ('2026-11-02', 'November 2, 2026'),
"title": "Claim Denied for Timely Filing (CO-29)? What You Can and Can't Do",
"h1": 'Denied because the claim was filed too late',
"desc": "A timely filing denial (code 29) means the claim missed a filing deadline. Usually that's the provider's deadline, not yours. Medicare, Medicaid and private plan rules.",
"minutes": 7,
"short": "<p><strong>Short answer:</strong> Reason code <strong>29</strong> means the claim was sent after the filing deadline. In most cases the <strong>provider</strong> files the claim, so the missed deadline is the provider's problem to sort out with the plan. Before paying anything, ask the provider why it was late and whether it can bill you. In Original Medicare the limit is <strong>12 months</strong> from the date of service, there are a few exceptions, and the late-filing denial itself generally can't be appealed. If the provider never filed at all, you can file the claim yourself.</p>",
"body": """
<h2>What the denial means</h2>
<p>Claim Adjustment Reason Code <strong>29</strong> reads: “The time limit for filing has expired.” The plan isn't saying your care was unnecessary or uncovered. It's saying the claim arrived after the plan's deadline for submitting claims.</p>
<p>Look at the group code in front of it. The standard labels are <strong>CO</strong>, “Contractual Obligation,” and <strong>PR</strong>, “Patient Responsibility.” If you see CO-29, ask the provider's billing office directly why the amount is showing up on your bill.</p>
<p>Two different deadlines get mixed up, so keep them apart:</p>
<ul>
<li>The <strong>filing deadline</strong> is for sending the claim in the first place. That's what code 29 is about.</li>
<li>The <strong>appeal deadline</strong> is for challenging a decision on a claim. <a href="/deadline/">Check that one here</a>.</li>
</ul>

<h2>Original Medicare: the 12-month rule</h2>
<p>For Medicare Part A and Part B, a claim must be filed no later than 1 calendar year after the date of service. If the last day falls on a federal non-workday, the deadline moves to the next workday. The rules allow more time in a few situations:</p>
<ul>
<li><strong>Medicare's own error.</strong> If the claim was late because of an error or misrepresentation by Medicare or an HHS employee or contractor, the deadline is extended through the last day of the 6th calendar month after the month you're told the error was corrected. This extension isn't available more than 4 years after the date of service.</li>
<li><strong>Retroactive Medicare.</strong> If your Medicare coverage was approved retroactively to a date on or before the service, the deadline is extended through the 6th calendar month after the month you were notified.</li>
<li><strong>Medicaid or a Medicare Advantage plan took its payment back.</strong> If, after retroactive Medicare entitlement or retroactive disenrollment from a Medicare Advantage or PACE plan, Medicaid or the plan recovered its payment from the provider 6 months or more after the service, the deadline is extended through the 6th calendar month after that recovery.</li>
</ul>

<h2>Can a Medicare provider bill you for a late claim?</h2>
<p>CMS's claims manual (in a 2011 revision) says that when you asked for payment in time but the provider is responsible for not filing a timely claim, the provider may not charge you for the services, except for the deductible and coinsurance you would have owed if Medicare had paid.</p>
<p>The late-filing denial itself is not appealable: federal rules list a determination that a provider or supplier failed to submit a claim on time as an action that isn't an initial determination and can't be appealed. The same CMS manual adds that if you disagree that the claim was late, or with a finding that <em>you</em> are responsible for the late filing, the usual appeal rights are available to you. If you're being told you owe money because a claim was filed late, call 1-800-MEDICARE (1-800-633-4227) or your <a href="https://www.shiphelp.org/" rel="noopener">State Health Insurance Assistance Program (SHIP)</a> and ask what applies to your claim.</p>

<h2>If the provider never filed: file it yourself</h2>
<p>Most Medicare providers file claims for you. If you paid and a provider refuses to file, Medicare.gov says you'll have to submit your own claim, and it must be filed no later than 12 months after the date of service. You'll need:</p>
<ul>
<li>The Patient Request for Medical Payment form (<strong>CMS-1490S</strong>).</li>
<li>The itemized bill from the provider.</li>
<li>A letter explaining why you're filing yourself, for example that the provider refuses to file the claim.</li>
<li>Any supporting documents.</li>
</ul>
<p>Mail it to the address for your state listed with the form. Don't wait: the 12-month clock still applies.</p>

<h2>Medicaid</h2>
<p>Federal rules require state Medicaid agencies to have providers submit all claims no later than 12 months from the date of service. Medicaid also limits participation to providers who accept, as payment in full, the amount Medicaid pays plus any deductible, coinsurance or copayment the program requires you to pay. If a Medicaid provider sends you a bill for a covered service, call your state Medicaid agency or your plan and ask whether you can be charged. <a href="/guides/medicaid-appeal/">How Medicaid appeals work</a>.</p>

<h2>Medicare Advantage</h2>
<p>Medicare Advantage plans set filing and payment terms with their network providers in their contracts. Federal rules do require every Medicare Advantage plan to protect its members from being held liable for fees that are the plan's legal obligation to pay, and to make sure its provider contracts bar providers from holding members liable for those fees. If a network provider bills you after a late-filing denial, call the plan, explain what happened, and ask whether you can be billed. If the plan denies payment and you disagree, you can ask for a reconsideration. <a href="/guides/medicare-advantage-appeal/">How Medicare Advantage appeals work</a>.</p>

<h2>Job-based and individual plans</h2>
<p>Federal rules for job-based plans don't set a specific filing deadline, but the Department of Labor says a plan's claim procedures must be reasonable and can't unduly inhibit or hamper people from filing claims. Check your Summary Plan Description for the plan's filing limit, especially if you filed the claim yourself.</p>
<p>For provider-filed claims, many states set filing deadlines in law. Two examples:</p>
<ul>
<li><strong>New York</strong> requires providers to submit claims within 120 days after the date of service, unless the contract gives the provider more time. A participating (in-network) provider can ask the insurer to reconsider a claim denied only for being late if it shows the delay came from an unusual event and that it normally files on time; if the insurer pays, it can reduce the payment by up to 25%.</li>
<li><strong>Texas</strong> applies a 95-day claim filing deadline to Texas-licensed physicians and providers, whether or not they're in network, though a provider and insurer can agree by contract to a longer period.</li>
</ul>
<p>For a job-based plan, a denial of payment counts as an adverse benefit determination under the federal claims rules, so if you filed the claim yourself and think the plan applied the wrong deadline, you can appeal in writing. Your state insurance department can tell you what applies in your state. <a href="/states/">Find your state</a>.</p>

<h2>What to do, step by step</h2>
<ol>
<li><strong>Don't pay yet.</strong> Get the EOB and the provider's bill and check the group code (CO or PR) and the dates.</li>
<li><strong>Call the billing office.</strong> Ask: “When did you first submit this claim? Do you have proof it was sent on time? Under your contract with my plan, can you bill me for a late-filed claim?” If you gave them the right insurance information on time, say so.</li>
<li><strong>Look for a reason it was late.</strong> Wrong insurance on file, a coordination-of-benefits mix-up, or retroactive coverage can matter, especially for Medicare's exceptions above. Bring proof, such as the insurance card you gave at check-in.</li>
<li><strong>Call your plan.</strong> Ask what date the plan received the claim, what deadline it applied, and whether you can be billed for the amount.</li>
<li><strong>If the claim was never filed,</strong> ask the provider to file it now, or file it yourself if the plan allows it.</li>
<li><strong>Get help if you're stuck:</strong> 1-800-MEDICARE and SHIP for Medicare, your state Medicaid agency for Medicaid, and your state insurance department for private plans.</li>
</ol>
<p>Related: <a href="/guides/billing-coding-error-denial/">claims denied for billing or coding errors</a>, which can turn into timely filing denials if the corrected claim is sent too late.</p>
""",
"faq": [
("What does denial code CO-29 mean?",
 "CO-29 means the time limit for filing the claim has expired. CO stands for “Contractual Obligation,” so ask the provider's billing office why the amount appears on your bill before paying."),
("What is Medicare's timely filing limit?",
 "Original Medicare claims must be filed no later than 1 calendar year (12 months) after the date of service. There are limited extensions, for example when Medicare's own error caused the delay or your Medicare coverage was approved retroactively."),
("Can I appeal a timely filing denial?",
 "In Original Medicare, the late-filing denial itself isn't appealable, but CMS's manual says you can use the usual appeal rights if you disagree that the claim was late or that you're responsible for the late filing. For job-based plans, a denial of payment counts as an adverse benefit determination you can appeal in writing."),
],
"related": ['billing-coding-error-denial', 'original-medicare-appeal', 'how-to-read-a-denial-letter'],
"sources": ['x12', 'cfr_42444', 'cms_r2140', 'cfr_405926', 'medicare_claims', 'cfr_44745', 'cfr_44715', 'cfr_422504', 'dol_claims_faq', 'erisa_ecfr', 'ny_dfs_rights', 'tdi_claims', 'ship'],
},
# ---------------------------------------------------------------------------
{
"slug": 'letter-of-medical-necessity',
"tags": ['reason:medical_necessity'],
"reviewed": ('2026-11-02', 'November 2, 2026'),
"title": 'Letter of Medical Necessity: What Your Doctor Should Include (Checklist)',
"h1": 'Letter of medical necessity: what your doctor should include',
"desc": "A strong letter of medical necessity answers the plan's exact reason, points to your records, and meets the plan's criteria. A checklist for you and your doctor.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> A letter of medical necessity is your doctor's written explanation of why you need a service, drug or device. The strongest letters <strong>quote the plan's reason for denial and answer it point by point</strong>, show how you meet the plan's <strong>written criteria</strong>, and point to <strong>records made at the time of your care</strong>. A letter on its own isn't always enough: send the office notes, test results and treatment history that back it up.</p>",
"body": """
<h2>When you need one</h2>
<p>You'll usually need a letter of medical necessity when a plan:</p>
<ul>
<li>Denies a service as <a href="/guides/not-medically-necessary-denial/">not medically necessary</a>.</li>
<li>Requires <a href="/guides/prior-authorization-denial/">prior authorization</a> and wants proof first.</li>
<li>Won't cover a drug that's off its formulary, or wants you to try other drugs first. See <a href="/guides/prescription-drug-denial/">prescription drug denials</a>.</li>
<li>Says a treatment is <a href="/guides/experimental-investigational-denial/">experimental or investigational</a>.</li>
</ul>

<h2>What “medically necessary” means</h2>
<p>The letter has to speak the plan's language. A few official definitions:</p>
<ul>
<li><strong>HealthCare.gov:</strong> “Health care services or supplies needed to diagnose or treat an illness, injury, condition, disease or its symptoms and that meet accepted standards of medicine.”</li>
<li><strong>Medicare.gov:</strong> “Services or supplies that meet accepted standards of medical practice to diagnose or treat your medical condition.”</li>
<li><strong>Medicare law</strong> bars payment for items and services that are not “reasonable and necessary for the diagnosis or treatment of illness or injury or to improve the functioning of a malformed body member.”</li>
</ul>
<p>Your plan's own definition is in your plan documents, and its detailed rules for a specific service are in its clinical or medical policy. Ask for both. Job-based plans must give you, free on request, the documents and other information relevant to your claim.</p>

<h2>Why the records matter as much as the letter</h2>
<p>Medicare's rules for its own claim reviewers show why a letter needs backup. CMS's Program Integrity Manual says physician attestations and supplier-prepared statements “by themselves do NOT provide sufficient documentation of medical necessity,” and that what's submitted must match what's in the patient's medical record. Services are expected to be documented in the medical record at the time they're provided, and any later amendment or late entry must show its date and author. CMS also notes that check-box templates often fail to capture enough clinical detail.</p>
<p>Those are Medicare fee-for-service rules, and private plans set their own. But the lesson carries over: a letter is strongest when it summarizes and points to records that already exist, not when it stands alone.</p>

<h2>The checklist: what the letter should include</h2>
<p>Give this list to your doctor's office:</p>
<ol>
<li><strong>Who and what.</strong> Your name, date of birth, member ID, claim or reference number, and the exact service, drug (with dose) or device, with its code if known.</li>
<li><strong>The denial, quoted.</strong> The plan's exact reason, and the name or number of any policy it cited.</li>
<li><strong>Your diagnosis</strong> and how it affects your daily life and function.</li>
<li><strong>Your history:</strong> treatments already tried, with dates, how long, and what happened (didn't work, side effects, or not safe for you).</li>
<li><strong>How you meet the plan's criteria</strong>, item by item, with the record that shows each one.</li>
<li><strong>Why this, and why now:</strong> what's expected to improve, and what's likely to happen if treatment is delayed or denied.</li>
<li><strong>Why the alternatives won't do</strong>, if the plan suggested a cheaper or different option.</li>
<li><strong>Evidence:</strong> medical guidelines or published studies that support the treatment for your condition.</li>
<li><strong>Urgency:</strong> if waiting could seriously harm your health, say so plainly and ask for an <a href="/guides/urgent-expedited-appeal/">expedited decision</a>.</li>
<li><strong>Signature and credentials</strong>, dated, on letterhead, with a phone number for questions.</li>
<li><strong>Enclosures:</strong> a list of the records attached, such as office notes, test and imaging results, and medication history.</li>
</ol>

<h2>Prescription drugs: what the prescriber has to say</h2>
<p>For Medicare drug plans (Part D), an exception request needs a supporting statement from the prescriber, by phone or in writing. For a drug that's not on the formulary, the statement must say the drug is medically necessary and explain, for example, that the formulary alternatives would not be as effective for you, would have adverse effects for you, or both; or that other drugs required first have been or are likely to be ineffective or harmful. For a lower copay tier, the statement must say the preferred drugs would not be as effective for you or would have adverse effects, or both. A plan may ask for a written follow-up and more medical documentation if the statement was given by phone.</p>
<p>The clock matters: a Part D plan generally has to decide a standard exception request no later than 72 hours after it gets the prescriber's supporting statement, or 24 hours for an expedited request. If the statement hasn't arrived within 14 days of the request, the clock starts anyway, but the plan may be deciding without your prescriber's input, so get the statement in quickly.</p>
<p>For Marketplace and other plans that must cover essential health benefits, you, someone you designate, or your prescribing doctor can ask for an exception for a drug that's not on the list. The plan must decide within 72 hours, or within 24 hours in exigent circumstances, such as when your health, life or ability to regain maximum function may be seriously at risk, or when you're already being treated with a drug that's not on the list. A denial can go to an independent reviewer.</p>

<h2>Who reads it</h2>
<ul>
<li><strong>Job-based plans:</strong> on appeal, the plan must consider everything you submit, whether or not it was part of the first decision. For denials based on medical judgment, it must consult a health care professional with appropriate training and experience in that field.</li>
<li><strong>Medicare Advantage:</strong> a denial based on medical necessity must be reviewed by a physician or other appropriate health care professional with expertise suited to the service, and the appeal (reconsideration) must be decided by someone who wasn't involved in the first decision. Plans must make medical necessity decisions based on factors including your medical history and your doctor's recommendations, and they must follow Original Medicare's national and local coverage rules. A plan can use its own internal criteria only when Medicare's criteria aren't fully established, and those criteria must be publicly accessible and based on current evidence. Ask which criteria were used, and have your doctor answer them.</li>
<li><strong>External review:</strong> in the federal process, the independent reviewer looks at the claim fresh and isn't bound by the plan's decision. It considers your medical records, the attending health care professional's recommendation, practice guidelines that include evidence-based standards, and the plan's clinical review criteria, among other things. Your doctor's recommendation is one of the things the reviewer must consider, so a clear letter matters. <a href="/guides/external-review/">How external review works</a>.</li>
</ul>

<h2>How to ask your doctor's office</h2>
<p>Offices write many of these, so make it easy:</p>
<ul>
<li>Send a copy of the denial, with the reason highlighted.</li>
<li>Send the plan's clinical policy or criteria, if you have it.</li>
<li>Give your deadline and the date you need the letter, about two weeks earlier. <a href="/deadline/">Work out your deadline</a>.</li>
<li>Ask whether the doctor can also request a peer-to-peer conversation with the plan's reviewer, if the plan offers one.</li>
<li>Ask for a copy of the letter and the records sent, for your file.</li>
</ul>
<p>If your doctor's office sends the letter directly to the plan, confirm it was received and attached to your appeal.</p>

<h2>A note on medical equipment in Medicare</h2>
<p>Medicare stopped using Certificates of Medical Necessity and DME Information Forms for medical equipment claims with dates of service on or after January 1, 2023, after stakeholders said the forms were burdensome and duplicative of information already on the claim or in the medical record. If a supplier asks you for one of these older forms, the medical record is what counts now.</p>
<p>Medical equipment denied? See <a href="/guides/durable-medical-equipment-denial/">durable medical equipment denials</a>.</p>
<p>Want your doctor to talk to the plan's reviewer directly? See <a href="/guides/peer-to-peer-review/">how to request a peer-to-peer review</a>.</p>
""",
"faq": [
("What is a letter of medical necessity?",
 "A letter from your doctor explaining why a service, drug or device is needed for your condition. The best ones quote the plan's reason for denial, answer it point by point, and point to your medical records."),
("Is a doctor's letter enough to win an appeal?",
 "Not always. CMS tells Medicare reviewers that physician attestations by themselves don't provide sufficient documentation of medical necessity; the medical record has to support them. Send office notes, test results and treatment history with the letter."),
("What does a prescriber need to say for a Medicare Part D exception?",
 "For a non-formulary drug, the prescriber's supporting statement must say the drug is medically necessary, for example because formulary alternatives would not be as effective for you, would have adverse effects, or both. The plan generally decides within 72 hours of getting the statement, or 24 hours if expedited."),
],
"related": ['not-medically-necessary-denial', 'prescription-drug-denial', 'external-review'],
"sources": ['hcgov_medneed', 'medicare_partb', 'usc_1395y', 'erisa_ecfr', 'cms_pim3', 'cfr_423578', 'cfr_423568', 'cfr_423572', 'cfr_156122', 'cfr_422566', 'cfr_422590', 'cfr_422101', 'cms_ma_criteria', 'cfr_147136_ecfr', 'cms_cmn_end'],
},
# ---------------------------------------------------------------------------
{
"slug": 'physical-therapy-denial',
"tags": ['reason:medical_necessity'],
"reviewed": ('2026-11-09', 'November 9, 2026'),
"title": 'Physical Therapy Denied or Capped? How to Appeal Visit Limits',
"h1": 'Physical therapy denied or capped',
"desc": "Medicare has no hard cap on physical therapy, and therapy to maintain function can be covered. How visit limits, the KX threshold and 'no progress' denials work, and how to appeal.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> If you have Medicare, there's <strong>no hard cap</strong> on medically necessary outpatient physical therapy. The old cap is now a dollar <strong>threshold</strong> ($2,480 for physical and speech therapy combined in 2026) above which your therapist must add a code to the claim. Therapy to <strong>maintain</strong> function or slow decline can be covered too, so “you've stopped improving” isn't a reason on its own. With other plans, check whether you hit a written <strong>visit limit</strong> or were denied as not medically necessary. The fix is different for each.</p>",
"body": """
<h2>First, find out which kind of denial you have</h2>
<p>Read the denial letter or Explanation of Benefits closely. Physical therapy denials usually come down to one of these questions:</p>
<ul>
<li><strong>Is it medically necessary?</strong> The plan says the therapy isn't needed, or isn't needed at this frequency. See <a href="/guides/not-medically-necessary-denial/">not medically necessary denials</a>.</li>
<li><strong>Are you still improving?</strong> The plan says you've “plateaued.” In Medicare, that alone isn't a valid reason (see below).</li>
<li><strong>Did you use up a benefit limit?</strong> Your plan covers a set number of visits a year and says you've reached it. That's a coverage question, not a medical one. See <a href="/guides/not-covered-denial/">“not covered” denials</a>.</li>
<li><strong>Was approval missing?</strong> The plan required prior authorization for more visits. See <a href="/guides/prior-authorization-denial/">prior authorization denials</a>.</li>
</ul>

<h2>Original Medicare: no cap, but a threshold</h2>
<p>Medicare Part B helps pay for medically necessary outpatient physical therapy if you're eligible, and a doctor or other qualified provider must certify that you need it. After the Part B deductible, you pay 20% of the Medicare-approved amount. Medicare.gov says: “There's no limit on how much Medicare pays for your medically necessary outpatient therapy services in one calendar year.”</p>
<p>Medicare used to cap therapy. The Bipartisan Budget Act of 2018 repealed the caps, but the law kept the old cap amounts as <strong>thresholds</strong>. Above them, claims must include a code called the <strong>KX modifier</strong>, and CMS says claims over the threshold without it are denied. The amounts for 2026 are:</p>
<ul>
<li><strong>$2,480</strong> for physical therapy and speech-language pathology combined.</li>
<li><strong>$2,480</strong> for occupational therapy, counted separately.</li>
</ul>
<p>Above <strong>$3,000</strong> in a year (counted separately for occupational therapy), claims can be picked for targeted medical review. Neither number is a limit on your care. If a claim above the threshold was denied, ask your therapist's billing office whether the KX modifier was left off, and whether they can correct the claim. <a href="/guides/billing-coding-error-denial/">How billing errors get fixed</a>.</p>

<h3>“You've stopped improving” isn't enough</h3>
<p>Under the <strong>Jimmo v. Sebelius</strong> settlement, approved by a court on January 24, 2013, Medicare coverage of skilled care “does not turn on the presence or absence of a beneficiary's potential for improvement, but rather on the beneficiary's need for skilled care.” It applies to skilled nursing facility, home health and outpatient therapy settings. A maintenance program can be covered “so long as the beneficiary requires skilled care for the safe and effective performance of the program.” Medicare.gov says you can get therapy “to help improve or maintain your current function, or slow your rate of decline.”</p>
<p>If your denial says you've plateaued, your appeal should say why you still need a skilled therapist, not just exercises you could do on your own. For example, the therapy may need a therapist's skill to be done safely, or you'd likely decline without it.</p>

<h3>If your therapist gives you an ABN</h3>
<p>If your therapist thinks Medicare won't pay, they may give you an <strong>Advance Beneficiary Notice of Noncoverage (ABN)</strong>. Medicare's therapy booklet says your provider must tell you your services aren't medically necessary before giving you one, and they “can't give you an ABN only because your therapy expenses have reached a certain amount.” An ABN isn't an official Medicare denial. If you want the therapy and want to keep your right to appeal, choose the option that has the claim sent to Medicare. If you choose not to have it billed, you can't file an appeal.</p>

<h2>Medicare Advantage</h2>
<p>Medicare Advantage plans may require prior authorization before they cover certain services. But they must follow Original Medicare's national and local coverage rules, including its general coverage conditions. A plan can use its own coverage criteria only when Medicare's criteria aren't fully established, and those criteria must be publicly accessible and based on current evidence. If your plan cut off therapy, ask which criteria it used and whether they're stricter than Original Medicare's. <a href="/guides/medicare-advantage-appeal/">How to appeal in Medicare Advantage</a>.</p>

<h2>Marketplace and individual plans</h2>
<p>“Rehabilitative and habilitative services and devices” are one of the essential health benefits that Marketplace plans must cover. HealthCare.gov describes them as services and devices that help people with injuries, disabilities or chronic conditions gain or recover mental and physical skills. Federal rules define habilitative services as care that helps a person keep, learn or improve skills and functioning for daily living, and physical therapy can be one of them.</p>
<p>Plans can set visit limits, but since the 2017 plan year, CMS has required separate visit limits for habilitative and rehabilitative services. Federal rules also bar plans from putting less favorable limits on habilitative services than on rehabilitative ones. If you were told you hit your limit, check which limit was counted. Habilitative visits shouldn't use up your rehabilitative visits, or the other way around. <a href="/guides/aca-marketplace-appeal/">How to appeal a Marketplace plan</a>.</p>

<h2>Job-based plans</h2>
<p>Your plan's visit limits and rules are in its plan documents. You have the right to get, free on request, the documents and other information relevant to your claim. If the denial was a medical judgment, such as “not medically necessary,” the plan must consult a health care professional with appropriate training and experience in that field when it decides your appeal. <a href="/guides/employer-plan-appeal/">How to appeal a job-based plan</a>.</p>

<h2>Medicaid</h2>
<p>For adults, physical therapy is an optional Medicaid benefit, so what's covered depends on your state. For children and young adults under 21, Medicaid's EPSDT benefit covers medically necessary services to “correct and ameliorate health conditions,” even if the state plan doesn't otherwise cover them. If your child's therapy was denied, say in the appeal that EPSDT applies. <a href="/guides/medicaid-appeal/">How to appeal in Medicaid</a>.</p>

<h2>How to build the appeal</h2>
<ol>
<li><strong>Check your deadline first.</strong> <a href="/deadline/">Work out your appeal deadline</a>.</li>
<li><strong>Get the plan's reason and its criteria.</strong> Ask which clinical policy or guideline it applied.</li>
<li><strong>Get your therapy records:</strong> the evaluation, the plan of care, progress notes, and any test scores or measurements over time.</li>
<li><strong>Ask your therapist and doctor for a letter</strong> that explains your goals, what skilled care you still need and why, and what's likely to happen without it. <a href="/guides/letter-of-medical-necessity/">What the letter should include</a>.</li>
<li><strong>Answer the exact reason.</strong> For a plateau denial, cite maintenance coverage. For a visit limit, check how the visits were counted. For a missing code, ask for a corrected claim.</li>
<li><strong>If the plan says no again,</strong> ask about <a href="/guides/external-review/">independent external review</a>. <a href="/states/">Find your state's rules and contacts</a>.</li>
</ol>
<p>Keep going to therapy only if you understand what you might owe. Ask the plan and the clinic before you continue.</p>
""",
"faq": [
("Does Medicare limit how many physical therapy visits I can get?",
 "No. Medicare.gov says there's no limit on how much Medicare pays for medically necessary outpatient therapy. The old cap amount is now a threshold ($2,480 for physical and speech therapy combined in 2026) above which claims must carry the KX modifier."),
("Can Medicare stop paying for therapy because I'm not improving?",
 "Not for that reason alone. Under the Jimmo settlement, coverage depends on whether you need skilled care, not on whether you can improve. Therapy to maintain function or slow decline can be covered."),
("Can a Marketplace plan limit physical therapy visits?",
 "Plans can set visit limits, but since 2017 they must keep separate limits for habilitative and rehabilitative services, and habilitative limits can't be less favorable than rehabilitative ones."),
],
"related": ['not-medically-necessary-denial', 'letter-of-medical-necessity', 'home-health-care-denial'],
"sources": ['medicare_pt', 'medicare_therapy_pub', 'cms_therapy', 'cms_jimmo', 'medicare_protections', 'medicare_compare', 'cfr_422101', 'hcgov_coverage', 'cfr_156115', 'cms_nbpp2016', 'erisa_ecfr', 'medicaid_benefits', 'medicaid_epsdt'],
},
# ---------------------------------------------------------------------------
{
"slug": 'home-health-care-denial',
"tags": ['reason:medical_necessity'],
"reviewed": ('2026-11-09', 'November 9, 2026'),
"title": 'Home Health Care Denied? Medicare Homebound Rules and How to Appeal',
"h1": 'Home health care denied',
"desc": "Denied home health care, or told it's ending? What 'homebound' really means, why 'not improving' isn't a reason, and how to use Medicare's fast appeal.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> Medicare covers home health care at <strong>no cost to you</strong> if you're <strong>homebound</strong>, need part-time or intermittent <strong>skilled care</strong>, are under a doctor's or allowed practitioner's care with a plan of care, and use a Medicare-certified agency. Being homebound doesn't mean you never leave: trips for medical care, religious services and short, infrequent outings are allowed. If your agency says covered care is <strong>ending</strong>, you can ask for a <strong>fast appeal</strong>. Ask no later than noon the day before the end date on your notice.</p>",
"body": """
<h2>Who qualifies in Original Medicare</h2>
<p>To get Medicare home health coverage, you must meet every one of these:</p>
<ul>
<li><strong>You're confined to the home</strong> (“homebound”; see below).</li>
<li><strong>You're under the care of a physician or allowed practitioner</strong>, and you're under a plan of care.</li>
<li><strong>You need skilled care:</strong> intermittent skilled nursing, physical therapy, speech-language pathology, or continuing occupational therapy.</li>
<li><strong>A Medicare-certified home health agency</strong> provides the care.</li>
</ul>
<p>Medicare.gov adds that a doctor or other health care provider, like a nurse practitioner, must see you in person, and must order your care.</p>
<p><strong>What you pay:</strong> “You pay nothing for covered home health services.” For Medicare-covered medical equipment, you pay 20% of the Medicare-approved amount after the Part B deductible. Medicare doesn't pay for 24-hour-a-day care at home.</p>

<h2>What “homebound” means</h2>
<p>Medicare.gov describes it this way: leaving home isn't recommended because of your condition, or you have trouble leaving home without help. And you're normally unable to leave home, and leaving takes a lot of effort.</p>
<p>You can still leave sometimes. “You may leave home for medical treatment or short, infrequent absences for non-medical reasons, like attending religious services.” Medicare's manual for home health says:</p>
<ul>
<li>Trips for health care treatment don't count against you.</li>
<li>Attending adult day care doesn't disqualify you.</li>
<li>Any absence to attend a religious service is treated as infrequent or short.</li>
<li>Examples of other short or infrequent absences include “an occasional trip to the barber, a walk around the block or a drive,” or going to a family reunion, funeral or graduation.</li>
</ul>
<p>If your denial says you aren't homebound, your appeal should describe, with your doctor's support, what it takes for you to leave home and how often you do.</p>

<h2>What “part-time or intermittent” means</h2>
<p>Medicare home health is not round-the-clock care. Under the Medicare law:</p>
<ul>
<li><strong>Intermittent</strong> skilled nursing means care that's provided or needed on fewer than 7 days each week, or less than 8 hours each day for periods of 21 days or less (with extensions in exceptional circumstances when the need is finite and predictable).</li>
<li><strong>Part-time or intermittent</strong> skilled nursing and home health aide services, combined, must be less than 8 hours each day and 28 or fewer hours each week. Up to 35 hours a week may be allowed, reviewed case by case.</li>
</ul>

<h2>“Not improving” isn't a valid reason</h2>
<p>Under the <strong>Jimmo v. Sebelius</strong> settlement, Medicare coverage of skilled care “does not turn on the presence or absence of a beneficiary's potential for improvement, but rather on the beneficiary's need for skilled care.” It applies to home health, skilled nursing facility and outpatient therapy settings. Skilled care can be covered when it's “necessary to maintain the patient's current condition or prevent or slow further deterioration.” If you're told care is ending because you've stopped improving, ask what skilled need the agency or plan says you no longer have.</p>

<h2>If your care is being cut or ended</h2>
<p>Home health agencies give written notices before changing your care. Know which one you have:</p>
<ul>
<li><strong>Notice of Medicare Non-Coverage (NOMNC):</strong> all covered care is ending. You should get it at least 2 days before covered services end. You can ask the Beneficiary and Family Centered Care Quality Improvement Organization (BFCC-QIO), an independent reviewer, for a <strong>fast appeal</strong>. Ask no later than noon the day before the end date on the notice. The QIO generally decides by close of business the day after it gets the information it needs. <a href="/guides/urgent-expedited-appeal/">More on fast appeals</a>.</li>
<li><strong>Home Health Change of Care Notice (HHCCN):</strong> the agency is reducing or stopping some items or services in your plan of care. Agencies must give written notice before reducing or ending an item or service.</li>
<li><strong>Advance Beneficiary Notice of Noncoverage (ABN):</strong> the agency thinks Medicare won't pay for a service. An ABN isn't an official Medicare denial. If you want the service, choose the option that has the claim sent to Medicare so you can appeal if it's denied.</li>
</ul>
<p>Moving from a hospital or nursing facility to home health? See <a href="/guides/hospital-discharge-appeal/">hospital discharge appeals</a> and <a href="/guides/skilled-nursing-facility-denial/">skilled nursing facility stays cut short</a>.</p>
<p>For a regular denial of a home health claim in Original Medicare, use the standard appeal process. <a href="/guides/original-medicare-appeal/">How to appeal in Original Medicare</a>.</p>

<h3>A note on the Review Choice Demonstration</h3>
<p>In Illinois, Ohio, Texas, North Carolina, Florida and Oklahoma, CMS runs a Review Choice Demonstration that reviews home health agencies' Medicare claims, either before the claim is paid or afterward. CMS has announced plans to add California for billing periods starting on or after January 18, 2027, pending federal paperwork approval. That's a review of the agency's billing, not an appeal step for you. If your agency says a claim review is holding up your care, ask it to explain what's needed and who must provide it.</p>

<h2>Medicare Advantage</h2>
<p>Medicare Advantage plans must cover all the services Original Medicare Parts A and B cover, and follow Medicare's national and local coverage rules. They can require prior authorization, but CMS says it may only be used to confirm diagnoses or other medical criteria, or to make sure a service is medically necessary, and an approval must stay valid for as long as medically reasonable and necessary. Once a plan approves a service through prior authorization, it may not deny coverage later on the basis of lack of medical necessity, except for good cause or reliable evidence of fraud or similar fault. If you switch to a new Medicare Advantage plan during an active course of treatment, CMS requires most plans (coordinated care plans) to give at least a 90-day transition period, during which they can't require prior authorization for that treatment. <a href="/guides/medicare-advantage-appeal/">How to appeal in Medicare Advantage</a>.</p>

<h2>Medicaid</h2>
<p>Home health is a mandatory Medicaid benefit. Federal rules say Medicaid can't limit home health to people who are homebound, and coverage can't depend on needing nursing or therapy services. A practitioner must have a face-to-face encounter with you related to the main reason for home health, within the 90 days before or the 30 days after care starts. <a href="/guides/medicaid-appeal/">How to appeal in Medicaid</a>.</p>

<h2>Job-based and Marketplace plans</h2>
<p>Coverage rules for home health vary by plan. Check your plan documents for what's covered, any visit limits, and whether prior authorization is needed, then appeal as you would any other denial. <a href="/guides/how-to-appeal-a-health-insurance-denial/">The general appeal steps</a>.</p>

<h2>How to build the appeal</h2>
<ol>
<li><strong>Act fast if care is ending.</strong> Call the QIO on your notice by noon the day before the end date. For other denials, <a href="/deadline/">work out your deadline</a>.</li>
<li><strong>Get the reason in writing</strong>, and the criteria the plan or agency used.</li>
<li><strong>Get your records:</strong> the plan of care, visit notes, the in-person visit note, and therapy or nursing assessments.</li>
<li><strong>Ask your doctor for a letter</strong> that explains why you're homebound, what skilled care you need, and what's likely to happen without it. <a href="/guides/letter-of-medical-necessity/">What the letter should include</a>.</li>
<li><strong>If the plan says no again,</strong> ask about the next level of appeal or <a href="/guides/external-review/">external review</a>. <a href="/states/">Find your state's contacts</a>.</li>
</ol>
""",
"faq": [
("Can I leave the house and still be homebound for Medicare?",
 "Yes. You can leave for medical treatment and for short, infrequent non-medical absences, like religious services. Medicare's manual also says adult day care doesn't disqualify you, and gives examples like an occasional trip to the barber or a walk around the block."),
("How do I appeal when my home health care is ending?",
 "If you have Original Medicare and got a Notice of Medicare Non-Coverage, ask the BFCC-QIO on the notice for a fast appeal no later than noon the day before the end date."),
("Does Medicare cover home health if I'm not getting better?",
 "It can. Under the Jimmo settlement, coverage depends on your need for skilled care, not on whether you can improve. Skilled care to maintain your condition or slow decline can be covered."),
],
"related": ['urgent-expedited-appeal', 'original-medicare-appeal', 'physical-therapy-denial'],
"sources": ['medicare_hh', 'cfr_40942', 'cms_bp7', 'usc_1395x', 'cms_jimmo', 'medicare_fast', 'cms_hhccn', 'medicare_protections', 'cms_rcd', 'cfr_422101', 'cms_4201_fs', 'cfr_422138', 'medicaid_benefits', 'cfr_44070'],
},
# ---------------------------------------------------------------------------
{
"slug": 'mri-ct-scan-denial',
"tags": ['reason:prior_auth'],
"reviewed": ('2026-11-09', 'November 9, 2026'),
"title": 'MRI or CT Scan Denied? How to Appeal an Imaging Denial',
"h1": 'MRI or CT scan denied',
"desc": "Most MRI and CT denials are prior authorization denials. What Medicare covers, the 2026 rules on decision times and denial reasons, and how to appeal.",
"minutes": 7,
"short": "<p><strong>Short answer:</strong> Most MRI and CT scan denials come from <strong>prior authorization</strong>: the plan wants proof the scan is needed before it pays. Ask your doctor's office to send the plan your symptoms, exam findings and what's been tried, ask for the <strong>specific reason</strong> and the criteria used, and appeal. Original Medicare usually doesn't require prior approval. In Medicare Advantage, most appealed prior authorization denials in 2024 were overturned.</p>",
"body": """
<h2>Why imaging gets denied</h2>
<p>Prior authorization means approval from a health plan that may be required before you get a service, for it to be covered. HealthCare.gov notes that it “isn't a promise your health insurance or plan will cover the cost.” A scan can be denied before it happens (the request is turned down) or after (the claim is denied because approval was missing or the plan decides the scan wasn't needed). If the scan hasn't happened yet, you have time to fix the request. If it already happened, see <a href="/guides/prior-authorization-denial/">denied for no prior authorization</a>.</p>

<h2>Read the denial closely</h2>
<p>Before you call anyone, find these on the letter or Explanation of Benefits:</p>
<ul>
<li><strong>The exact reason.</strong> Was approval never requested, was the scan judged not medically necessary, or did the plan want a different test first?</li>
<li><strong>Who decided</strong>, and the phone number or address for questions and appeals.</li>
<li><strong>Your deadline</strong> to appeal, and whether you can ask for a faster decision.</li>
<li><strong>The policy or criteria</strong> the plan named, if any.</li>
</ul>
<p>Write these down with the date. They shape everything else you do. <a href="/guides/how-to-read-a-denial-letter/">How to read a denial letter</a>.</p>

<h2>Original Medicare</h2>
<p>Medicare Part B covers diagnostic tests like CT scans and MRIs “when your provider orders them to find or treat a medical problem.” Medicare.gov says that in most cases, you don't need approval (prior authorization) for Original Medicare to cover your services or supplies.</p>
<p><strong>What you pay:</strong> after the Part B deductible, 20% of the Medicare-approved amount in a doctor's office or independent testing facility. At a hospital outpatient department, you also pay the hospital a copayment that may be more than 20% of the approved amount; in most cases, it can't be more than the Part A hospital stay deductible.</p>
<p><strong>Accreditation:</strong> Medicare only pays for these scans outside a hospital if the provider is accredited. If Medicare doesn't pay because the provider isn't accredited, the provider can't bill you for the test.</p>
<p><strong>The imaging “AUC” program is gone.</strong> Medicare had planned to require doctors to consult appropriate use criteria before ordering advanced imaging. CMS paused the program and rescinded its regulations effective January 1, 2024.</p>
<p>If the imaging center thinks Medicare won't pay, it may give you an <strong>Advance Beneficiary Notice (ABN)</strong>. If you want the scan and want to keep your right to appeal, choose the option that has the claim sent to Medicare. <a href="/guides/original-medicare-appeal/">How to appeal in Original Medicare</a>.</p>

<h2>Medicare Advantage</h2>
<p>Medicare Advantage plans often require prior authorization. In 2024, Medicare Advantage insurers got nearly 53 million prior authorization requests and denied 4.1 million (7.7%) in full or in part. Just 11.5% of denials were appealed, but 80.7% of appeals were partly or fully overturned.</p>
<p>Your rights:</p>
<ul>
<li>The plan must follow Original Medicare's national and local coverage rules. It can use its own criteria only when Medicare's aren't fully established, and they must be publicly accessible.</li>
<li>Once a plan approves a scan through prior authorization, it may not later deny coverage on the basis of lack of medical necessity, except in limited cases such as fraud.</li>
</ul>
<p><a href="/guides/medicare-advantage-appeal/">How to appeal in Medicare Advantage</a>.</p>

<h2>New prior authorization rules for 2026</h2>
<p>A CMS rule (CMS-0057-F) set new requirements, generally beginning January 1, 2026, for Medicare Advantage plans, Medicaid and CHIP (both fee-for-service and managed care), and Qualified Health Plans on the federal Marketplace. Exact compliance dates vary by type of plan.</p>
<ul>
<li><strong>A specific reason:</strong> these plans must give a specific reason when they deny a prior authorization request. A vague “not medically necessary” isn't the whole answer. Ask what was missing.</li>
<li><strong>Faster decisions:</strong> Medicare Advantage, Medicaid and CHIP must decide within <strong>72 hours</strong> for expedited (urgent) requests and <strong>7 calendar days</strong> for standard requests. This time limit doesn't apply to Marketplace plans under this rule.</li>
</ul>
<p>These rules don't apply to prescription drugs.</p>

<h2>Job-based plans</h2>
<p>A request for approval before a scan is a “pre-service claim” under federal claims rules for job-based plans. The plan must decide an urgent pre-service claim as soon as possible given your medical condition, and no later than 72 hours after it gets the claim. For a non-urgent pre-service claim, the deadline is generally 15 days, and an appeal of a denied pre-service claim is generally decided within 30 days. If the denial is based on medical judgment, the plan must consult a health care professional with appropriate training and experience in that field when it decides your appeal. You can also ask, free of charge, for the documents and other information relevant to your claim, including the guideline or criteria the plan relied on. <a href="/guides/employer-plan-appeal/">How to appeal a job-based plan</a>.</p>

<h2>Marketplace plans and Medicaid</h2>
<p>Marketplace plans must give you an internal appeal and, if they still say no, an independent external review. <a href="/guides/aca-marketplace-appeal/">How to appeal a Marketplace plan</a>. In Medicaid, the 2026 decision times above apply to both fee-for-service and managed care, and if a managed care plan upholds a denial, you can ask for a state fair hearing. <a href="/guides/medicaid-appeal/">How to appeal in Medicaid</a>.</p>

<h2>Emergencies</h2>
<p>Marketplace and most job-based plans can't require prior authorization for emergency services. If your scan was done in the emergency department and denied for missing approval, say so in your appeal. <a href="/guides/prior-authorization-denial/">More on emergency care and prior authorization</a>.</p>

<h2>How to get the scan approved</h2>
<ol>
<li><strong>Ask for the specific reason and the criteria.</strong> Plans often have a written policy for each type of scan. Get a copy.</li>
<li><strong>Ask your doctor's office to resubmit or appeal</strong> with the details the criteria ask for: your symptoms and how long you've had them, exam findings, treatments already tried (such as physical therapy or medication) and how they went, earlier imaging results, and any warning signs that make the scan urgent. <a href="/guides/letter-of-medical-necessity/">What the doctor's letter should include</a>.</li>
<li><strong>Ask about a peer-to-peer call.</strong> Your doctor can ask whether the plan offers a conversation with its reviewer.</li>
<li><strong>Ask for a fast decision if waiting could seriously harm your health.</strong> <a href="/guides/urgent-expedited-appeal/">How expedited appeals work</a>.</li>
<li><strong>Watch your deadline.</strong> <a href="/deadline/">Work out your appeal deadline</a>.</li>
<li><strong>If the plan says no again,</strong> ask for <a href="/guides/external-review/">independent external review</a>. <a href="/states/">Find your state's rules</a>.</li>
</ol>
<p>Before you schedule a scan the plan hasn't approved, ask the imaging center what you'd owe if the plan doesn't pay.</p>
<p>Want your doctor to talk to the plan's reviewer directly? See <a href="/guides/peer-to-peer-review/">how to request a peer-to-peer review</a>.</p>
""",
"faq": [
("Does Original Medicare need prior authorization for an MRI?",
 "In most cases, no. Medicare.gov says you usually don't need prior authorization for Original Medicare to cover services. Part B covers diagnostic tests like MRIs and CT scans when your provider orders them to find or treat a medical problem."),
("How long does a plan have to decide on a scan request?",
 "Under a CMS rule that generally began January 1, 2026, Medicare Advantage, Medicaid and CHIP must decide prior authorization requests within 72 hours for urgent requests and 7 calendar days for standard ones."),
("Are MRI denials worth appealing?",
 "Often. In Medicare Advantage in 2024, 80.7% of appealed prior authorization denials were partly or fully overturned, but only 11.5% of denials were appealed."),
],
"related": ['prior-authorization-denial', 'medicare-advantage-appeal', 'letter-of-medical-necessity'],
"sources": ['hcgov_preauth', 'medicare_dxtests', 'medicare_compare', 'cms_auc', 'medicare_protections', 'kff_ma', 'cfr_422101', 'cfr_422138', 'cms_0057', 'erisa_ecfr', 'hcgov_internal', 'cfr_438408_lii', 'cfr_149110'],
},
# ---------------------------------------------------------------------------
{
"slug": 'skilled-nursing-facility-denial',
"tags": ['reason:medical_necessity'],
"reviewed": ('2026-11-16', 'November 16, 2026'),
"title": 'Skilled Nursing Facility Stay Cut Short? How to Appeal in Medicare',
"h1": 'Skilled nursing facility stay cut short',
"desc": "Told Medicare will stop paying for your skilled nursing facility stay? The 3-day rule, the 100-day limit, the notices you should get, and how to ask for a fast appeal.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> If the skilled nursing facility (SNF) says your Medicare-covered stay is ending, you should get a <strong>Notice of Medicare Non-Coverage</strong> at least 2 days before covered care ends. Call the <strong>BFCC-QIO</strong> on that notice for a <strong>fast appeal</strong> no later than <strong>noon the day before</strong> the end date. An independent reviewer decides whether your care should continue. Coverage depends on your need for daily skilled care, not on whether you're still improving.</p>",
"body": """
<h2>What Medicare covers in a skilled nursing facility</h2>
<p>Medicare Part A covers a short-term stay in a skilled nursing facility when you need daily skilled care after a hospital stay. It isn't long-term custodial care: Medicare doesn't cover non-medical long-term care if it's the only kind of care you need.</p>
<p>To qualify in Original Medicare, Medicare.gov lists these conditions:</p>
<ul>
<li><strong>You have Part A</strong> and have days left in your benefit period to use.</li>
<li><strong>You had a qualifying inpatient hospital stay</strong> (see the 3-day rule below).</li>
<li><strong>You enter the SNF within a short time</strong> (generally 30 days) of leaving the hospital.</li>
<li><strong>Your doctor or other health care provider has decided you need daily skilled care</strong>, like intravenous fluids or medications, or physical therapy.</li>
<li><strong>The SNF is Medicare-certified.</strong></li>
</ul>
<p>“Daily” has a specific meaning. You need the skilled care every day, and as a practical matter it can only be given when you're an inpatient in a SNF. If you're there for skilled therapy only, Medicare treats it as daily care if the therapy is needed and provided 5 to 7 days a week.</p>

<h2>The 3-day rule and observation status</h2>
<p>Before Original Medicare covers a SNF stay, you generally need a medically necessary inpatient hospital stay of <strong>at least 3 days in a row</strong>. Count the day you were admitted as an inpatient, but not the day you were discharged.</p>
<p>Here's where many people get caught: time you spend in the hospital <strong>under observation or in the emergency room</strong> before you're admitted doesn't count toward the 3 days, even if you're there overnight. You can be in a hospital bed and still be an outpatient. If you aren't sure, ask the hospital each day whether you're an inpatient or an outpatient. <a href="/guides/hospital-discharge-appeal/">More on hospital status and discharge appeals</a>.</p>
<p>There are exceptions. You may not need the 3-day stay if your doctor participates in an Accountable Care Organization (ACO), and Medicare Advantage plans may also waive it.</p>

<h2>The 100-day limit and what you pay</h2>
<p>Part A covers up to <strong>100 days</strong> of SNF care in each benefit period, as long as you keep meeting the rules. In 2026, in Original Medicare:</p>
<ul>
<li><strong>Days 1–20:</strong> $0 each day, after you pay the Part A deductible ($1,736 in 2026).</li>
<li><strong>Days 21–100:</strong> $217 each day.</li>
<li><strong>Days 101 and beyond:</strong> you pay all costs.</li>
</ul>
<p>Some Medigap policies pay all or part of the coinsurance for days 21–100. If you're in a Medicare Advantage plan, you may be charged copayments during the first 20 days.</p>
<p>The 100 days are a maximum, not a promise. Coverage can end sooner if the facility or plan decides you no longer need daily skilled care. That's the decision you can appeal.</p>
<p><strong>Benefit periods:</strong> a benefit period begins the day you're admitted as an inpatient in a hospital or SNF. It ends when you haven't gotten any inpatient hospital care or skilled care in a SNF for 60 days in a row. There's no limit to the number of benefit periods, but you pay the Part A deductible each time a new one starts.</p>

<h2>“You've stopped improving” isn't the test</h2>
<p>Medicare.gov says you can qualify if you need skilled nursing care or therapy to <strong>improve or maintain</strong> your current condition, or to prevent or delay it from getting worse. Under the <strong>Jimmo v. Sebelius</strong> settlement, Medicare coverage of skilled care “does not turn on the presence or absence of a beneficiary's potential for improvement, but rather on the beneficiary's need for skilled care.” It applies to skilled nursing facility, home health and outpatient therapy settings.</p>
<p>If you're told coverage is ending because you've “plateaued” or “stopped making progress,” ask what skilled need the facility says you no longer have, and say so in your appeal.</p>

<h2>The notices you should get</h2>
<ul>
<li><strong>Notice of Medicare Non-Coverage (NOMNC):</strong> when Medicare coverage of your SNF stay is ending, you'll get this written notice from your provider. Medicare.gov says you should get it at least 2 days before covered services end. It tells you how to ask for a fast appeal (it may call it an “immediate” or “expedited” appeal).</li>
<li><strong>Detailed Explanation of Non-Coverage:</strong> if you ask for a fast appeal, the provider gives you this notice, which explains why your services are no longer reasonable and necessary or no longer covered.</li>
<li><strong>Skilled Nursing Facility Advance Beneficiary Notice of Non-coverage (SNF ABN):</strong> in Original Medicare, the SNF must give you this notice, or a SNF denial letter, before it can ask you to pay. It includes the date your Medicare coverage will end and you must start to pay.</li>
</ul>
<p>One gap to know about: the SNF isn't required to give you written notice when you've simply used up your benefit days and it's going to start charging you.</p>

<h2>How to ask for a fast appeal</h2>
<p>With a fast appeal, an independent reviewer called a <strong>Beneficiary and Family Centered Care Quality Improvement Organization (BFCC-QIO)</strong> decides whether your services should continue.</p>
<ol>
<li><strong>Find the QIO's phone number on your NOMNC.</strong></li>
<li><strong>Call no later than noon the day before the end date</strong> on the notice. Follow its instructions.</li>
<li><strong>Tell the QIO why you think care should continue.</strong> Ask your doctor to support you, and ask the facility for copies of your therapy and nursing notes.</li>
<li><strong>Expect a quick answer.</strong> The QIO generally decides by close of business the day after it gets the information it needs.</li>
</ol>
<p><strong>About costs:</strong> if the QIO agrees coverage should end, you won't be responsible for SNF services provided before the coverage end date. If you keep getting services after that date, you may have to pay for them.</p>
<p><strong>If you miss the deadline:</strong> you may still have appeal rights. If you have Original Medicare, call your BFCC-QIO anyway. If you're in a Medicare Advantage plan, you can ask your plan for a fast reconsideration, but services are only covered if the decision is in your favor. <a href="/guides/urgent-expedited-appeal/">More on fast appeals</a>.</p>

<h2>If you leave and need to go back</h2>
<p>If your break in SNF care lasts less than 30 days, you don't need a new 3-day hospital stay to qualify for more SNF care, but your current benefit period continues, so you can only use the SNF days you have left. If the break lasts at least 30 days but fewer than 60, Medicare won't cover more SNF care unless you meet all of the coverage requirements again. After a break of 60 days or more, your benefit period ends, and a new one can start if you qualify.</p>

<h2>Medicare Advantage</h2>
<p>Medicare Advantage plans must cover all the services Original Medicare covers and follow Medicare's coverage rules, but their costs and procedures differ. Depending on the plan, you may need to tell the plan you need SNF care before you're admitted, and you may have to pay more, or all, of your SNF care if you don't. Ask the plan about its rules before admission when you can. If a plan won't approve a SNF stay, appeal to the plan. <a href="/guides/medicare-advantage-appeal/">How to appeal in Medicare Advantage</a>.</p>

<h2>Other denials of a SNF stay</h2>
<p>For a denied SNF claim that shows up on your Medicare Summary Notice, use the regular Original Medicare appeal: ask for a redetermination within 120 days of receiving the notice. <a href="/guides/original-medicare-appeal/">How to appeal in Original Medicare</a>. <a href="/deadline/">Work out your deadline</a>.</p>

<h2>Checklist</h2>
<ol>
<li><strong>Read the notice the day you get it.</strong> Write down the end date and the QIO's number.</li>
<li><strong>Call the QIO by noon the day before the end date.</strong></li>
<li><strong>Ask for the Detailed Explanation of Non-Coverage</strong> and your records.</li>
<li><strong>Ask your doctor</strong> to explain what daily skilled care you still need and why. <a href="/guides/letter-of-medical-necessity/">What the doctor's letter should include</a>.</li>
<li><strong>Get free help.</strong> Your State Health Insurance Assistance Program (SHIP) offers free Medicare counseling. <a href="/states/">Find your state's contacts</a>.</li>
</ol>
""",
"faq": [
("How do I appeal when my skilled nursing facility stay is ending?",
 "Call the BFCC-QIO listed on your Notice of Medicare Non-Coverage no later than noon the day before the end date on the notice. The QIO generally decides by close of business the day after it gets the information it needs."),
("Does observation time count toward Medicare's 3-day rule?",
 "No. Time under observation or in the emergency room before you're formally admitted doesn't count toward the 3-day qualifying inpatient stay, even if you stayed overnight."),
("Can Medicare stop paying for a nursing facility stay because I'm not improving?",
 "Not for that reason alone. Under the Jimmo settlement, coverage depends on your need for skilled care, not on your potential to improve. Skilled care to maintain your condition or slow decline can be covered."),
("How much does a skilled nursing facility cost with Medicare in 2026?",
 "In Original Medicare, $0 a day for days 1–20 after the Part A deductible, $217 a day for days 21–100, and all costs after day 100 in a benefit period."),
],
"related": ['hospital-discharge-appeal', 'urgent-expedited-appeal', 'home-health-care-denial'],
"sources": ['medicare_snf', 'medicare_snf_pub', 'cms_2026_costs', 'medicare_fast', 'cms_jimmo', 'medicare_status', 'cfr_422101', 'cfr_405942', 'ship'],
},
# ---------------------------------------------------------------------------
{
"slug": 'hospital-discharge-appeal',
"tags": ['reason:medical_necessity'],
"reviewed": ('2026-11-16', 'November 16, 2026'),
"title": 'Medicare Hospital Discharge Appeal: How to Challenge Being Sent Home Too Soon',
"h1": 'Being discharged from the hospital too soon',
"desc": "Think you're being discharged from the hospital too soon? How Medicare's fast appeal to the QIO works, the deadline, what you pay while you wait, and observation status.",
"minutes": 7,
"short": "<p><strong>Short answer:</strong> If you have Medicare and think you're being discharged from the hospital too soon, call the <strong>BFCC-QIO</strong> listed on your <strong>Important Message from Medicare</strong> no later than the day you're scheduled to leave. If you ask on time, you can <strong>stay in the hospital</strong> while the QIO reviews your case, and you won't pay for that time except your usual coinsurance or deductibles. The QIO decides within one day of getting the information it needs.</p>",
"body": """
<h2>The notice that starts the clock</h2>
<p>Within 2 days of your admission as an inpatient, the hospital should give you a notice called <strong>“An Important Message from Medicare about Your Rights”</strong> (often called the IM).</p>
<p>You should also get it before you leave. If the hospital gave you the IM more than 2 days before your discharge day, it must give you a copy of your signed IM, or a new one, before you're discharged.</p>
<p>The IM explains your right to a fast appeal and lists the phone number of your <strong>Beneficiary and Family Centered Care Quality Improvement Organization (BFCC-QIO)</strong>. The QIO is an independent reviewer, not the hospital and not your plan. Keep the notice somewhere you can find it.</p>

<h2>How to ask for a fast appeal</h2>
<ol>
<li><strong>Find the QIO's number on your IM.</strong> If you can't find the notice, ask the nurse, case manager or social worker for another copy.</li>
<li><strong>Call no later than the day you're scheduled to be discharged.</strong> Follow the directions on the IM. Don't leave the hospital first.</li>
<li><strong>Explain why you think you're not ready.</strong> For example, your symptoms aren't controlled, you can't safely get around, or the care you'll need after discharge isn't arranged.</li>
<li><strong>Watch for the detailed notice.</strong> After the QIO tells the hospital (or your plan) about your appeal, the hospital gives you a <strong>Detailed Notice of Discharge</strong> by noon the next day. It explains why the hospital thinks you're ready to leave.</li>
<li><strong>Talk to your doctor.</strong> Ask whether they agree with the discharge and, if not, to tell the QIO.</li>
</ol>
<p>The QIO decides <strong>within one day</strong> of getting the information it needs.</p>

<h2>What you pay while you wait</h2>
<p>If you ask on time, you can stay in the hospital while you wait for the QIO's decision. You won't have to pay for your stay during that time, except for applicable coinsurance or deductibles.</p>
<p>If the QIO decides you're ready to go, you still won't be responsible for hospital charges (other than coinsurance or deductibles) through <strong>noon of the day after</strong> the QIO gives you its decision. After that, you may have to pay if you stay.</p>
<p><strong>If you miss the deadline,</strong> you can still ask, but you might be responsible for the cost of the hospital stay after the original day the hospital planned to discharge you.</p>
<p>For reference, in 2026 the Part A inpatient hospital deductible is $1,736 per benefit period. It covers your share of costs for the first 60 days of Medicare-covered inpatient hospital care in a benefit period.</p>

<h2>Are you an inpatient or under observation?</h2>
<p>These rights are for hospital <strong>inpatients</strong>. You're an inpatient starting when you're formally admitted with a doctor's order. Without that order, you're an outpatient, even if you spend the night in the hospital.</p>
<p><strong>Observation services</strong> are hospital outpatient services you get while your doctor decides whether to admit you or discharge you. If you're getting outpatient observation services for more than 24 hours, the hospital must give you a <strong>Medicare Outpatient Observation Notice (MOON)</strong>. Medicare.gov says an inpatient admission is generally appropriate when you're expected to need 2 or more midnights of medically necessary hospital care.</p>
<p>Your status matters for two reasons. It changes what you pay, because observation is billed as outpatient services under Part B instead of Part A. And observation time doesn't count toward the 3-day inpatient stay Original Medicare generally requires before it covers skilled nursing facility care. Each day you're in the hospital, you or a caregiver should ask whether you're an inpatient or an outpatient. <a href="/guides/skilled-nursing-facility-denial/">How the 3-day rule affects nursing facility coverage</a>.</p>

<h3>If you were admitted, then switched to observation</h3>
<p>If you were admitted as an inpatient and the hospital changed your status to outpatient receiving observation services, you can ask for a fast appeal while you're still in the hospital. Medicare.gov has a separate process for people who weren't able to appeal at the time. The window for filing new after-the-fact appeals (for inpatient admissions from January 1, 2009 through February 13, 2025) ended on January 2, 2026; later requests are denied unless you can show good cause for filing late. If this applies to you, start with Medicare.gov's page on appealing a change in status, or call 1-800-MEDICARE.</p>

<h2>Medicare Advantage</h2>
<p>If you're in a Medicare Advantage plan, you can ask for an appeal, but Medicare.gov says different rules apply. When a Medicare health plan member asks for a fast review, the BFCC-QIO notifies the plan and the hospital. Medicare.gov ties the hospital protections to an inpatient admission your plan authorized; if the plan never authorized the admission, you may need to appeal the plan's denial of coverage for it to pay. Read any notice the hospital or plan gives you and follow its instructions. <a href="/guides/medicare-advantage-appeal/">How to appeal in Medicare Advantage</a>.</p>

<h2>After you leave the hospital</h2>
<p>If you're going to a skilled nursing facility, or getting home health care, the same kind of fast appeal is available when that care is ending. You should get a <strong>Notice of Medicare Non-Coverage</strong> at least 2 days before covered services end; call the QIO on it no later than noon the day before the end date. <a href="/guides/skilled-nursing-facility-denial/">Skilled nursing facility stay cut short</a> · <a href="/guides/home-health-care-denial/">Home health care denied</a>.</p>
<p>If a hospital claim is later denied and shows up on your Medicare Summary Notice, use the regular appeal process. In Original Medicare, you ask for a redetermination within 120 days of receiving the notice. <a href="/guides/original-medicare-appeal/">How to appeal in Original Medicare</a>. <a href="/deadline/">Work out your deadline</a>.</p>

<h2>Checklist for the day of discharge</h2>
<ul>
<li>Do you have your Important Message from Medicare? Where's the QIO's number?</li>
<li>Have you called the QIO today, before leaving? Write down the date, time and who you spoke to.</li>
<li>Have you asked whether you're an inpatient or under observation?</li>
<li>Do you have the Detailed Notice of Discharge, and does its reason make sense to you?</li>
<li>Is the care you'll need after discharge (a nursing facility, home health, equipment, medications) actually arranged?</li>
<li>Need help? Your State Health Insurance Assistance Program (SHIP) offers free Medicare counseling. <a href="/states/">Find your state's contacts</a>.</li>
</ul>
""",
"faq": [
("How do I appeal a hospital discharge with Medicare?",
 "Call the BFCC-QIO listed on your Important Message from Medicare no later than the day you're scheduled to be discharged. If you ask on time, you can stay in the hospital while the QIO reviews your case."),
("Do I have to pay to stay in the hospital during a discharge appeal?",
 "If you ask on time, you won't pay for the stay while you wait, except for applicable coinsurance or deductibles. If the QIO decides you're ready to leave, you aren't responsible for charges (other than coinsurance or deductibles) through noon of the day after its decision."),
("How fast does the QIO decide a hospital discharge appeal?",
 "Within one day of getting the information it needs."),
("Does observation status count as being admitted?",
 "No. Observation services are outpatient services. You're an inpatient only once you're formally admitted with a doctor's order, even if you spend the night under observation."),
],
"related": ['skilled-nursing-facility-denial', 'urgent-expedited-appeal', 'original-medicare-appeal'],
"sources": ['medicare_fast', 'medicare_status', 'medicare_status_appeal', 'cms_alexander', 'cms_2026_costs', 'medicare_snf', 'cfr_405942', 'ship'],
},
# ---------------------------------------------------------------------------
{
"slug": 'durable-medical-equipment-denial',
"tags": ['reason:medical_necessity'],
"reviewed": ('2026-11-16', 'November 16, 2026'),
"title": 'Durable Medical Equipment Denied? Wheelchairs, CPAP and Glucose Monitors',
"h1": 'Durable medical equipment denied',
"desc": "Denied a wheelchair, CPAP, glucose monitor or other medical equipment? What Medicare requires, why DME claims get denied, and how to fix or appeal it.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> Medicare Part B covers durable medical equipment (DME) when it's <strong>medically necessary</strong>, your doctor or treating provider <strong>orders</strong> it for use in your home, and you get it from a supplier <strong>enrolled in Medicare</strong>. Most DME denials come down to a missing or incomplete order or records, a supplier that isn't enrolled, or a missing prior authorization. Find out which, ask your doctor and supplier to fix the paperwork, and appeal within <strong>120 days</strong> of your Medicare Summary Notice if needed.</p>",
"body": """
<h2>What counts as durable medical equipment</h2>
<p>Medicare defines DME as equipment that is durable (can withstand repeated use), used for a medical reason (typically only useful if you're sick or injured), used in your home, and expected to last at least 3 years. Examples Medicare lists include:</p>
<ul>
<li>Manual wheelchairs and power mobility devices (power wheelchairs or scooters needed for use inside the home)</li>
<li>Hospital beds and walkers</li>
<li>Sleep apnea and Continuous Positive Airway Pressure (CPAP) devices and accessories</li>
<li>Glucose monitors and supplies</li>
</ul>
<p>Medicare says its list doesn't include all covered DME, so an item not named above may still be covered.</p>

<h2>What Original Medicare requires</h2>
<ul>
<li><strong>Medical need.</strong> Anyone with Part B can get DME as long as the equipment is medically necessary.</li>
<li><strong>An order.</strong> Your doctor or treating provider must prescribe the type of equipment you need by filling out an order. Medicare may also require your doctor to provide more information documenting your medical need. If your needs or condition change, your doctor must complete a new, updated order.</li>
<li><strong>An enrolled supplier.</strong> Medicare only covers DME from a supplier enrolled in Medicare. If your supplier doesn't have a Medicare supplier number, Medicare won't pay your claim. You can find enrolled suppliers at Medicare.gov/medical-equipment-suppliers.</li>
</ul>
<p><strong>What you pay:</strong> generally 20% of the Medicare-approved amount after the Part B deductible. Ask whether the supplier accepts assignment, meaning it agrees to accept the Medicare-approved amount as full payment, so you'll pay less out of pocket.</p>

<h2>Why DME claims get denied</h2>
<p>Read your Medicare Summary Notice or denial letter for the reason. Common problems include:</p>
<ul>
<li><strong>The order or records don't show medical need.</strong> The fix is usually more documentation from your doctor, not a different diagnosis. Medicare stopped using Certificates of Medical Necessity and DME Information Forms for claims with dates of service on or after January 1, 2023, because the same information is already on the claim or in your medical record. Your records need to show the medical need.</li>
<li><strong>The supplier isn't enrolled in Medicare.</strong> Check before you order.</li>
<li><strong>Prior authorization wasn't approved.</strong> Some items need approval first (see below).</li>
<li><strong>The item doesn't fit Medicare's rules for that type of equipment</strong>, such as a power wheelchair needed only outside the home.</li>
</ul>
<p><a href="/guides/how-to-read-a-denial-letter/">How to read a denial letter</a>.</p>

<h2>Power wheelchairs and scooters</h2>
<p>Medicare has extra rules for power mobility:</p>
<ul>
<li>Before you get a power wheelchair or scooter, you must have a <strong>face-to-face exam</strong> with your doctor. The doctor then submits a written order telling Medicare why you need the device and that you're able to operate it.</li>
<li>Your doctor must state that you need it because of your medical condition. Medicare won't cover a power wheelchair or scooter that you only need and use <strong>outside the home</strong>.</li>
<li>Certain power wheelchairs require <strong>prior authorization</strong> before Medicare will pay. Medicare may deny the request if it doesn't get all the information it needs, or if it finds you don't medically require a power wheelchair. If Medicare needs more information, your supplier may resubmit the request. If a claim is denied because prior authorization wasn't approved, you can appeal the claim decision.</li>
</ul>
<p>CMS keeps a <strong>Required Prior Authorization List</strong> of DME and related items, which includes certain power mobility devices. Your supplier normally submits the request, so ask it whether your item is on the list and where the request stands.</p>

<h2>CPAP and glucose monitors</h2>
<p><strong>CPAP:</strong> Medicare may cover a 12-week trial of CPAP therapy if you've been diagnosed with obstructive sleep apnea. After the trial, Medicare may continue to cover CPAP therapy if you meet with your doctor or other provider in person and they document in your medical record that you meet certain conditions and the therapy is helping. If continued coverage is denied, ask your supplier and doctor what records are missing.</p>
<p><strong>Continuous glucose monitors:</strong> if you have diabetes, Medicare may cover a continuous glucose monitor and related supplies if your doctor confirms you take insulin or have a history of problems with low blood sugar, and that you (or a caregiver) have been trained to use the monitor. Ask your doctor to document this.</p>

<h2>Renting, buying and repairs</h2>
<ul>
<li>Medicare pays for most DME on a <strong>rental</strong> basis. It buys only inexpensive or routinely bought items, like canes, walkers and blood sugar monitors.</li>
<li>For items like wheelchairs and hospital beds, Medicare pays rent for <strong>13 months</strong> of continuous use; after the 13th month, the supplier must transfer ownership to you.</li>
<li>While equipment is rented, repairs and replacement parts are the supplier's responsibility. Once you own it, Medicare may cover repairs (80% of the approved amount, up to the cost of replacing the item), and may replace equipment that's lost, stolen, damaged beyond repair, or has reached its reasonable useful lifetime, generally 5 years from the date you start using it.</li>
</ul>

<h2>If the supplier says Medicare won't pay</h2>
<p>A supplier may give you an <strong>Advance Beneficiary Notice of Noncoverage (ABN)</strong> before you get an item it thinks Medicare won't cover. An ABN isn't an official Medicare denial. If you want the item and want to keep your right to appeal, choose the option that has the claim sent to Medicare.</p>

<h2>How to appeal in Original Medicare</h2>
<ol>
<li><strong>Find the denied item on your Medicare Summary Notice</strong> and note the reason.</li>
<li><strong>Call the supplier first.</strong> Ask what was missing. If it's a paperwork problem, the supplier and your doctor may be able to fix it.</li>
<li><strong>Get your doctor's support.</strong> Ask for an updated order and a letter explaining why you need the item at home, what you've tried, and what happens without it. <a href="/guides/letter-of-medical-necessity/">What the letter should include</a>.</li>
<li><strong>Ask for a redetermination within 120 days</strong> of receiving the notice. <a href="/deadline/">Work out your deadline</a> · <a href="/guides/original-medicare-appeal/">How to appeal in Original Medicare</a>.</li>
</ol>

<h2>Medicare Advantage and other plans</h2>
<p>Medicare Advantage plans must cover the same medically necessary categories of DME as Original Medicare, and must follow Medicare's coverage rules.If a plan denies coverage, you can appeal and get an independent review. <a href="/guides/medicare-advantage-appeal/">How to appeal in Medicare Advantage</a>.</p>
<p>Job-based, Marketplace and Medicaid plans set their own DME rules within federal and state law. Check your plan documents, get the reason in writing, and appeal. If the plan says no again, ask about <a href="/guides/external-review/">independent external review</a>. <a href="/states/">Find your state's contacts</a>.</p>
""",
"faq": [
("Why was my Medicare wheelchair or other equipment denied?",
 "Common reasons are an order or records that don't show medical need, a supplier that isn't enrolled in Medicare, a missing prior authorization, or an item that doesn't meet Medicare's rules for that equipment, such as a power wheelchair needed only outside the home."),
("How long do I have to appeal a Medicare DME denial?",
 "In Original Medicare, ask for a redetermination within 120 days of receiving your Medicare Summary Notice."),
("Does Medicare rent or buy medical equipment?",
 "Medicare pays for most DME on a rental basis. For items like wheelchairs and hospital beds, it rents for 13 months of continuous use, after which the supplier must transfer ownership to you."),
("Do Medicare Advantage plans have to cover DME?",
 "Yes. They must cover the same medically necessary categories of DME as Original Medicare, and if a plan denies coverage, you can appeal."),
],
"related": ['letter-of-medical-necessity', 'original-medicare-appeal', 'prior-authorization-denial'],
"sources": ['medicare_dme_pub', 'medicare_benefits_pub', 'medicare_wheelchairs_pub', 'cms_dmepos_pa', 'cms_cmn_end', 'medicare_protections', 'cfr_405942', 'medicare_appeals', 'cfr_422101', 'hcgov_internal', 'hcgov_external'],
},
{
"slug": 'ambulance-claim-denied',
"tags": ['reason:medical_necessity'],
"reviewed": ('2026-11-23', 'November 23, 2026'),
"title": 'Ambulance Claim Denied? Medicare Rules, Surprise Bills and How to Appeal',
"h1": 'Ambulance claim denied',
"desc": "Got a bill or denial for an ambulance ride? What Medicare covers, why ambulance claims get denied, what the No Surprises Act does and doesn't cover, and how to appeal.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> Medicare Part B covers an ambulance when traveling in any other vehicle <strong>could endanger your health</strong>, and only to the <strong>nearest appropriate</strong> facility. Non-emergency rides usually need a <strong>written order</strong> from your doctor. Most denials say the ride wasn't medically necessary or the paperwork was missing, so ask the ambulance company and your doctor to fix the records, and appeal within <strong>120 days</strong> of your Medicare Summary Notice. With private insurance, federal surprise-billing protections cover <strong>air</strong> ambulances but generally <strong>not ground</strong> ambulances, though some states have their own rules.</p>",
"body": """
<h2>What Medicare covers</h2>
<p>Medicare covers and helps pay for ambulance services only when other transportation could endanger your health. Medicare.gov gives examples of emergencies like being in shock, unconscious or bleeding heavily. The main rules:</p>
<ul>
<li><strong>Emergency ground ambulance.</strong> Part B covers ground ambulance transportation when traveling in any other vehicle could endanger your health.</li>
<li><strong>Nearest appropriate facility.</strong> Medicare will only cover ambulance services to the nearest appropriate medical facility. Under the federal rule, that's the nearest facility that can provide the level and type of care you need for your illness or injury. If you choose to go to a facility farther away, Medicare will only pay up to what it would cost to take you to the nearest appropriate facility.</li>
<li><strong>Air ambulance.</strong> Medicare may pay for emergency transport by airplane or helicopter if you need immediate and rapid transport that ground transportation can't provide.</li>
<li><strong>Non-emergency ambulance.</strong> In some cases Medicare may cover limited, medically necessary, non-emergency ambulance transportation if your doctor writes an order stating that you need it because of your medical condition.</li>
</ul>
<p><strong>What you pay:</strong> after you meet the Part B deductible, 20% of the Medicare-approved amount.</p>

<h2>Why ambulance claims get denied</h2>
<p>Look at your Medicare Summary Notice or denial letter for the reason. <a href="/guides/how-to-read-a-denial-letter/">How to read a denial letter</a>. Common problems:</p>
<ul>
<li><strong>"Not medically necessary."</strong> Medicare's rule covers ambulance transport when your medical condition is such that other means of transportation are contraindicated, meaning they could harm you. The ambulance crew's run report and your medical records need to show why a car, taxi or wheelchair van wasn't safe.</li>
<li><strong>Missing certification for a non-emergency ride.</strong> For many non-emergency trips, the ambulance company needs a signed statement from your doctor (a physician certification statement). For scheduled, repetitive trips, it must be dated no earlier than 60 days before the ride. If the doctor's statement can't be obtained, another professional who has personal knowledge of your condition and works for your doctor or the hospital or facility, such as a nurse practitioner, nurse, social worker, case manager or discharge planner, can sign instead.</li>
<li><strong>Not "bed-confined" when that was the reason given.</strong> Medicare defines bed-confined as being unable to get up from bed without help, unable to walk, and unable to sit in a chair or wheelchair. All three must apply. Being bed-confined is one factor Medicare considers, but it isn't the only way to qualify.</li>
<li><strong>Taken somewhere other than the nearest appropriate facility.</strong></li>
<li><strong>Missing prior authorization for repeat trips</strong> (see below).</li>
</ul>

<h2>Scheduled non-emergency rides, like dialysis</h2>
<p>If you need a scheduled, non-emergency ambulance often, prior authorization may apply. Medicare.gov says this covers trips <strong>3 or more round trips in a 10-day period</strong>, or <strong>at least once a week for 3 weeks or more</strong>, with any ambulance company nationwide. Its example is someone with end-stage renal disease going between home and a dialysis facility.</p>
<ul>
<li>Either you or your ambulance company may request prior authorization. CMS says the ambulance company can bill the first three round trips without it.</li>
<li>If the request is denied and you keep using the service, Medicare will deny the claim and the ambulance company may bill you for all charges.</li>
<li>If you don't qualify, CMS points to other options: you may be eligible for transportation under Medicaid or PACE (Programs of All-inclusive Care for the Elderly). The Eldercare Locator (1-800-677-1116) and your <a href="https://www.shiphelp.org/">State Health Insurance Assistance Program</a> can help you find local rides.</li>
</ul>

<h2>If the ambulance company gives you an ABN</h2>
<p>For a non-emergency ride, if the ambulance company believes Medicare may not pay, it must give you an <strong>Advance Beneficiary Notice of Noncoverage (ABN)</strong> to be able to charge you. An ABN isn't an official Medicare denial. If you want the ride and want to keep your right to appeal, choose the option that has the claim sent to Medicare. If you pick the option where no claim is sent, you can't appeal.</p>

<h2>How to appeal in Original Medicare</h2>
<p>You must actually get the service, and a claim must be sent to Medicare, before you can appeal. Then:</p>
<ol>
<li><strong>Find the ambulance claim on your Medicare Summary Notice</strong> and note the reason it was denied.</li>
<li><strong>Call the ambulance company.</strong> Ask what was missing. If the claim lacked a certification statement or a clear description of your condition, the company may be able to fix it.</li>
<li><strong>Get your records.</strong> Ask the ambulance company for the trip (run) report, and ask your doctor or the hospital for records from that day.</li>
<li><strong>Ask your doctor for a short letter</strong> explaining why other transportation would have endangered your health, and, for a non-emergency ride, why you needed an ambulance. <a href="/guides/letter-of-medical-necessity/">What a letter of medical necessity should include</a>.</li>
<li><strong>Ask for a redetermination within 120 days</strong> of receiving the notice. <a href="/deadline/">Work out your deadline</a> · <a href="/guides/original-medicare-appeal/">How to appeal in Original Medicare</a>.</li>
</ol>
<p>If you have a Medicare Advantage plan and it denies an ambulance claim, you can ask the plan to reconsider. <a href="/guides/medicare-advantage-appeal/">How to appeal in Medicare Advantage</a>.</p>

<h2>Private insurance: surprise ambulance bills</h2>
<p>The federal No Surprises Act protects you, in most cases, from unexpected out-of-network bills for emergency room care, certain non-emergency care at in-network facilities, and <strong>air ambulance</strong> services.</p>
<p><strong>Ground ambulances are different.</strong> CMS says ground ambulance services generally aren't covered by the No Surprises Act's billing protections, unless a state law has different rules, and they're still allowed to charge out-of-network rates. A KFF analysis published in 2021 found that half of emergency ground ambulance rides result in an out-of-network charge for people with private insurance.</p>
<p>A federal advisory committee on ground ambulance billing, created by the No Surprises Act, issued recommendations in 2024. It recommended prohibiting balance billing for out-of-network ground ambulance rides and noted that several states have already acted. Those are recommendations, not federal law. Check with your <a href="/states/">state insurance department</a> to see whether your state limits ground ambulance bills.</p>

<h2>What to do with a private-plan denial or bill</h2>
<ol>
<li><strong>Read the explanation of benefits.</strong> Is it a denial (the plan won't pay at all), or a balance bill (the plan paid and the ambulance company is billing you the rest)?</li>
<li><strong>For emergencies, cite the emergency rules.</strong> For emergency services, plans covered by federal rules can't require prior authorization and can't charge you higher cost sharing (copays or coinsurance) for out-of-network emergency care than for in-network care. If the plan treated your emergency ride as non-emergency, appeal and include records showing it was an emergency.</li>
<li><strong>Appeal within 180 days.</strong> HealthCare.gov says you must file an internal appeal within 180 days of receiving the denial notice. <a href="/guides/how-to-appeal-a-health-insurance-denial/">How to appeal a health insurance denial</a>.</li>
<li><strong>Ask for external review</strong> if the plan says no again and the denial involves medical judgment. <a href="/guides/external-review/">How external review works</a>.</li>
<li><strong>Got a surprise air ambulance bill?</strong> Our <a href="/guides/out-of-network-denial/">out-of-network guide</a> explains the No Surprises Act and how to report a bill.</li>
</ol>

<h2>Medicaid</h2>
<p>State Medicaid programs must make sure enrollees have necessary transportation to and from providers. CMS says this covers both emergency transportation and non-emergency medical transportation (NEMT). Each state runs its own program, so call your Medicaid plan or state agency to ask how to schedule rides. If your Medicaid plan denies a ride or claim, you can appeal. <a href="/guides/medicaid-appeal/">How to appeal a Medicaid denial</a>.</p>
""",
"faq": [
("Why did Medicare deny my ambulance ride?",
 "Common reasons are that the records don't show other transportation would have endangered your health, a non-emergency ride had no doctor's order or certification, you were taken somewhere other than the nearest appropriate facility, or repeat scheduled rides lacked prior authorization."),
("How long do I have to appeal a Medicare ambulance denial?",
 "In Original Medicare, ask for a redetermination within 120 days of receiving your Medicare Summary Notice."),
("Does the No Surprises Act cover ambulance bills?",
 "It covers air ambulance services. CMS says ground ambulance services generally aren't covered by its billing protections unless a state law has different rules."),
("Does Medicare cover ambulance rides to dialysis?",
 "Medicare may cover medically necessary non-emergency ambulance rides with a written order from your doctor. If you need rides often, such as 3 or more round trips in 10 days, prior authorization may apply."),
],
"related": ['out-of-network-denial', 'original-medicare-appeal', 'letter-of-medical-necessity'],
"sources": ['medicare_ambulance', 'medicare_ambulance_pub', 'cfr_41040', 'cms_rsnat', 'medicare_protections', 'cfr_405942', 'cms_redet', 'medicare_appeals', 'cms_partc', 'nsa', 'cms_gapb_report', 'kff_ground_amb', 'cfr_149110', 'hcgov_emergency', 'hcgov_internal', 'hcgov_external', 'medicaid_transport', 'cms_smd23006'],
},
{
"slug": 'genetic-testing-denied',
"tags": ['reason:medical_necessity'],
"reviewed": ('2026-11-23', 'November 23, 2026'),
"title": 'Genetic Testing Denied by Insurance? Coverage Rules and How to Appeal',
"h1": 'Genetic testing denied',
"desc": "Insurance denied a genetic test? When ACA plans must cover BRCA counseling and testing, what Medicare covers, what GINA does and doesn't do, and how to appeal.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> Coverage for genetic tests depends on <strong>why</strong> the test is being done. Most private plans must cover BRCA genetic counseling and, if indicated, testing for women at higher risk with <strong>no cost sharing</strong> in network. Medicare generally covers a genetic test only when your <strong>treating doctor</strong> orders it to diagnose or manage a medical problem, not as screening. If you're denied, ask what the plan's policy requires, have your doctor document how the result will change your care, and appeal.</p>",
"body": """
<h2>Why genetic tests get denied</h2>
<p>The National Human Genome Research Institute notes that insurers may find it hard to evaluate what type of genetic test was performed, whether it was appropriate, and whether it is scientifically valid. Denials often come down to one of these:</p>
<ul>
<li><strong>Screening vs. diagnosis.</strong> The plan sees the test as screening someone without symptoms or a qualifying risk, not testing to diagnose or treat.</li>
<li><strong>Criteria not met.</strong> The plan's policy covers the test only for people with a certain personal or family history, and the records sent don't show it.</li>
<li><strong>No genetic counseling first.</strong> For BRCA testing, the USPSTF recommends testing, if indicated, after genetic counseling, and one Medicare contractor's policy requires independent counseling before multigene panel tests.</li>
<li><strong>Prior authorization</strong> wasn't requested or was denied. <a href="/guides/prior-authorization-denial/">What to do about a prior authorization denial</a>.</li>
<li><strong>"Experimental" or "investigational."</strong> The plan says the test isn't proven for your situation. <a href="/guides/experimental-investigational-denial/">How to appeal an experimental denial</a>.</li>
</ul>
<p>Your denial letter should say which reason applies. <a href="/guides/how-to-read-a-denial-letter/">How to read a denial letter</a>.</p>

<h2>BRCA counseling and testing under the ACA</h2>
<p>The U.S. Preventive Services Task Force (USPSTF) recommends that primary care clinicians assess women with a personal or family history of breast, ovarian, tubal or peritoneal cancer, or an ancestry linked to BRCA1/2 gene mutations, with a brief familial risk assessment tool. Women with a positive result <strong>should receive genetic counseling and, if indicated after counseling, genetic testing</strong> (grade B, 2019; the Task Force is updating this recommendation).</p>
<ul>
<li>HealthCare.gov lists BRCA genetic test counseling for women at higher risk among the preventive services Marketplace plans and many other plans must cover without a copayment or coinsurance. These services are generally covered at no cost when you use an in-network provider.</li>
<li>KFF says this BRCA screening is required to be covered by insurance plans without cost sharing.</li>
<li>In June 2025 the Supreme Court upheld the ACA's preventive services requirement in <em>Kennedy v. Braidwood</em>. KFF says these services continue to be available without cost sharing to most people with private coverage.</li>
<li><strong>Exceptions:</strong> grandfathered plans (for example, an individual policy bought on or before March 23, 2010) may not include some ACA protections, including free preventive care.</li>
</ul>
<p>The USPSTF recommends <strong>against</strong> routine risk assessment, counseling or testing for women whose personal or family history or ancestry isn't linked to harmful BRCA1/2 mutations. So if you were billed or denied, the question is usually whether your records show the risk factors.</p>
<p><strong>If you were charged a copay or denied:</strong> ask the plan to reprocess the claim as a preventive service, and make sure your doctor's records note the family history or risk assessment result. If it still says no, appeal.</p>

<h2>Medicare and genetic tests</h2>
<ul>
<li><strong>Diagnostic tests.</strong> Part B covers medically necessary diagnostic laboratory tests when your provider orders them, and you usually pay nothing for covered lab tests.</li>
<li><strong>Your treating doctor must order it.</strong> Under the federal rule, a diagnostic test must be ordered by the doctor treating you for a specific medical problem who uses the results to manage that problem. Tests not ordered by your treating doctor are not considered reasonable and necessary.</li>
<li><strong>Screening is generally excluded.</strong> Medicare excludes exams done for a purpose other than treating or diagnosing a specific illness, symptom, complaint or injury, apart from screenings the law specifically lists. KFF notes BRCA genetic testing isn't required to be covered nationally under Medicare, but may be covered in some regions under local coverage determinations.</li>
<li><strong>Tumor and inherited cancer testing.</strong> Medicare's national policy on next-generation sequencing (NCD 90.2) covers tumor testing for people with recurrent, relapsed, refractory, metastatic, or advanced stage III or IV cancer when ordered by a treating physician and other requirements are met. It also covers inherited (germline) testing for people with ovarian or breast cancer who have a clinical indication and a risk factor for hereditary breast or ovarian cancer.</li>
<li><strong>Regional rules.</strong> Medicare contractors issue local policies. For example, one contractor's BRCA policy (L36499) says testing people who don't have the disease, including family members, isn't covered. Ask the lab or your doctor which policy applies to you.</li>
</ul>
<p>If a lab thinks Medicare won't pay, it may give you an <strong>Advance Beneficiary Notice (ABN)</strong>. An ABN isn't an official denial. If you want the test and want to keep your right to appeal, choose the option that has the claim sent to Medicare.</p>

<h2>Medicaid</h2>
<p>KFF says women in Medicaid expansion programs are entitled to the same screening and preventive services, including BRCA counseling and testing, as women with private insurance. In traditional Medicaid, the scope of coverage is set by each state. For children and young people under 21, Medicaid's EPSDT benefit requires states to provide follow-up diagnostic testing and evaluation, including services the state doesn't otherwise cover for adults. <a href="/guides/medicaid-appeal/">How to appeal a Medicaid denial</a>.</p>

<h2>What GINA does and doesn't do</h2>
<p>The Genetic Information Nondiscrimination Act (GINA) is about discrimination, not coverage of tests. Under GINA, health insurers may not use genetic information to decide whether you're eligible for insurance or to set premiums, and may not request or require you or your family members to have genetic testing. GINA's health insurance protections don't cover long-term care, life or disability insurance.</p>

<h2>How to appeal a genetic testing denial</h2>
<ol>
<li><strong>Get the plan's policy.</strong> Ask for the specific medical policy or criteria the plan used, so you can answer each point.</li>
<li><strong>Have your doctor connect the test to your care.</strong> A letter should explain your symptoms, diagnosis or family history, which test is being ordered, and how the result will change treatment, surgery, monitoring or medication. <a href="/guides/letter-of-medical-necessity/">What the letter should include</a>.</li>
<li><strong>Include a genetic counseling note</strong> if you had counseling, and the family history it documented.</li>
<li><strong>Check for coding problems.</strong> If the plan denied it as screening when it was diagnostic, ask the lab and doctor whether the claim was coded correctly. <a href="/guides/billing-coding-error-denial/">Fixing a coding or billing error</a>.</li>
<li><strong>Appeal on time.</strong> Private plans: file within 180 days of the denial notice. Original Medicare: ask for a redetermination within 120 days of your Medicare Summary Notice. <a href="/deadline/">Find your deadline</a>.</li>
<li><strong>Ask for external review</strong> if a private plan says no again. Denials involving medical judgment, or a finding that a test is experimental or investigational, can go to an independent reviewer. <a href="/guides/external-review/">How external review works</a> · <a href="/states/">Your state's contacts</a>.</li>
</ol>
<p>Before a test, it's worth calling your plan to ask whether it's covered and whether it needs prior approval. If it's for active cancer treatment and waiting could harm you, ask for an <a href="/guides/urgent-expedited-appeal/">expedited decision</a>.</p>
""",
"faq": [
("Does insurance have to cover BRCA genetic testing?",
 "Most private plans must cover BRCA genetic counseling, and testing if indicated after counseling, for women at higher risk, with no cost sharing in network. Grandfathered plans may be an exception."),
("Does Medicare cover genetic testing?",
 "Medicare generally covers a genetic test when your treating doctor orders it to diagnose or manage a medical problem and Medicare's coverage rules are met. Screening people without symptoms is generally excluded."),
("Does GINA require insurance to pay for genetic tests?",
 "No. GINA bars health insurers from using genetic information for eligibility or premiums and from requiring genetic testing. It's about discrimination, not coverage."),
("How long do I have to appeal a genetic testing denial?",
 "For most private plans, 180 days from the denial notice. In Original Medicare, 120 days from your Medicare Summary Notice."),
],
"related": ['not-medically-necessary-denial', 'experimental-investigational-denial', 'letter-of-medical-necessity'],
"sources": ['nhgri_coverage', 'uspstf_brca', 'hcgov_prev_women', 'hcgov_preventive', 'kff_brca', 'kff_braidwood', 'hcgov_grandfathered', 'medicare_labtests', 'cfr_41032', 'cfr_41115', 'cms_ncd902', 'cms_lcd36499', 'medicare_protections', 'epsdt_guide', 'nhgri_gina', 'hcgov_internal', 'hcgov_external', 'cfr_405942', 'cms_redet'],
},
{
"slug": 'fertility-treatment-denied',
"tags": ['reason:not_covered'],
"reviewed": ('2026-11-23', 'November 23, 2026'),
"title": 'Fertility Treatment or IVF Denied by Insurance? Your Options',
"h1": 'Fertility treatment denied',
"desc": "Insurance denied IVF or fertility treatment? Why there's no federal coverage requirement, how state laws and self-funded plans differ, and how to appeal.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> There is <strong>no federal requirement</strong> for insurance to cover fertility treatment, so coverage depends on your plan and your state. Some states require certain plans to cover infertility care or IVF, but those laws <strong>don't apply to self-funded employer plans</strong>. Start by finding out whether the plan says the treatment isn't covered at all or that you didn't meet its criteria. Criteria denials, such as the plan's definition of infertility, a prior authorization or medical necessity, are often the ones you can challenge with your medical records.</p>",
"body": """
<h2>Why coverage varies so much</h2>
<ul>
<li><strong>No federal mandate.</strong> KFF says there is currently no federal requirement for insurance coverage of fertility services. Congress would need to pass a new law to require or subsidize fertility and IVF coverage.</li>
<li><strong>Not one of the ten essential health benefit categories.</strong> Marketplace plans must cover ten broad categories of essential health benefits, and infertility treatment isn't one of them. But the specific services within those categories can vary based on your state's requirements. Some states have added infertility care to their benchmark. For example, CMS reported in 2024 that the District of Columbia expanded its benchmark to cover infertility treatment, including IVF and standard fertility preservation.</li>
<li><strong>State laws.</strong> Some states require certain insurers to cover infertility treatment. KFF tracks these laws and notes they vary considerably: some apply only to certain kinds of policies, some name specific treatments such as IVF that must or must not be covered, and some only require insurers to <em>offer</em> coverage rather than include it.</li>
<li><strong>Employer choice.</strong> Many employers offer fertility benefits even where no law requires it. KFF reports that about one in four (27%) employers with 200 or more workers offers IVF coverage, and about half (53%) of those with at least 5,000 workers.</li>
</ul>

<h2>Examples of state rules</h2>
<ul>
<li><strong>California:</strong> large group health plans issued, amended or renewed on or after January 1, 2026 must cover the diagnosis and treatment of infertility and fertility services, including IVF. Small group plans must offer this coverage. Religious employers are excluded.</li>
<li><strong>New York:</strong> large group policies (more than 100 employees) must cover three cycles of IVF. Age restrictions aren't permitted for infertility, IVF and fertility preservation coverage.</li>
<li><strong>Texas:</strong> KFF lists Texas as a mandate to offer IVF coverage, with required coverage of fertility preservation for cancer-related (iatrogenic) infertility.</li>
</ul>
<p>Rules change, and each state's law has its own limits. Check KFF's state table and your <a href="/states/">state insurance department</a>.</p>

<h2>Self-funded employer plans</h2>
<p>State laws don't apply to self-funded employer plans, and KFF says most people with employer coverage are in self-insured plans. New York's insurance regulator puts it plainly: its protections don't apply if your employer self-funds the coverage. Your Summary Plan Description should say whether the plan is self-funded, or you can ask HR. If it is, the plan's own terms decide what's covered. <a href="/guides/employer-plan-appeal/">How to appeal a job-based plan denial</a>.</p>
<p>In October 2025, the federal agencies issued guidance explaining how employers can offer fertility benefits as a separate "excepted benefit" alongside their health plan. KFF notes there is no mandate for employers to offer these benefits.</p>

<h2>Medicaid and Medicare</h2>
<p>KFF says Medicaid rarely covers fertility services, and IVF is typically never covered by Medicaid or Medicare. Some state Medicaid programs cover limited services. For example, KFF lists New York Medicaid as covering infertility office visits, some diagnostic tests and fertility drugs. Medicare's benefit manual says reasonable and necessary services associated with treatment for infertility are covered under Medicare, though KFF notes IVF typically isn't.</p>

<h2>Questions to ask before you start treatment</h2>
<p>A call before treatment can prevent a denial later. Ask your plan, and write down who you spoke to and when:</p>
<ul>
<li>Is my plan fully insured or self-funded, and which state is it issued in?</li>
<li>Which fertility services are covered: testing, medications, insemination, IVF, fertility preservation?</li>
<li>How does the plan define infertility, and what records do you need to see?</li>
<li>Which services need prior authorization, and who submits the request?</li>
<li>Are there cycle limits, dollar limits or a lifetime maximum, and how much have I used?</li>
<li>Do I need to use specific clinics or pharmacies?</li>
</ul>

<h2>Two kinds of denials</h2>
<p><strong>1. "Not a covered benefit."</strong> The plan excludes the treatment. You can still appeal, but you'll need to show the plan documents or a state law actually require coverage, for example that your plan is fully insured in a state with a mandate, or that the treatment falls under a benefit the plan does cover. <a href="/guides/not-covered-denial/">How to answer a "not covered" denial</a>.</p>
<p><strong>2. "You don't meet our criteria."</strong> The plan covers fertility care but says you don't qualify yet. Common reasons:</p>
<ul>
<li><strong>The definition of infertility.</strong> New York, for example, defines infertility as failing to establish a clinical pregnancy after 12 months of regular, unprotected intercourse, or after 6 months for a woman 35 or older. Your plan's definition may differ, so check it, and make sure your records show the dates.</li>
<li><strong>Prior authorization.</strong> In New York, for example, insurers may require preauthorization for infertility services, IVF and fertility preservation. <a href="/guides/prior-authorization-denial/">What to do about a prior authorization denial</a>.</li>
<li><strong>Cycle or dollar limits.</strong> Plans may cap coverage. New York allows insurers to limit IVF coverage to three cycles. Ask how many cycles or how much of a lifetime maximum the plan has counted, and whether it counted correctly.</li>
<li><strong>Medical necessity</strong> for a specific drug, procedure or number of embryos. <a href="/guides/not-medically-necessary-denial/">How to appeal a medical necessity denial</a>.</li>
</ul>

<h2>How to appeal</h2>
<ol>
<li><strong>Get the reason in writing</strong> and the exact plan language or clinical criteria used. <a href="/guides/how-to-read-a-denial-letter/">How to read a denial letter</a>.</li>
<li><strong>Find out what kind of plan you have:</strong> fully insured or self-funded, and which state it's issued in. This tells you whether a state mandate applies.</li>
<li><strong>Ask your fertility doctor for a letter</strong> that matches the plan's criteria point by point: diagnosis, how long you've been trying, tests done, treatments already tried, and why the requested treatment is the next appropriate step. <a href="/guides/letter-of-medical-necessity/">What the letter should include</a>.</li>
<li><strong>File the internal appeal within 180 days</strong> of the denial notice. For a treatment you haven't had yet, the plan must generally decide within 30 days. <a href="/deadline/">Work out your deadline</a> · <a href="/guides/how-to-appeal-a-health-insurance-denial/">How to appeal step by step</a>.</li>
<li><strong>Ask for external review</strong> if the plan says no again. Denials that involve medical judgment, or a finding that a treatment is experimental or investigational, can go to an independent reviewer, generally within 4 months of the final denial. The plan is required by law to accept the reviewer's decision. <a href="/guides/external-review/">How external review works</a>.</li>
<li><strong>Contact your state insurance department</strong> if you think a fully insured plan isn't following your state's law. <a href="/states/">Find your state's contacts</a>.</li>
</ol>
<p>If you're facing cancer treatment that could affect fertility, timing matters. Ask whether your plan or state covers fertility preservation, and ask for a fast decision if waiting would close the window. <a href="/guides/urgent-expedited-appeal/">How to ask for an urgent appeal</a>.</p>
""",
"faq": [
("Does insurance have to cover IVF?",
 "There is no federal requirement. Some states require certain plans to cover infertility treatment or IVF, but those laws don't apply to self-funded employer plans."),
("Do state fertility mandates apply to my employer plan?",
 "Only if the plan is fully insured. State laws don't apply to self-funded employer plans, which cover most people with job-based coverage."),
("Can I appeal a fertility treatment denial?",
 "Yes. You can file an internal appeal within 180 days of the denial. If the denial involves medical judgment, you can then ask for an independent external review."),
("Does Medicaid cover IVF?",
 "KFF says Medicaid rarely covers fertility services and IVF is typically never covered by Medicaid or Medicare. Some states cover limited services such as diagnostic tests."),
],
"related": ['not-covered-denial', 'employer-plan-appeal', 'external-review'],
"sources": ['kff_fertility', 'kff_ivf_2025', 'hcgov_ehb', 'cms_roundup_20241018', 'kff_infertility_states', 'dmhc_sb729', 'nydfs_infertility', 'dol_faq72', 'cms_bp15', 'hcgov_internal', 'hcgov_external'],
},
# ---------------------------------------------------------------------------
{
"slug": 'bariatric-surgery-denied',
"tags": ['reason:medical_necessity'],
"reviewed": ('2026-11-30', 'November 30, 2026'),
"title": 'Bariatric Surgery Denied by Insurance? How to Appeal',
"h1": 'Bariatric (weight-loss) surgery denied',
"desc": "Insurance denied gastric bypass, sleeve or other weight-loss surgery? Medicare's criteria, why private plan coverage depends on your state, and how to appeal.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> First find out whether your plan <strong>excludes</strong> weight-loss surgery or says you <strong>didn't meet its criteria</strong>. Medicare covers some bariatric procedures for people with a BMI of 35 or higher, at least one obesity-related health condition, and a history of medical treatment for obesity that didn't work. Private plan coverage varies by state and by plan. Criteria denials can sometimes be addressed with records, and denials based on medical judgment can usually go to an <strong>independent external review</strong>.</p>",
"body": """
<h2>Two kinds of bariatric surgery denials</h2>
<ul>
<li><strong>Excluded benefit.</strong> The plan doesn't cover surgery for obesity at all. An appeal has to show the exclusion doesn't apply, for example that a state law requires your plan to cover it, or that the plan's own documents cover it. <a href="/guides/not-covered-denial/">How to answer a "not covered" denial</a>.</li>
<li><strong>Criteria not met.</strong> The plan covers bariatric surgery but says you don't qualify yet, or that the procedure isn't medically necessary for you. Records of your BMI history, related conditions and past treatment can matter here. <a href="/guides/not-medically-necessary-denial/">How to appeal a medical necessity denial</a>.</li>
</ul>
<p>The denial letter should tell you which one it is. If it doesn't, call and ask: "Is this surgery excluded under my plan, or did I not meet the criteria? Please send me the criteria you used." Job-based plans must give you, free on request, reasonable access to the documents relevant to your claim. <a href="/guides/how-to-read-a-denial-letter/">How to read a denial letter</a>.</p>

<h2>Medicare's rules</h2>
<p>Medicare Part B covers some bariatric surgical procedures, like gastric bypass and laparoscopic banding surgery, if you meet certain conditions related to morbid obesity. Those conditions are set out in a national coverage rule, NCD 100.1. You must:</p>
<ul>
<li>Have a <strong>body-mass index (BMI) of 35 or higher</strong>,</li>
<li>Have <strong>at least one co-morbidity</strong> related to obesity (CMS has determined that type 2 diabetes counts), and</li>
<li>Have been <strong>previously unsuccessful with medical treatment</strong> for obesity.</li>
</ul>
<p>Procedures covered nationally under those criteria are open and laparoscopic Roux-en-Y gastric bypass, open and laparoscopic biliopancreatic diversion with duodenal switch, and laparoscopic adjustable gastric banding. For stand-alone <strong>laparoscopic sleeve gastrectomy</strong>, Medicare's regional contractors decide coverage in their own areas, using the same three criteria. Some procedures are non-covered nationally, and CMS states that treatments for obesity alone remain non-covered. Facilities no longer have to be certified for Medicare to pay.</p>
<p>Medicare.gov notes that it's hard to predict surgery costs in advance. You'll pay the Part A deductible if you're admitted, the Part B deductible, and possibly copayments. Medicare doesn't cover your travel to a bariatric surgery center.</p>
<p><strong>Medicare Advantage</strong> plans must cover the services Original Medicare covers and follow Medicare's national coverage determinations. If your Advantage plan denies surgery you meet the NCD criteria for, say so in your appeal and quote the criteria. <a href="/guides/medicare-advantage-appeal/">How to appeal a Medicare Advantage denial</a>. In Original Medicare, file your appeal by the date on your Medicare Summary Notice. <a href="/guides/original-medicare-appeal/">How Original Medicare appeals work</a>.</p>

<h2>Marketplace and individual plans: it depends on your state</h2>
<p>Essential health benefits for Marketplace and other individual and small-group plans are defined by each state's <strong>benchmark plan</strong>, and states can choose new benchmarks. Bariatric surgery is covered in some states' benchmarks and not in others. CMS's published summaries for 2025 to 2027 show, for example:</p>
<ul>
<li><strong>Arizona:</strong> covered, for patients with a BMI of 35 or higher who are 18 or older or have reached full expected skeletal growth. Some procedures are excluded.</li>
<li><strong>California:</strong> covered.</li>
<li><strong>Utah:</strong> not covered. The benchmark excludes obesity surgery "such as gastric bypass, lap-band surgery."</li>
</ul>
<p>You can look up your state's benchmark summary on CMS's EHB page. Your own plan's Summary of Benefits and Coverage and policy are what control your claim.</p>

<h2>Job-based plans and state mandates</h2>
<p>Some states require certain insurance policies to cover obesity surgery. Maryland, for example, lists a mandate for large group and grandfathered plans to cover surgical treatment for morbid obesity that the National Institutes of Health recognizes as effective and that is consistent with NIH guidelines, to the same extent as other medically necessary surgery.</p>
<p>State mandates generally don't reach <strong>self-insured employer plans</strong>. KFF explains that most state insurance laws, including benefit mandates, don't apply to self-insured ERISA plans. Ask HR or your plan administrator whether your plan is self-funded. If it is, the plan's own terms decide coverage. <a href="/guides/employer-plan-appeal/">How to appeal a job-based plan denial</a>.</p>

<h2>Medicaid</h2>
<p>States decide what services Medicaid covers for adults, so coverage of bariatric surgery depends on your state's program. Ask your Medicaid plan for its criteria in writing. If you're denied, you have the right to appeal and then ask for a state fair hearing. <a href="/guides/medicaid-appeal/">How to appeal a Medicaid denial</a>.</p>

<h2>How to appeal</h2>
<ol>
<li><strong>Get the denial reason and the criteria in writing.</strong> Ask for the exact plan provision or medical policy, and the clinical criteria the reviewer used.</li>
<li><strong>Compare your records to each criterion.</strong> Make a simple list: the criterion, and the page in your records that shows you meet it. Check that your records show dated BMI readings, your obesity-related conditions, and your past weight-management treatment.</li>
<li><strong>Ask your surgeon for a letter</strong> that answers the plan's criteria point by point: your BMI history, your obesity-related conditions and how they're treated, what treatment you've tried before and the results, and why the specific procedure is appropriate for you. <a href="/guides/letter-of-medical-necessity/">What the letter should include</a>.</li>
<li><strong>File the internal appeal within 180 days</strong> of the denial notice. For surgery you haven't had yet, the plan generally must decide within 30 days. <a href="/deadline/">Work out your deadline</a> · <a href="/guides/how-to-appeal-a-health-insurance-denial/">How to appeal step by step</a>.</li>
<li><strong>Ask for external review</strong> if the plan says no again. You generally have 4 months after the final denial. An independent reviewer decides, and your insurer is required by law to accept the reviewer's decision. <a href="/guides/external-review/">How external review works</a>.</li>
<li><strong>Contact your state insurance department</strong> if you think a fully insured plan isn't following a state mandate. <a href="/states/">Find your state's contacts</a>.</li>
</ol>
<p>If you were also denied a weight-loss drug, that has its own rules: <a href="/guides/glp1-drug-denial/">GLP-1 drug denials</a>.</p>
""",
"faq": [
("What BMI does Medicare require for bariatric surgery?",
 "Medicare's national coverage rule requires a BMI of 35 or higher, at least one obesity-related co-morbidity, and previous unsuccessful medical treatment for obesity."),
("Does Medicare cover gastric sleeve surgery?",
 "Medicare's regional contractors decide coverage of stand-alone laparoscopic sleeve gastrectomy in their areas, using the same BMI, co-morbidity and prior-treatment criteria."),
("Do Marketplace plans have to cover bariatric surgery?",
 "It depends on your state. Essential health benefits are defined by each state's benchmark plan, and some benchmarks cover bariatric surgery while others exclude it."),
("How long do I have to appeal a bariatric surgery denial?",
 "For most private plans, 180 days from the denial notice. If the plan upholds the denial, you generally have 4 months to ask for external review."),
],
"related": ['not-medically-necessary-denial', 'glp1-drug-denial', 'external-review'],
"sources": ['ncd_1001', 'medicare_bariatric', 'cfr_422101', 'cms_ehb_benchmarks', 'cms_az_bmp', 'cms_ca_bmp', 'cms_ut_bmp', 'mia_mandates', 'kff_regulation', 'medicaid_obesity', 'cfr_438408_lii', 'medicare_appeals', 'erisa_ecfr', 'hcgov_internal', 'hcgov_external'],
},
# ---------------------------------------------------------------------------
{
"slug": 'autism-aba-therapy-denied',
"tags": ['reason:mental_health'],
"reviewed": ('2026-11-30', 'November 30, 2026'),
"title": 'Autism or ABA Therapy Denied by Insurance? How to Appeal',
"h1": 'Autism or ABA therapy denied',
"desc": "Insurance or Medicaid denied ABA therapy or other autism treatment? How parity law, state mandates and Medicaid's EPSDT rules apply, and how to appeal.",
"minutes": 9,
"short": "<p><strong>Short answer:</strong> No single federal law requires every plan to cover ABA (applied behavior analysis). But federal regulators treat autism as a <strong>mental health condition</strong> under parity law, and they have found blanket ABA exclusions in job-based plans to violate it. Some states require fully insured plans to cover autism treatment. Medicaid must cover <strong>medically necessary</strong> services for children under 21, which can include ABA-type services. Ask which rule your plan relied on, and appeal with your child's treatment records.</p>",
"body": """
<h2>Which rules apply to your plan</h2>
<ul>
<li><strong>Job-based plans:</strong> federal mental health parity law, and for fully insured plans, your state's autism law.</li>
<li><strong>Marketplace and individual plans:</strong> parity law, your state's benchmark plan, and state law.</li>
<li><strong>Medicaid and CHIP:</strong> the EPSDT benefit for children under 21.</li>
<li><strong>Federal employees and military families:</strong> FEHB and TRICARE have their own ABA rules.</li>
</ul>

<h2>Parity: autism treatment can't be singled out</h2>
<p>The federal mental health parity law (MHPAEA) says that if a plan covers mental health benefits, it can't limit them more strictly than medical and surgical benefits. The Departments of Labor, HHS and Treasury state that autism spectrum disorder is a mental health condition for purposes of the law.</p>
<p>In a 2019 FAQ, the agencies described a plan that treated autism as a mental health condition but, in practice, excluded ABA therapy for children with autism as "experimental," even though professional guidelines and trials support its use for certain children. Their answer: the plan does not comply with parity, because it applied that limit more strictly to mental health benefits than to medical ones. The answer is tied to those facts. It doesn't say every plan must cover ABA, but it shows how parity arguments work.</p>
<p>The agencies' 2024 report to Congress lists exclusions of ABA therapy for autism among the impermissible exclusions they have found, and reports cases where plans removed them. In one, a self-funded plan that excluded ABA re-processed over 1,100 claims, paying over $250,000. In another, a plan dropped an exclusion of ABA for participants over age 18.</p>
<p>Parity applies to job-based plans and to individual and Marketplace plans. In May 2025 the agencies said they would not enforce the parts of the 2024 parity rule that are new compared with the 2013 rule while litigation continues, plus 18 months. The law itself and the 2013 rule still apply. <a href="/guides/mental-health-parity-denial/">How to use parity rules in an appeal</a>.</p>

<h2>State autism laws</h2>
<p>Some states require insurance coverage of autism treatment. Examples from state insurance regulators:</p>
<ul>
<li><strong>California:</strong> state law ensures coverage of behavioral health treatment, including ABA therapy, for autism.</li>
<li><strong>New York:</strong> policies must cover the screening, diagnosis and treatment of autism spectrum disorder, and the state's insurance regulator has set standards for ABA coverage.</li>
<li><strong>Texas:</strong> state law requires group health plans to cover autism spectrum disorder.</li>
</ul>
<p>These laws have their own limits, and they generally don't apply to <strong>self-insured employer plans</strong>. KFF explains that most state insurance laws, including benefit mandates, don't apply to self-insured ERISA plans. Parity law still does. Ask HR or check your Summary Plan Description to find out how your plan is funded. <a href="/states/">Find your state insurance department</a>.</p>
<p>For Marketplace plans, "habilitative services," which help you keep, learn or improve skills for daily living, are one of the ten essential health benefit categories. The specific services covered can vary by state. Check your plan's Summary of Benefits and Coverage.</p>

<h2>Medicaid: medically necessary care for children</h2>
<p>Medicaid's EPSDT benefit covers children and young people under 21. States must cover services that are medically necessary to correct or ameliorate physical or behavioral conditions, even if the service isn't otherwise covered in the state's Medicaid plan. CMS said in 2014 that all children, including children with autism, must get EPSDT screenings, and that coverage is based on individual determinations of medical necessity.</p>
<p>In August 2026, CMS released a toolkit for states on ABA oversight, citing a 421% increase in Medicaid and CHIP ABA spending between 2021 and 2025. CMS says the toolkit is not a restriction on autism services and does not reduce EPSDT obligations. CMS doesn't require any particular treatment, including ABA, but services commonly provided as part of ABA can be covered. Your state may add prior authorization or provider rules, so expect paperwork.</p>
<p>If Medicaid denies, reduces or stops ABA, you can appeal and then ask for a state fair hearing. If services are being cut, ask right away whether you can keep them during the appeal. <a href="/guides/medicaid-appeal/">How to appeal a Medicaid denial</a>.</p>

<h2>FEHB and TRICARE</h2>
<p>Federal employee health plans haven't been allowed to exclude ABA for autism since 2017, though plans may propose a case-managed benefit with prior authorization. TRICARE covers ABA for beneficiaries with autism through its Comprehensive Autism Care Demonstration.</p>

<h2>Common reasons ABA is denied</h2>
<ul>
<li><strong>Exclusion or "experimental" label.</strong> Ask whether the same standard is applied to medical treatments. This is where parity arguments are strongest.</li>
<li><strong>Age limits or hour caps.</strong> Ask what the medical and surgical side of the plan does. The 2024 report to Congress flags autism treatment limits based on age as a type of exclusion regulators look at.</li>
<li><strong>Prior authorization or missing paperwork.</strong> Often fixable. <a href="/guides/prior-authorization-denial/">What to do about a prior authorization denial</a>.</li>
<li><strong>Not medically necessary,</strong> or fewer hours approved than requested. Ask for the criteria the reviewer used. <a href="/guides/not-medically-necessary-denial/">How to appeal a medical necessity denial</a>.</li>
</ul>

<h2>How to appeal</h2>
<ol>
<li><strong>Get the reason and the criteria in writing,</strong> including any clinical guideline the plan used. For a parity question, also ask how the plan applies the same kind of limit to medical and surgical care.</li>
<li><strong>Gather records:</strong> the autism diagnosis and evaluation, the treatment plan with goals and requested hours, progress data, and a letter from the treating clinician explaining why the requested services are needed. <a href="/guides/letter-of-medical-necessity/">What the letter should include</a>.</li>
<li><strong>File the internal appeal within 180 days</strong> of the denial for job-based and Marketplace plans. For services not yet received, the plan generally must decide within 30 days. <a href="/deadline/">Work out your deadline</a>.</li>
<li><strong>Ask for external review</strong> if the plan says no again, generally within 4 months. Your insurer is required by law to accept the reviewer's decision. <a href="/guides/external-review/">How external review works</a>.</li>
<li><strong>Ask for help.</strong> For fully insured plans, contact your <a href="/states/">state insurance department</a>.</li>
</ol>
""",
"faq": [
("Does insurance have to cover ABA therapy?",
 "No single federal law requires every plan to cover ABA. But some states require fully insured plans to cover autism treatment, Medicaid must cover medically necessary services for children under 21, and parity law bars plans from limiting autism treatment more strictly than medical care."),
("Is excluding ABA a parity violation?",
 "It can be. Federal regulators treat autism as a mental health condition under parity law and have listed ABA exclusions among the impermissible exclusions they found in plans. Whether your plan violates parity depends on how it treats comparable medical benefits."),
("Do state autism mandates apply to self-funded employer plans?",
 "Generally no. Most state insurance laws, including benefit mandates, don't apply to self-insured employer plans. Federal parity law still does."),
("Does Medicaid cover ABA for adults?",
 "EPSDT's requirement to cover medically necessary services applies to people under 21. Coverage for adults depends on your state's program."),
],
"related": ['mental-health-parity-denial', 'medicaid-appeal', 'not-medically-necessary-denial'],
"sources": ['dol_rtc2024', 'dol_faq39', 'dol_parity_enf', 'dol_mh', 'hcgov_mh', 'cdi_autism', 'nydfs_cl2014_06', 'tdi_parity_2026', 'kff_regulation', 'hcgov_ehb', 'hcgov_habilitative', 'medicaid_epsdt', 'cms_cib_autism', 'cms_aba_toolkit', 'cms_aba_pr', 'cfr_438408_lii', 'cfr_438420', 'opm_cl2016_07', 'tricare_aba', 'hcgov_internal', 'hcgov_external'],
},
# ---------------------------------------------------------------------------
{
"slug": 'dental-vision-denied-medical-plan',
"tags": ['reason:not_covered'],
"reviewed": ('2026-11-30', 'November 30, 2026'),
"title": 'Dental or Vision Care Denied by Your Medical Plan or Medicare?',
"h1": 'Dental or vision care denied under your medical plan',
"desc": "When medical insurance or Medicare pays for dental or eye care, when it doesn't, and how to appeal a denial. Medicare, Marketplace and Medicaid rules.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> Medical plans and Medicare usually don't pay for routine dental care or glasses, so a denial for a cleaning or new frames is often correct. But there are real exceptions. Original Medicare pays for dental care that's <strong>inextricably linked</strong> to certain covered treatments, such as an organ transplant, heart valve replacement or head and neck cancer treatment, and for glasses after cataract surgery. Children's dental and vision care is an essential health benefit, and Medicaid must cover it for children. If your situation fits an exception, appeal and say so.</p>",
"body": """
<h2>Original Medicare: dental care</h2>
<p>In most cases, Medicare doesn't cover dental services like routine cleanings, fillings and tooth extractions, or items like dentures and implants. That's a rule in the law, not a judgment about you, so appealing a routine dental denial usually won't work.</p>
<p>The exception is dental care that's <strong>inextricably linked to the clinical success</strong> of another Medicare-covered service. CMS lists examples that "could include, but aren't limited to" dental exams and treatment connected with:</p>
<ul>
<li>An organ transplant, including stem cell and bone marrow transplants</li>
<li>Heart valve replacement or valvuloplasty</li>
<li>Chemotherapy, CAR T-cell therapy, or high-dose bone-modifying drugs</li>
<li>Medicare-covered treatment of head and neck cancer</li>
<li>Medicare-covered dialysis for end-stage renal disease</li>
<li>Reducing a jaw fracture, and ridge reconstruction done at the same time as tumor removal</li>
</ul>
<p>Medicare can also cover some dental services you get when you're admitted as a hospital inpatient for a dental procedure, because of your underlying medical condition or the severity of the procedure. For covered Part B dental services, you generally pay 20% of the Medicare-approved amount after the deductible.</p>
<p><strong>Why these claims get denied:</strong> since July 1, 2025, dental claims for these linked services must carry a <strong>KX modifier</strong> and a diagnosis code showing the medical reason. Ask the dentist's office whether the claim showed the link to your covered treatment, and whether it needs to be corrected and resubmitted. <a href="/guides/billing-coding-error-denial/">How to get a coding error fixed</a>.</p>

<h2>Original Medicare: eye care</h2>
<ul>
<li><strong>Glasses:</strong> Medicare doesn't usually cover eyeglasses or contacts. Part B covers one pair of eyeglasses with standard frames (or one set of contacts) after each cataract surgery that implants an intraocular lens.</li>
<li><strong>Routine eye exams</strong> for prescription glasses aren't covered.</li>
<li><strong>Diabetic eye exams:</strong> Part B covers an exam for diabetic retinopathy once a year if you have diabetes. It must be done by an eye doctor who's legally allowed to do the test in your state.</li>
<li><strong>Glaucoma tests:</strong> covered once every 12 months for people at high risk, including people with diabetes or a family history of glaucoma.</li>
</ul>
<p>To appeal an Original Medicare denial, follow the instructions and deadline on your Medicare Summary Notice. You generally have 120 days from when you get it. <a href="/guides/original-medicare-appeal/">How Original Medicare appeals work</a>.</p>

<h2>Medicare Advantage extra benefits</h2>
<p>Most people in Medicare Advantage are in plans that offer some dental and vision benefits beyond Original Medicare. KFF found that in 2026, more than 99% of people in individual Medicare Advantage plans were in a plan offering eye exams and/or glasses, and 98% were in a plan offering dental care. But these benefits have limits: some cover only preventive dental care, many have annual dollar caps or limits on the number of services, and some require network dentists. Ask for the plan's benefit limits in writing before treatment. If a service is denied, you can appeal through the plan. <a href="/guides/medicare-advantage-appeal/">How to appeal a Medicare Advantage denial</a>.</p>

<h2>Marketplace and individual plans</h2>
<p>Dental and vision care for <strong>children</strong> are essential health benefits. All Marketplace plans include vision coverage for children. Pediatric dental coverage may come in the health plan or through a separate dental plan. <strong>Adult</strong> dental and vision coverage aren't essential health benefits, so many medical plans don't include them.</p>

<h2>Medicaid and CHIP</h2>
<p>Medicaid covers dental services for all child enrollees through the EPSDT benefit for people under 21. EPSDT vision services include treatment, including eyeglasses, and glasses that are lost, broken or stolen must be replaced. For adults, states choose whether to provide dental benefits, and there are no minimum requirements. If Medicaid denies care for a child, ask for the reason in writing and appeal. <a href="/guides/medicaid-appeal/">How to appeal a Medicaid denial</a>.</p>

<h2>Job-based plans and state rules</h2>
<p>Whether a medical plan pays for dental or eye care depends on the plan's terms. Some states also have specific rules. Oklahoma, for example, requires certain health plans with hospital benefits to cover anesthesia and hospital or surgery center charges for medically necessary dental procedures for people who are severely disabled or children 8 and under who need hospitalization or general anesthesia for dental care. Rules like this vary by state, and most state insurance laws, including benefit mandates, don't apply to self-insured employer plans. Check with your <a href="/states/">state insurance department</a>.</p>

<h2>How to appeal</h2>
<ol>
<li><strong>Find out which plan denied it,</strong> medical or dental, and the exact reason. Routine-care exclusions are hard to overturn; a denial that missed the medical reason is not.</li>
<li><strong>Connect the care to a medical condition.</strong> Ask the treating doctor (the transplant team, cardiologist, oncologist or eye surgeon) for a short letter explaining why the dental or eye care is needed for your covered treatment to succeed. <a href="/guides/letter-of-medical-necessity/">What the letter should include</a>.</li>
<li><strong>Check the claim coding</strong> with the provider, and ask whether a corrected claim is an option before you appeal.</li>
<li><strong>Appeal on time.</strong> Private plans: within 180 days of the denial notice. Original Medicare: by the date on your Medicare Summary Notice. <a href="/deadline/">Work out your deadline</a>.</li>
<li><strong>Ask for external review</strong> if a private plan says no again and the denial involved medical judgment, generally within 4 months. <a href="/guides/external-review/">How external review works</a>.</li>
</ol>
""",
"faq": [
("Does Medicare ever pay for dental work?",
 "Yes, in limited cases. Medicare pays for dental services inextricably linked to certain covered treatments, such as an organ transplant, heart valve replacement, head and neck cancer treatment or dialysis, and for some services when you're admitted to the hospital for a dental procedure."),
("Does Medicare pay for glasses after cataract surgery?",
 "Yes. Part B covers one pair of eyeglasses with standard frames, or one set of contact lenses, after each cataract surgery that implants an intraocular lens."),
("Do Marketplace plans cover dental and vision?",
 "For children, yes: they're essential health benefits. Adult dental and vision coverage aren't essential health benefits, so many plans don't include them."),
("Does Medicaid cover dental care for adults?",
 "It depends on your state. Medicaid must cover dental care for children under 21, but states choose whether to cover adult dental care."),
],
"related": ['not-covered-denial', 'original-medicare-appeal', 'billing-coding-error-denial'],
"sources": ['medicare_dental', 'cms_dental', 'cfr_41115_ecfr', 'cms_pfs2025', 'medicare_notcovered', 'medicare_cataract', 'medicare_diabetic_eye', 'medicare_glaucoma', 'kff_ma2026', 'hcgov_dental', 'hcgov_ehb', 'hcgov_vision', 'medicaid_dental', 'medicaid_epsdt', 'epsdt_guide', 'oid_dental', 'kff_regulation', 'cms_redet', 'hcgov_internal', 'hcgov_external'],
},
# ---------------------------------------------------------------------------
{
"slug": 'appeal-for-a-family-member',
"tags": ['start'],
"reviewed": ('2026-12-07', 'December 7, 2026'),
"title": 'Appealing a Denial for a Family Member: Authorized Representative Forms',
"h1": 'Appealing for a family member: authorized representative forms',
"desc": "How to appeal a health insurance denial for a parent, spouse or friend: the Medicare CMS-1696 form, job-based and Marketplace plan rules, Medicaid, and when a doctor can act.",
"minutes": 7,
"short": "<p><strong>Short answer:</strong> You can usually appeal for someone else, but the plan needs proof that you're allowed to. For Medicare (including Medicare Advantage and drug plans), that's <strong>form CMS-1696</strong> or a written statement with the same information, signed by both of you. It's generally valid for <strong>1 year</strong>. Job-based and Marketplace plans must let an authorized representative act and can ask you to use their own form. Medicaid plans allow it where state law permits, with the enrollee's written consent. Get the paperwork in early so it doesn't hold up the appeal.</p>",
"body": """
<h2>Why plans ask for a form</h2>
<p>The appeal rules for every type of plan allow someone else to act for the patient. They also let the plan check that the person really has that authority. So if you're helping a parent, spouse, adult child or friend, expect to be asked for a signed form or legal papers before the plan will treat you as their representative.</p>
<p>The person you're helping usually signs the form too. If they can't, because of illness or dementia for example, see <a href="#legal-authority">legal authority</a> below.</p>

<h2>Medicare: form CMS-1696</h2>
<p>Medicare's Appointment of Representative form, <strong>CMS-1696</strong>, is how a person with Medicare gives "another person legal permission to help you file an appeal." CMS guidance for Medicare Advantage and Part D drug plans also says the enrollee submits form CMS-1696 or an equivalent written notice. A representative can be "any individual appointed by the enrollee," such as a relative, friend, advocate or attorney.</p>
<p>You don't have to use the form, but a written appointment has to include the same things. Under Medicare's rules it must:</p>
<ul>
<li>Be in writing, and be <strong>signed and dated by both</strong> the person with Medicare and the representative.</li>
<li>Say that the person is appointing the representative to act for them, and authorize release of their health information.</li>
<li>Explain the purpose and scope of the representation.</li>
<li>List both people's names, phone numbers and addresses, and the person's Medicare number.</li>
<li>Give the representative's professional status or relationship to the person.</li>
<li>Be filed with the office handling the decision or appeal. The simplest way is to send it with the appeal request.</li>
</ul>
<p><strong>How long it lasts:</strong> unless it's revoked, an appointment is valid for 1 year from the date both people sign. Once it's filed with an appeal, it covers that appeal for as long as the appeal lasts.</p>
<p><strong>Doctors and providers:</strong> in Medicare Advantage, the enrollee's treating physician can ask for a reconsideration on the enrollee's behalf, and for Part D drugs, the prescriber can ask for a redetermination. In Original Medicare appeals, a provider or supplier that furnished the items or services can also be appointed as your representative, but may not charge you any fee for representing you. If you'd rather transfer your appeal rights to your provider or supplier so they can file the appeal, Original Medicare has a separate form, Transfer of Appeal Rights (CMS-20031).</p>
<p>Your State Health Insurance Assistance Program (SHIP) offers free, personalized counseling for people with Medicare. <a href="/guides/original-medicare-appeal/">How Original Medicare appeals work</a> · <a href="/guides/medicare-advantage-appeal/">Medicare Advantage appeals</a>.</p>

<h2>Job-based plans</h2>
<p>Federal claims rules for job-based plans say the claims procedures can't stop an <strong>authorized representative</strong> from acting for the person who filed the claim. The plan can set reasonable procedures to check that someone is authorized, such as requiring its own form. Ask the plan or HR for it, or check the Summary Plan Description.</p>
<p>A few points from the Department of Labor's answers on these rules:</p>
<ul>
<li><strong>Urgent care:</strong> for an urgent care claim, the plan must let a health care professional with knowledge of the person's medical condition act as their authorized representative, whatever the plan's usual procedures. <a href="/guides/urgent-expedited-appeal/">How urgent appeals work</a>.</li>
<li><strong>Assignment of benefits isn't the same thing.</strong> Signing a form so the plan pays your doctor directly generally doesn't make the doctor your representative for an appeal.</li>
<li><strong>Notices go to the representative.</strong> If the person clearly names a representative to act and receive notices for them, the plan should generally send notices to the representative unless the person directs otherwise. If you want copies too, say so in writing.</li>
</ul>
<p><a href="/guides/employer-plan-appeal/">How to appeal a job-based plan</a>.</p>

<h2>Marketplace and individual plans</h2>
<p>The federal rule for internal appeals and external review in Marketplace and other individual plans says that references to the "claimant" include the claimant's authorized representative. As with job-based plans, ask the insurer for its authorized representative form and send it with the appeal. <a href="/guides/aca-marketplace-appeal/">How to appeal a Marketplace plan</a>.</p>

<h2>Medicaid</h2>
<p>In Medicaid managed care, if state law permits and with the enrollee's <strong>written consent</strong>, a provider or an authorized representative can request an appeal, file a grievance, or request a state fair hearing for the enrollee. One exception: providers can't request that benefits continue during the appeal. Your state Medicaid agency or the plan can tell you which form to use. <a href="/guides/medicaid-appeal/">How to appeal a Medicaid denial</a>.</p>

<h2 id="legal-authority">If the person can't sign</h2>
<p>For Medicare appeals, HHS's Office of Medicare Hearings and Appeals says certain people can bring an appeal on someone's behalf under state or other applicable law, such as a court-appointed guardian, a person with durable power of attorney, a health care proxy, or a person designated under a state's health care consent statute. If that's you, send a copy of the document that gives you authority along with the appeal. For other plans, ask what the plan accepts; rules on guardianship and powers of attorney come from state law.</p>

<h2>Steps to appeal for someone else</h2>
<ol>
<li><strong>Find the deadline first.</strong> Paperwork about who's representing whom shouldn't make you miss it. <a href="/deadline/">Work out the deadline</a>.</li>
<li><strong>Get the right form:</strong> CMS-1696 for Medicare, or the plan's own authorized representative form for job-based, Marketplace and Medicaid plans. If you have a power of attorney or guardianship order, copy it.</li>
<li><strong>Sign it together</strong> if the person can sign, and date it.</li>
<li><strong>Send the form with the appeal,</strong> to the address on the denial letter. Keep copies of everything and note the date you sent it.</li>
<li><strong>Ask for copies of the claim file and criteria</strong> as the representative. <a href="/guides/request-claim-file-and-criteria/">How to request the claim file</a>.</li>
<li><strong>Follow up by phone</strong> a week or two later to confirm the plan has the form on file.</li>
</ol>
""",
"faq": [
("Can I appeal a Medicare denial for my parent?",
 "Yes, if your parent appoints you. Use form CMS-1696 or a written statement with the same information, signed and dated by both of you. It's valid for 1 year unless revoked. If your parent can't sign, a guardian, a person with durable power of attorney or a health care proxy may be able to act under state law."),
("How long is a Medicare appointment of representative valid?",
 "One year from the date both people sign it, unless it's revoked. Once filed with an appeal, it covers that appeal for as long as the appeal lasts."),
("Can my doctor appeal for me?",
 "Often, yes. In Medicare Advantage, your treating physician can request a reconsideration for you. In job-based plans, a health care professional who knows your condition must be allowed to act for you on an urgent care claim. For other appeals, your doctor can be appointed as your representative."),
("Does an assignment of benefits let my provider appeal for me?",
 "Generally not. For job-based plans, the Department of Labor says an assignment of benefits typically isn't a grant of authority to act on your behalf."),
],
"related": ['how-to-appeal-a-health-insurance-denial', 'request-claim-file-and-criteria', 'original-medicare-appeal'],
"sources": ['medicare_forms_appeals', 'medicare_someone', 'cfr_405910', 'cms_cd_guidance2026', 'cms_partc', 'omha_rep', 'ship', 'erisa_lii', 'dol_claims_faq', 'cfr_147136', 'cfr_438402_lii'],
},
# ---------------------------------------------------------------------------
{
"slug": 'request-claim-file-and-criteria',
"tags": ['start'],
"reviewed": ('2026-12-07', 'December 7, 2026'),
"title": 'How to Request Your Claim File and the Criteria Your Insurer Used',
"h1": 'How to request your claim file and the criteria the plan used',
"desc": "You have a right to see what your insurer relied on to deny you. What to ask for, what job-based, Marketplace, Medicare Advantage and Medicaid plans must give you, and a sample request.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> Ask the plan, in writing, for a copy of your <strong>claim file</strong> and the <strong>guideline or criteria</strong> it used. Job-based and Marketplace plans must give you documents relevant to your claim free of charge on request. Medicaid plans must give you your case file free and in time to use it. Medicare Advantage plans that use their own internal coverage criteria must make them publicly accessible, and must give you your case file on request, though they may charge a reasonable copying fee. Then compare the criteria with your medical records: the gap is what your appeal has to fill.</p>",
"body": """
<h2>Why it's worth asking</h2>
<p>A denial letter tells you the plan's conclusion. The claim file and criteria show how it got there: which guideline it applied, which records the reviewer saw, and what it thought was missing. With that in hand, you and your doctor can answer the actual reason instead of guessing. <a href="/guides/how-to-read-a-denial-letter/">How to read your denial letter</a>.</p>

<h2>What to ask for</h2>
<ul>
<li><strong>The complete claim file</strong> (or "case file"), including the medical records the plan has.</li>
<li><strong>The specific rule, guideline, protocol or criteria</strong> the plan relied on.</li>
<li><strong>The clinical reasoning</strong> for a medical necessity or "experimental" denial.</li>
<li><strong>The diagnosis and treatment codes</strong> on the claim and what they mean.</li>
<li><strong>The names of any medical experts</strong> the plan consulted (for job-based plans).</li>
<li><strong>Any new evidence or new reasons</strong> the plan relies on during the appeal.</li>
</ul>

<h2>Job-based plans</h2>
<p>Federal claims rules give you the right, <strong>on request and free of charge</strong>, to reasonable access to and copies of all documents, records and other information relevant to your claim. "Relevant" is broad. It includes anything relied on, submitted or generated in making the decision. For group health plans, it also includes any statement of plan policy or guidance about the denied treatment, whether or not the plan relied on it.</p>
<ul>
<li><strong>Criteria:</strong> if the plan relied on an internal rule, guideline, protocol or similar criterion, the denial must either give it to you or say it was used and that a free copy is available on request. For a medical necessity or "experimental" denial, the plan must explain its scientific or clinical judgment, or say that explanation is free on request.</li>
<li><strong>Experts:</strong> the plan must identify medical experts whose advice it got about your claim. The Department of Labor says the plan must provide the identity of any such experts when you ask, and that just naming the company that employs the expert isn't enough.</li>
<li><strong>Medical records:</strong> the Department of Labor says your medical records connected to the claim would have to be provided if you ask.</li>
<li><strong>Limits:</strong> the plan has to share the criteria, not other people's claim files.</li>
</ul>
<p><a href="/guides/employer-plan-appeal/">How to appeal a job-based plan</a>.</p>

<h2>Job-based and Marketplace plans under the ACA</h2>
<p>For job-based plans that aren't "grandfathered," and for Marketplace and other individual plans, federal rules add more:</p>
<ul>
<li>The plan must let you <strong>review the claim file</strong> and present evidence and testimony.</li>
<li>If the plan considers <strong>new or additional evidence</strong>, or plans to deny on a <strong>new or additional rationale</strong>, it must give it to you free of charge, before the final decision, so you have a chance to respond.</li>
<li>The plan must tell you that the <strong>diagnosis and treatment codes</strong> and their meanings are available on request, and provide them as soon as practicable when you ask. A request for codes isn't treated as an appeal or a request for external review.</li>
</ul>
<p><a href="/guides/aca-marketplace-appeal/">How to appeal a Marketplace plan</a>.</p>

<h2>Medicare Advantage</h2>
<ul>
<li><strong>Coverage criteria are public.</strong> When a Medicare Advantage plan uses its own internal coverage criteria for medical necessity decisions, it must make them publicly accessible, along with a summary of the evidence considered, a list of the sources of that evidence, and an explanation of the rationale. Look on the plan's website or ask the plan where they're posted.</li>
<li><strong>Your case file:</strong> CMS guidance says you can request a copy of your case file at any point during the appeals process. The plan may charge a reasonable amount for copying and mailing it. When you ask, the plan must tell you the per-page copying cost and estimate the total.</li>
<li><strong>Prior authorization denials:</strong> under a CMS rule (CMS-0057-F), Medicare Advantage plans, Medicaid and CHIP, and Qualified Health Plans on the federal Marketplace generally must give a specific reason when they deny a prior authorization request, beginning in 2026. This doesn't apply to prior authorization decisions for drugs.</li>
</ul>
<p><a href="/guides/medicare-advantage-appeal/">How to appeal a Medicare Advantage denial</a>.</p>

<h2>Medicaid</h2>
<p>A Medicaid managed care plan's denial notice must explain your right to receive, upon request and free of charge, copies of the documents and other information relevant to the decision. That includes medical necessity criteria. During the appeal, the plan must give you and your representative your case file, including medical records and any new or additional evidence considered, relied upon or generated in connection with the appeal. It must be free of charge and provided sufficiently in advance of the decision deadline. <a href="/guides/medicaid-appeal/">How to appeal a Medicaid denial</a>.</p>

<h2>Your records from your doctor</h2>
<p>The plan's file may not have everything. Under HIPAA, you have the right to see and get copies of your health information from your doctor. Your doctor can charge a reasonable fee for copies, but you can't be denied access because you haven't paid your medical bill. Ask for the visit notes, test results and any records that show what's been tried before.</p>

<h2>Sample request</h2>
<p>Send this in writing (mail, fax, or the plan's portal) and keep a copy:</p>
<blockquote><p>Re: [Member name], member ID [number], claim or reference number [number], denial dated [date].</p>
<p>I am requesting, free of charge, copies of all documents, records and other information relevant to this claim, including: the complete claim file and the medical records you reviewed; the specific rule, guideline, protocol or criteria relied on in making the decision; the explanation of any scientific or clinical judgment; the diagnosis and treatment codes and their meanings; and the identity of any medical experts whose advice was obtained. Please also send me any new or additional evidence or rationale considered during my appeal.</p>
<p>[Name, address, phone, signature, date]</p></blockquote>
<p>If you're asking for someone else, include your authorized representative form. <a href="/guides/appeal-for-a-family-member/">Appealing for a family member</a>.</p>

<h2>Using what you get</h2>
<ol>
<li><strong>Keep your deadline in view.</strong> Ask early, and don't let waiting for documents push you past it. <a href="/deadline/">Work out your deadline</a>.</li>
<li><strong>Compare the criteria with your records,</strong> line by line. Note each requirement the plan says you didn't meet.</li>
<li><strong>Give the criteria to your doctor</strong> and ask for a letter that addresses each one. <a href="/guides/letter-of-medical-necessity/">What the letter should include</a>.</li>
<li><strong>Check the codes.</strong> A wrong diagnosis or procedure code can cause a denial that a corrected claim fixes. <a href="/guides/billing-coding-error-denial/">Coding and billing errors</a>.</li>
<li><strong>If the plan won't provide the documents,</strong> mention it in your appeal and, for fully insured plans, contact your <a href="/states/">state insurance department</a>. <a href="/guides/state-insurance-department-complaint/">How to file a complaint</a>.</li>
</ol>
""",
"faq": [
("Do I have to pay for a copy of my claim file?",
 "For job-based and Marketplace plans, relevant documents must be provided free of charge on request, and Medicaid plans must provide the case file free of charge. Medicare Advantage plans may charge a reasonable amount for copying and mailing, and must tell you the cost first."),
("Can I see the guideline my insurer used to deny me?",
 "Yes. Job-based and Marketplace plans must give you the rule, guideline or criteria they relied on, or tell you a free copy is available on request. Medicaid plans must provide medical necessity criteria on request, and Medicare Advantage plans that use their own internal coverage criteria must make them publicly accessible."),
("Can I find out who reviewed my claim?",
 "For job-based plans, the plan must identify medical experts whose advice it obtained when you ask. Naming only the company that employs the expert isn't enough."),
("Does asking for my claim file extend my appeal deadline?",
 "Don't count on it. Ask for the file as early as you can and keep track of your appeal deadline."),
],
"related": ['how-to-read-a-denial-letter', 'not-medically-necessary-denial', 'letter-of-medical-necessity'],
"sources": ['erisa_lii', 'dol_claims_faq', 'cfr_147136', 'cfr_422101', 'cms_cd_guidance2026', 'cms_0057', 'cfr_438404', 'cfr_438406', 'hhs_access'],
},
# ---------------------------------------------------------------------------
{
"slug": 'state-insurance-department-complaint',
"tags": ['start'],
"reviewed": ('2026-12-07', 'December 7, 2026'),
"title": 'How to File a Complaint With Your State Insurance Department',
"h1": 'How to file a complaint with your state insurance department',
"desc": "When a complaint to your state insurance regulator helps with a health insurance problem, what it can and can't do, where to go instead for self-funded, Medicare and Medicaid plans, and what to send.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> A complaint asks the government agency that regulates your insurer to look into how it handled your claim. It's separate from an appeal and doesn't replace it. State insurance departments generally oversee plans they regulate, such as individual and Marketplace plans and fully insured job-based plans. They can't decide whether your treatment is medically necessary. Self-funded job-based plans go to the U.S. Department of Labor, and Medicare and Medicaid have their own complaint routes.</p>",
"body": """
<h2>Complaint, appeal or external review?</h2>
<ul>
<li><strong>Appeal:</strong> asks the plan to change its decision about paying for or covering care. This is the main way to get a denial reversed. <a href="/guides/how-to-appeal-a-health-insurance-denial/">How to appeal</a>.</li>
<li><strong>External review:</strong> asks an independent reviewer to decide a denial based on medical judgment after the plan's final no. <a href="/guides/external-review/">How external review works</a>.</li>
<li><strong>Complaint to a regulator:</strong> asks the agency that oversees the plan to look into whether it followed the rules, for example on how it handled your claim or appeal.</li>
</ul>
<p>You can do more than one. Don't count on a complaint to pause your appeal deadline, so keep the appeal moving. <a href="/deadline/">Check your appeal deadline</a>.</p>

<h2>Who regulates your plan</h2>
<p>Where to complain depends on the type of plan, not the name of the insurance company on the card.</p>
<ul>
<li><strong>Individual and Marketplace plans, and fully insured job-based plans:</strong> your state's insurance regulator. Texas, for example, says you can file a complaint with the Texas Department of Insurance if your ID card has "TDI" or "DOI" on it.</li>
<li><strong>Self-funded job-based plans:</strong> most state insurance laws don't apply to self-insured employer plans. HealthCare.gov says that for job-based plans you can contact the U.S. Department of Labor's Employee Benefits Security Administration at askebsa.dol.gov or 1-866-444-3272. To find out how your plan is funded, Texas suggests checking your plan documents or asking the benefits administrator at work.</li>
<li><strong>Medicare and Medicare Advantage:</strong> your plan and Medicare. See below.</li>
<li><strong>Medicaid:</strong> your Medicaid plan and your state Medicaid agency. See below.</li>
<li><strong>Federal employees and military service members:</strong> Texas, for example, points federal employees to the U.S. Office of Personnel Management and military service members to TRICARE.</li>
</ul>
<p>Not sure whether your job-based plan is self-funded? See <a href="/guides/self-funded-employer-plans/">self-funded employer plans</a>.</p>
<p>Many states also run Consumer Assistance Programs that help with problems or questions about health insurance. HealthCare.gov links to them; if your state has none, it lists your state's Department of Insurance.</p>

<h2>What a state insurance department can and can't do</h2>
<p>Washington's insurance commissioner, for example, says it investigates thousands of complaints each year, helps settle disagreements and enforces insurance laws. But there are limits. The Texas Department of Insurance says:</p>
<ul>
<li>It can't decide whether a treatment or service is medically necessary.</li>
<li>It can't force a company to pay a claim if the company didn't violate the law.</li>
<li>It doesn't handle complaints about doctors and other providers; those go to the agency that licenses the provider.</li>
</ul>
<p>So a complaint is strongest when the problem is about process or the law, and a medical necessity disagreement usually belongs in an appeal and then external review. For plans your state regulates, external review usually follows your state's process. <a href="/states/">Find your state's external review program</a>.</p>

<h2>When a complaint can help</h2>
<p>Situations where it's often worth contacting the regulator include:</p>
<ul>
<li>The plan didn't decide your appeal by the deadline it's supposed to meet, or won't tell you its status.</li>
<li>You didn't get a written reason for the denial, or the plan won't send the documents and criteria you asked for.</li>
<li>The plan keeps losing your paperwork or gives you conflicting answers.</li>
<li>You think the plan isn't following a state law, such as a state coverage requirement or claim payment rule.</li>
</ul>
<p>Describe what happened and let the agency decide whether a rule was broken.</p>

<h2>What happens after you file: two examples</h2>
<p><strong>Texas:</strong> the department sends your letter, complaint and supporting documents to the insurance company. The company has 15 days to respond or ask for a 10-day extension. A specialist then reviews the complaint and the company's response, the responses are sent to you, and the case is closed or escalated. Texas says the process takes 30 to 40 days on average. You'll need to sign a consent form so the department can share your information with the company.</p>
<p><strong>California:</strong> if your plan is regulated by the California Department of Managed Health Care, you usually must first file a grievance with your health plan and take part in its process for 30 days before contacting the department. You can go to the department right away if there's an immediate threat to your health, or if the plan denied care as experimental or investigational. The department's number is 1-888-466-2219.</p>
<p>Other states have their own steps. Your state insurance department's website will explain them.</p>

<h2>Medicare complaints</h2>
<ul>
<li><strong>Complaint or appeal?</strong> Medicare.gov says to file a complaint if you have a problem with the quality of care you got, and an appeal if a plan refuses to cover a service, supply or prescription.</li>
<li><strong>Grievances with your plan:</strong> a grievance is a complaint about how a Medicare health plan operates, such as trouble getting an appointment. File it no later than 60 days after the event. The plan must respond within 30 days, and it can extend that by up to 14 days if that's in your interest. Some grievances, such as a plan refusing to speed up a decision, get a response within 24 hours.</li>
<li><strong>Medicare itself:</strong> use the Medicare Complaint Form, or call 1-800-MEDICARE (1-800-633-4227; TTY 1-877-486-2048). If your problem still isn't resolved, you can ask a 1-800-MEDICARE representative to send your complaint to the Medicare Beneficiary Ombudsman.</li>
<li><strong>Free help:</strong> your State Health Insurance Assistance Program (SHIP) gives free, personalized counseling.</li>
</ul>

<h2>Medicaid complaints</h2>
<p>In Medicaid managed care, you can file a grievance with your plan <strong>at any time</strong>, orally or in writing. Depending on your state, a grievance may go to the state or to the plan. To challenge a denial, file an appeal and then ask for a state fair hearing. <a href="/guides/medicaid-appeal/">How to appeal a Medicaid denial</a>.</p>

<h2>How to file a strong complaint</h2>
<ol>
<li><strong>Confirm who regulates your plan</strong> using the list above.</li>
<li><strong>Keep it short and factual:</strong> what happened, when, who you spoke with, and what you want the regulator to look into.</li>
<li><strong>Attach copies, not originals:</strong> your ID card (front), the denial letter, your appeal and any replies, and a timeline of calls and letters.</li>
<li><strong>Sign any consent form</strong> the agency asks for, so it can share your information with the plan.</li>
<li><strong>Keep appealing</strong> while the complaint is open, and save every response you get.</li>
</ol>
<p>If you need the plan's documents for either step, ask for them in writing. <a href="/guides/request-claim-file-and-criteria/">How to request your claim file</a>.</p>
""",
"faq": [
("Will a complaint to the insurance department get my claim paid?",
 "Not necessarily. Regulators look at whether the insurer followed the law. The Texas Department of Insurance, for example, says it can't decide whether treatment is medically necessary or force a company to pay a claim if the company didn't violate the law. An appeal and external review are the main routes for overturning a denial."),
("Does a complaint replace my appeal?",
 "No. They're separate. Keep your appeal moving and watch your deadline while a complaint is open."),
("My plan is through my employer. Can the state help?",
 "If the plan is fully insured, usually yes. If it's self-funded, most state insurance laws don't apply. Contact the U.S. Department of Labor's Employee Benefits Security Administration at askebsa.dol.gov or 1-866-444-3272."),
("How do I complain about a Medicare Advantage plan?",
 "File a grievance with the plan, use the Medicare Complaint Form, or call 1-800-MEDICARE. If a plan refused to cover something, file an appeal."),
],
"related": ['external-review', 'employer-plan-appeal', 'request-claim-file-and-criteria'],
"sources": ['hcgov_help', 'kff_regulation', 'tdi_complaint', 'tdi_process', 'tdi_notreg', 'dmhc_plan_first', 'wa_oic_complaints', 'medicare_plan_complaints', 'cms_ma_grievances', 'cms_mbo', 'ship', 'cfr_438402_lii', 'hcgov_external'],
},
# ---------------------------------------------------------------------------
{
"slug": 'medicaid-fair-hearing',
"tags": ['plan:medicaid'],
"reviewed": ('2026-12-14', 'December 14, 2026'),
"title": 'Medicaid Fair Hearing: What Happens at the Hearing and How to Prepare',
"h1": 'Medicaid fair hearing: what happens at the hearing',
"desc": "What to expect at a Medicaid fair hearing: who runs it, phone or in-person, your rights to see the file and bring witnesses, how the decision is made, and how to prepare.",
"minutes": 8,
"short": "<p><strong>Short answer:</strong> A fair hearing is your chance to tell an <strong>impartial hearing officer</strong>, not the person who denied you, why a Medicaid decision is wrong. You can see the case file before and during the hearing, bring witnesses and documents, question the other side's evidence, and bring someone to speak for you. The decision must be based <strong>only on the evidence presented at the hearing</strong>, so bring everything. States must ordinarily decide within <strong>90 days</strong>. Many hearings are held by phone.</p>",
"body": """
<h2>When you get a fair hearing</h2>
<p>Federal rules require every state Medicaid program to offer a fair hearing to anyone who believes the agency acted wrongly, or whose claim was denied or not acted on promptly. That covers decisions about eligibility and about services.</p>
<ul>
<li><strong>Decisions by the state or county Medicaid office:</strong> you can ask for a hearing directly. Your state sets the deadline, but it can't be more than <strong>90 days</strong> from the date the notice was mailed. Your notice states your exact deadline.</li>
<li><strong>Decisions by a Medicaid managed care plan:</strong> first appeal to the plan. If the plan upholds its decision, your state gives you between <strong>90 and 120 calendar days</strong> from the plan's decision notice to ask for a hearing. Your notice gives the exact deadline. If the plan doesn't follow the notice and timing rules for your appeal, you're treated as having finished the plan's appeal and can go straight to a hearing. <a href="/guides/medicaid-appeal/">How the plan appeal works</a>.</li>
</ul>
<p>Every state must accept hearing requests by mail or in person, and many also take them by phone or online. Your notice says how to ask. <a href="/deadline/">Work out your plan appeal deadline</a>.</p>

<h2>If your health can't wait</h2>
<p>You can ask for an <strong>expedited (fast) hearing</strong> when the usual timeline could jeopardize your life, your health, or your ability to attain, maintain or regain maximum function. After a managed care plan appeal, an expedited decision is due no later than <strong>3 working days</strong> after the state receives the case file from the plan. Ask your doctor for a short letter explaining why waiting is risky. <a href="/guides/urgent-expedited-appeal/">More on urgent appeals</a>.</p>

<h2>Before the hearing</h2>
<ul>
<li><strong>You'll get written notice.</strong> The hearing can be held only after adequate written notice, at a reasonable time, date and place. California, for example, says it mails the hearing notice at least 10 days before the hearing.</li>
<li><strong>You can see the file.</strong> You or your representative have the right to look at the contents of your case file and every document the agency plans to use at the hearing, both before and during it. Texas says the agency must send you a copy of the documents it will use at the hearing, before the hearing. New York says you have the right to look at your case record and get free copies.</li>
<li><strong>Check when evidence is due.</strong> Some states want your papers in advance. For phone hearings, New York says your evidence should reach its hearing office at least two business days before the hearing, by upload, email, fax or mail.</li>
<li><strong>If you can't make the date,</strong> contact the hearing office before the hearing. Texas says to call the number on your Notice of Hearing or write to the office. New York calls this asking for an adjournment.</li>
</ul>

<h2>Who runs the hearing</h2>
<p>Federal rules say the hearing must be conducted by one or more <strong>impartial officials</strong> who weren't directly involved in the original decision. Texas says its hearing officers are required by state and federal law to be impartial and have no previous knowledge of the case. In New York, an Administrative Law Judge conducts the hearing, listens to testimony and collects evidence.</p>
<p>Someone from the other side is usually there too. New York says a person from your local social services agency will attend to explain the decision. If the decision came from a managed care plan, the plan is a party to the hearing along with you.</p>

<h2>Phone, video or in person</h2>
<p>CMS says hearings may be held in person, by phone or by videoconference, depending on the state and the person's needs. Practice varies:</p>
<ul>
<li><strong>Texas:</strong> most hearings are held by phone, and in most cases you call into a conference line.</li>
<li><strong>New York:</strong> if you're disabled and can't travel, a telephone hearing may be scheduled for you. You'll need medical documentation that you can't travel to the hearing location.</li>
<li><strong>California:</strong> if your hearing is set by phone, you can ask for an in-person hearing.</li>
</ul>
<p>Your hearing notice tells you which format you have and how to change it.</p>

<h2>What happens during the hearing</h2>
<p>Hearings are less formal than court, but they are on the record. Texas says the hearing officer opens the hearing record and puts everyone under oath once everyone is present. New York says hearings are recorded. A typical hearing runs like this:</p>
<ol>
<li>The hearing officer explains the issue and how the hearing will go.</li>
<li>The agency or plan explains why it made its decision.</li>
<li>You explain why you think the decision is wrong, and present your documents and witnesses.</li>
<li>Each side can ask the other questions.</li>
<li>The hearing officer closes the record and decides later, in writing.</li>
</ol>
<p>The exact order depends on your state. Federal rules guarantee you or your representative the chance to:</p>
<ul>
<li>Examine the case file and the documents the agency will use, before and during the hearing.</li>
<li>Bring witnesses.</li>
<li>Establish all the facts that matter to your case.</li>
<li>Present your argument without undue interference.</li>
<li>Question or refute any testimony or evidence, including confronting and cross-examining adverse witnesses.</li>
</ul>
<p><strong>Medical questions:</strong> if the hearing involves medical issues, the hearing officer can order a medical assessment from someone other than the person who made the original decision, if the officer considers it necessary. It's obtained at the agency's expense and becomes part of the record.</p>

<h2>Who can speak for you</h2>
<p>Your notice must tell you that you can represent yourself or use a lawyer, a relative, a friend or another spokesperson. CMS lists the same choices. Texas says you have the right to ask someone to represent you and help you state your case. Your state's legal aid office may help for free. If someone else is handling the case for you, get the authorization paperwork in early. <a href="/guides/appeal-for-a-family-member/">Appealing for a family member</a>.</p>

<h2>How to prepare</h2>
<p>The decision must be based <strong>only on evidence introduced at the hearing</strong>. If a document or a point isn't put in at the hearing, the hearing officer can't rely on it. So:</p>
<ol>
<li><strong>Read the notice closely.</strong> Write down the exact reason given and the rule it cites. Your job is to show why that reason is wrong for you.</li>
<li><strong>Get the file early.</strong> Ask for your case file and the documents the agency or plan will use. For a plan decision, ask for the criteria it applied. <a href="/guides/request-claim-file-and-criteria/">How to request your file and the criteria</a>.</li>
<li><strong>Get a letter from your doctor</strong> that answers the stated reason directly: your diagnosis, what's been tried, and why the service is needed. <a href="/guides/letter-of-medical-necessity/">What the letter should include</a>.</li>
<li><strong>Line up witnesses.</strong> A doctor, therapist, caregiver or family member who can describe your needs. Ask the hearing office how witnesses join a phone hearing.</li>
<li><strong>Make a one-page summary:</strong> what was decided, why it's wrong, and what you're asking for. Number your documents so you can refer to them.</li>
<li><strong>Send copies on time,</strong> following your notice's instructions, and keep your originals.</li>
<li><strong>Test your phone and find a quiet place</strong> if it's a phone or video hearing.</li>
</ol>

<h2>Keeping your services during the hearing</h2>
<p>If the state or county is ending or reducing a service and you ask for a hearing before the date the change takes effect, federal rules generally bar the agency from stopping or reducing it until the hearing decision. If the agency acted without the required advance notice, it generally must reinstate the service if you ask for a hearing within 10 days of receiving the notice (the notice is treated as received 5 days after its date). If you lose, the agency may try to recover the cost of services you received only because they continued. Managed care plans have their own timing rules for continuing services; see <a href="/guides/medicaid-appeal/">the plan appeal guide</a> and your notice.</p>

<h2>The decision</h2>
<ul>
<li><strong>Timing:</strong> ordinarily within 90 days. For a hearing after a managed care appeal, the 90 days count from when you filed the plan appeal, not including the days you took to ask for the hearing. Texas says its hearing officers must not take longer than 90 days.</li>
<li><strong>In writing:</strong> you'll get a written decision, which must tell you about any right to further review by the state agency or a court.</li>
<li><strong>If you win:</strong> the agency must promptly make corrective payments, going back to the date the incorrect action was taken.</li>
<li><strong>If you lose:</strong> read the decision for next steps and deadlines. New York, for example, says a lawsuit must be started within four months after the decision. Legal aid can tell you whether a further appeal makes sense.</li>
</ul>

<h2>Coming January 2027: work requirement decisions</h2>
<p>A 2025 federal law, P.L. 119-21, added a community engagement (work) requirement for certain adults on Medicaid. CMS says states must generally implement it no later than January 1, 2027. CMS guidance says states must give written notice and fair hearing rights under the same federal fair hearing rules if they find someone hasn't met the requirement. Before that, the state must send a notice of noncompliance and give you 30 calendar days to show you meet the requirement.</p>
""",
"faq": [
("How long do I have to ask for a Medicaid fair hearing?",
 "For decisions by the state or county, your state sets the deadline, up to 90 days from the date the notice was mailed. After a managed care plan upholds its decision, your state gives you between 90 and 120 calendar days from the plan's decision notice. Your notice gives your exact deadline."),
("Can my Medicaid fair hearing be by phone?",
 "Often, yes. CMS says hearings may be held in person, by phone or by videoconference, depending on the state and your needs. Texas holds most hearings by phone. Your hearing notice explains the format and how to ask for a change."),
("Do I need a lawyer for a Medicaid fair hearing?",
 "No. You can represent yourself or bring a lawyer, a relative, a friend or another spokesperson. Legal aid offices often help for free."),
("How long does a fair hearing decision take?",
 "Ordinarily up to 90 days. After a managed care plan appeal, an expedited hearing decision is due within 3 working days after the state receives the plan's case file."),
("What happens if I win my fair hearing?",
 "The agency must promptly make corrective payments, going back to the date the incorrect action was taken."),
],
"related": ['medicaid-appeal', 'request-claim-file-and-criteria', 'appeal-for-a-family-member'],
"sources": ['cfr_431e', 'cfr_431240', 'cfr_431242', 'cfr_438408', 'cms_fairhearings', 'tx_hhsc_fh', 'ny_otda_fh', 'ny_otda_phone', 'cdss_hearings', 'cms_cib_20251118', 'cms_2454_fs'],
},
# ---------------------------------------------------------------------------
{
"slug": 'self-funded-employer-plans',
"tags": ['plan:employer'],
"reviewed": ('2026-12-14', 'December 14, 2026'),
"title": 'Self-Funded Employer Health Plans: Why State Insurance Rules May Not Apply',
"h1": 'Self-funded employer plans: why state rules may not apply',
"desc": "Most people with job-based coverage are in self-funded plans, which state insurance laws mostly don't reach. How to tell if yours is one, which federal protections still apply, and where to get help.",
"minutes": 7,
"short": "<p><strong>Short answer:</strong> In a <strong>self-funded</strong> plan, your employer pays claims from its own funds and usually hires an insurance company only to run the paperwork. Federal law (ERISA) generally keeps <strong>state insurance laws</strong>, including state coverage mandates, from applying to these plans. Federal protections still apply: at least <strong>180 days to appeal</strong>, free copies of documents, <strong>independent external review</strong> for most plans, the No Surprises Act, and mental health parity. Questions and complaints go to the <strong>U.S. Department of Labor</strong> (1-866-444-3272), not your state.</p>",
"body": """
<h2>Fully insured vs. self-funded</h2>
<p>Job-based plans are paid for in one of two ways:</p>
<ul>
<li><strong>Fully insured:</strong> the employer pays a premium to an insurance company or HMO, which takes on the risk of paying claims. The Texas Department of Insurance says that's why they're called fully insured.</li>
<li><strong>Self-funded (self-insured):</strong> the employer pays claims itself. Texas notes these employers usually hire insurance companies to handle claims and paperwork, so a well-known insurer's name on your card doesn't tell you which kind of plan you have.</li>
</ul>
<p>Self-funding is the norm. In KFF's 2026 Employer Health Benefits Survey, <strong>71% of covered workers</strong> were in self-funded plans: 25% at smaller firms and 85% at larger firms. KFF also found that 38% of covered workers at smaller firms were in <strong>level-funded</strong> plans, which combine a relatively small self-funded part with stop-loss insurance that limits the employer's costs.</p>

<h2>Why state rules may not apply</h2>
<p>KFF explains that ERISA, the federal law that governs most private employer benefit plans, "preempts" or prevents state law from applying to most self-insured group health plans. As a result, most state insurance laws, including state benefit mandates, don't apply to them.</p>
<p>State insurance departments say the same. New Hampshire's says the state does not regulate self-funded ERISA health plans and that their regulation rests with the U.S. Department of Labor. Texas says self-funded plans are regulated by federal law and are under the Labor Department's jurisdiction.</p>
<p>In practice, that can mean:</p>
<ul>
<li><strong>State coverage requirements</strong> (such as state laws on fertility care or autism therapy) may not apply. <a href="/guides/fertility-treatment-denied/">Example: fertility treatment</a>.</li>
<li><strong>Your state's external review program</strong> usually isn't the one you'll use. See below.</li>
<li><strong>A complaint to your state insurance department</strong> usually isn't the right route. <a href="/guides/state-insurance-department-complaint/">Who handles which complaints</a>.</li>
</ul>
<p>State law still generally applies to fully insured plans, which is why the difference matters.</p>

<h2>What still protects you</h2>
<p>Self-funded plans follow federal rules, and many of the most useful ones for a denial apply to them.</p>
<h3>Claims and appeals</h3>
<ul>
<li><strong>At least 180 days</strong> to file an appeal after a denial. Your plan documents may allow longer. <a href="/deadline/">Check your deadline</a>.</li>
<li><strong>Decision deadlines</strong> on appeal: 72 hours for urgent care, 30 days for care you haven't had yet, 60 days for care you've already received.</li>
<li><strong>Free copies</strong> of documents, records and other information relevant to your claim, if you request them. <a href="/guides/request-claim-file-and-criteria/">How to ask</a>.</li>
<li><strong>If the plan doesn't follow the rules</strong> strictly, you can be treated as having finished the internal appeal, which lets you move to the next step.</li>
</ul>
<p><a href="/guides/employer-plan-appeal/">How to appeal a job-based plan</a>.</p>

<h3>External review</h3>
<p>For most plans that aren't "grandfathered," you can ask for an independent external review after a final denial based on medical judgment. For self-funded private employer plans, the reviewer is usually an <strong>independent review organization (IRO)</strong> the plan has contracted with under federal rules. The plan must contract with <strong>at least three IROs</strong> and rotate cases among them, or assign them in another unbiased way. Some states let self-funded plans choose their state's program instead. Virginia, for example, lets some self-insured plans opt in to its external review. Your final denial letter must explain which process applies. <a href="/guides/external-review/">How external review works</a>.</p>

<h3>Other federal protections</h3>
<ul>
<li><strong>No Surprises Act:</strong> CMS lists employment-based group health plans, both self-funded and fully insured, among the coverage it protects. <a href="/guides/out-of-network-denial/">Surprise bills and out-of-network denials</a>.</li>
<li><strong>Mental health parity:</strong> the federal parity law applies to plans of employers with more than 50 employees, self-insured as well as fully insured. Plans of employers with 50 or fewer employees are exempt from this federal law. <a href="/guides/mental-health-parity-denial/">How to use parity rules</a>.</li>
<li><strong>ACA rules for group plans:</strong> no pre-existing condition exclusions, and, if the plan covers children, coverage for adult children up to age 26. KFF notes that self-insured plans must follow federal benefit design standards such as the limits on lifetime and annual dollar caps, and that non-grandfathered private plans must cover recommended preventive services with no cost sharing.</li>
</ul>

<h2>How to tell which kind you have</h2>
<ol>
<li><strong>Check your insurance card.</strong> Texas says a self-funded plan's card will say the plan is <em>administered by</em> the insurance company or HMO, and might say "ASO," meaning the company provides administrative services only.</li>
<li><strong>Read your plan documents,</strong> starting with the Summary Plan Description (SPD). The Department of Labor says the plan administrator must give you the SPD free of charge. Other plan documents are available on written request, free or for a copying fee.</li>
<li><strong>Ask HR or your benefits administrator:</strong> "Is our health plan fully insured or self-funded?" Texas suggests talking to the benefits administrator where you work.</li>
</ol>
<p>Some states have their own markers. In Texas, a card without "TDI" or "DOI" on it means the plan is self-funded. That's a Texas rule, so don't rely on it in other states.</p>

<h2>Government, church and level-funded plans</h2>
<ul>
<li><strong>Government employer plans</strong> (state, county, city, school district) generally aren't covered by ERISA, and neither are churches' plans for their own employees. CMS says self-funded, non-federal governmental plans must still provide internal claims appeals and external review, and some can use the federal HHS-run external review process. For these plans, Texas says to follow the complaint procedures in your plan's benefits booklet and other plan documents.</li>
<li><strong>Level-funded plans</strong> are partly self-funded. If you're not sure how your state treats yours, ask your state insurance department and the Department of Labor.</li>
</ul>

<h2>Where to get help</h2>
<ul>
<li><strong>U.S. Department of Labor, Employee Benefits Security Administration (EBSA):</strong> benefits advisors at <strong>1-866-444-3272</strong> or askebsa.dol.gov, where you can request help from a benefits advisor.</li>
<li><strong>Your state insurance department</strong> can tell you whether it regulates your plan, if you're not sure. <a href="/states/">Find your state's program</a>.</li>
<li><strong>Going to court:</strong> ERISA gives participants the right to sue for benefits. The Department of Labor says you normally must complete your plan's claim process before filing an action in court. That's a reason to file every appeal on time. This site doesn't give legal advice; talk to a lawyer about whether a lawsuit makes sense.</li>
</ul>
""",
"faq": [
("Does my state's insurance law apply to my employer's health plan?",
 "It depends on how the plan is funded. State insurance laws generally apply to fully insured plans. ERISA generally keeps state insurance laws, including benefit mandates, from applying to self-funded private employer plans."),
("How do I know if my health plan is self-funded?",
 "Check your card for 'administered by' or 'ASO,' read your Summary Plan Description, or ask HR whether the plan is fully insured or self-funded."),
("Can I get an external review if my plan is self-funded?",
 "Usually, yes, if the plan isn't grandfathered and the denial involves medical judgment. Self-funded private plans typically use an independent review organization the plan contracts with; the plan must use at least three and rotate cases among them. Your final denial letter explains the process."),
("Who do I complain to about a self-funded plan?",
 "The U.S. Department of Labor's Employee Benefits Security Administration: askebsa.dol.gov or 1-866-444-3272."),
("How common are self-funded plans?",
 "Very. KFF's 2026 Employer Health Benefits Survey found 71% of covered workers were in self-funded plans."),
],
"related": ['employer-plan-appeal', 'external-review', 'state-insurance-department-complaint'],
"sources": ['kff_ehbs2026', 'kff_regulation', 'tdi_fi_si', 'tdi_selffunded', 'nh_selffunded', 'ebsa_filing', 'cfr_2590_2719', 'dol_tr2011_02', 'va_scc_ext', 'cms_nsa_protections', 'dol_mhpaea_fs', 'dol_compliance_guide', 'dol_erisa', 'dol_planinfo', 'cms_nonfed_checklist', 'cms_ext'],
},
# ---------------------------------------------------------------------------
{
"slug": 'eob-vs-denial-letter',
"tags": ['start'],
"reviewed": ('2026-12-14', 'December 14, 2026'),
"title": 'EOB vs. Denial Letter: How to Tell the Difference (and What to Do)',
"h1": 'EOB vs. denial letter: how to tell the difference',
"desc": "An Explanation of Benefits isn't a bill, and it isn't always a denial letter either. How to read the EOB, spot a denial or partial payment, and know when your appeal clock may be running.",
"minutes": 7,
"short": "<p><strong>Short answer:</strong> An <strong>Explanation of Benefits (EOB)</strong> shows what your provider charged, what your plan paid, and what you may owe. It <strong>isn't a bill</strong>. A <strong>denial notice</strong> explains why the plan won't pay and how to appeal. Sometimes one document does both: if your EOB shows a claim was denied or only partly paid and includes appeal instructions, treat it as a denial and start counting your deadline. If you're not sure, call the plan and ask for the written denial notice.</p>",
"body": """
<h2>What an EOB is</h2>
<p>CMS describes an Explanation of Benefits as a statement that shows the total charges for your visit and how much your health plan covers. It says plainly: an EOB <strong>isn't a bill</strong>. Maryland's insurance regulator puts it the same way: the EOB is the insurer's explanation of how the costs of your care are split between you and the insurer.</p>
<p>A typical EOB shows:</p>
<ul>
<li><strong>Who and when:</strong> the patient, the plan, the provider, the date of care, and a <strong>claim number</strong>.</li>
<li><strong>Provider charges:</strong> what the provider billed.</li>
<li><strong>Allowed charges:</strong> what the provider will be paid under your plan.</li>
<li><strong>Paid by insurer:</strong> what the plan paid.</li>
<li><strong>What you owe</strong> (sometimes called the patient balance).</li>
<li><strong>Remark codes:</strong> short codes, usually two or three letters and numbers, explained at the bottom of the EOB.</li>
</ul>
<p>CMS says your bill from the provider shouldn't be higher than the patient balance on the EOB. If it is, talk to the provider. <a href="/guides/billing-coding-error-denial/">Billing errors and how to fix them</a>.</p>

<h2>What a denial notice is</h2>
<p>A denial notice (the formal name is "notice of adverse benefit determination") tells you the plan won't pay for, or cover, some or all of a service, and explains your rights. For job-based plans, federal rules say it must include:</p>
<ul>
<li>The specific reason or reasons for the denial.</li>
<li>The specific plan provisions the decision is based on.</li>
<li>Any additional information you'd need to send to fix the claim, and why.</li>
<li>The plan's appeal procedures and time limits, and your right to bring a lawsuit after an appeal.</li>
<li>For health plans, the internal rule, guideline or criterion relied on, or a statement that it's available free on request; and for medical necessity or "experimental" denials, an explanation of the clinical judgment, or a statement that it's available free on request.</li>
</ul>
<p>For job-based plans that aren't grandfathered and for Marketplace and other individual plans, the notice must also identify the claim (such as the date of service, the provider and the amount), give the <strong>denial code and its meaning</strong>, describe the standard the plan used, explain the internal appeal and external review processes, and tell you about any consumer assistance office that can help.</p>

<h2>When an EOB is the denial</h2>
<p>The two aren't always separate pieces of paper. Maryland's regulator says that if the insurer denies coverage or pays only part of a claim, the EOB includes instructions for filing a grievance or appeal. The Department of Labor notes that EOBs routinely show both the paid and unpaid parts of a claim, and it treats a <strong>partial payment</strong> as an adverse benefit determination that you can appeal.</p>
<p>So read every EOB for these signs:</p>
<ul>
<li>"Paid by insurer" is <strong>$0</strong>, or less than you expected for a covered service.</li>
<li>A line or code says "denied," "not covered," "not payable" or "not medically necessary."</li>
<li>There's a section about <strong>appeal rights</strong> or how to file a grievance.</li>
</ul>
<p>If you see any of these, treat the EOB as a denial until you know otherwise.</p>

<h2>Why it matters: your deadline</h2>
<p>Appeal deadlines usually run from when you receive the denial: for example, at least 180 days for job-based and Marketplace plans. If your EOB is the plan's denial notice, that clock may already be running. Write down the date on the EOB and the day it arrived, and <a href="/deadline/">check your deadline</a>. Don't wait for a separate letter that may never come.</p>

<h2>Medicare's versions</h2>
<ul>
<li><strong>Original Medicare: the Medicare Summary Notice (MSN).</strong> Medicare.gov says the MSN is a notice, not a bill. It lists the services billed to Medicare, what Medicare paid, and the most you may owe the provider. If a service was denied, Medicare suggests calling your provider's office first to make sure they sent the correct information, since they may be able to resubmit. To disagree with a decision, you can appeal: the last page of the MSN gives step-by-step directions. <a href="/guides/original-medicare-appeal/">How Original Medicare appeals work</a>.</li>
<li><strong>Medicare drug plans (Part D):</strong> your plan sends an EOB each month you fill a prescription, summarizing your drug claims and costs. Medicare.gov says to review it and contact your plan if you find mistakes. A drug denial at the pharmacy works differently. <a href="/guides/prescription-drug-denial/">Prescription drug denials</a>.</li>
<li><strong>Medicare Advantage:</strong> you can ask your plan for a reconsideration within 65 days of the date on its decision notice. Call the plan or check your Evidence of Coverage for how. <a href="/guides/medicare-advantage-appeal/">How Medicare Advantage appeals work</a>.</li>
</ul>

<h2>Medicaid</h2>
<p>A Medicaid managed care plan must send a written notice when it denies or limits a service. The notice has to explain the reason, your right to appeal, how to do it, and when you can keep getting services during the appeal. <a href="/guides/medicaid-appeal/">How to appeal a Medicaid plan denial</a>.</p>

<h2>What to do with an EOB that shows a denial</h2>
<ol>
<li><strong>Find the claim number, date of service and reason or code.</strong> <a href="/guides/how-to-read-a-denial-letter/">How to read the codes</a>.</li>
<li><strong>Call the provider's billing office</strong> if the reason looks like missing information or a coding mistake. A corrected claim may fix it without an appeal.</li>
<li><strong>Call the plan</strong> and ask: "Is this EOB your denial notice, or will you send a separate one? What's my appeal deadline?" Write down the date, the name of the person you spoke with, and the answer.</li>
<li><strong>Ask for the full reason in writing</strong> if the EOB only shows a code, along with the criteria the plan used. For many plans, you can also ask for the diagnosis and treatment codes and their meanings. <a href="/guides/request-claim-file-and-criteria/">How to ask</a>.</li>
<li><strong>Don't pay a disputed balance</strong> until you understand it, but don't ignore real bills either. Ask the provider to hold the account while you appeal.</li>
<li><strong>File the appeal</strong> before the earliest possible deadline. <a href="/guides/how-to-appeal-a-health-insurance-denial/">The six steps to appeal</a>.</li>
</ol>
<p>Had surgery at an in-network hospital? See <a href="/guides/out-of-network-bill-in-network-surgery/">out-of-network bills after in-network surgery</a>.</p>
""",
"faq": [
("Is an Explanation of Benefits a bill?",
 "No. CMS and state regulators say an EOB isn't a bill. It explains what the provider charged, what the plan paid, and what you may owe. Compare it with the provider's bill, which shouldn't be higher than the patient balance on the EOB."),
("Can I appeal based on an EOB?",
 "Yes, if it shows a claim was denied or only partly paid. The Department of Labor treats a partial payment by a job-based plan as a decision you can appeal. Call the plan to confirm the deadline and the appeals address."),
("Does my appeal deadline start from the EOB?",
 "It may. Deadlines usually run from when you receive the denial notice, and an EOB can be that notice if it includes the denial and appeal instructions. Count from the EOB to be safe."),
("What is a Medicare Summary Notice?",
 "It's Original Medicare's version of an EOB: a notice, not a bill, listing services billed to Medicare, what Medicare paid and the most you may owe. The last page explains how to appeal."),
],
"related": ['how-to-read-a-denial-letter', 'billing-coding-error-denial', 'how-to-appeal-a-health-insurance-denial'],
"sources": ['cms_eob', 'mia_eob', 'erisa_ecfr', 'dol_claims_faq', 'cfr_147136_ecfr', 'medicare_msn_page', 'medicare_partd_eob', 'cms_partc', 'cfr_438404', 'hcgov_internal'],
},
# ---------------------------------------------------------------------------
{
"slug": 'peer-to-peer-review',
"tags": ['reason:medical_necessity'],
"reviewed": ('2026-12-21', 'December 21, 2026'),
"title": 'Peer-to-Peer Review: How to Ask Your Doctor to Request One',
"h1": 'Peer-to-peer review: what it is and how to ask for one',
"desc": "A peer-to-peer review is a call between your doctor and the insurer's reviewer about a denial. How it works, which rules require it, what to give your doctor, and why you still need to watch your appeal deadline.",
"minutes": 7,
"short": "<p><strong>Short answer:</strong> A <strong>peer-to-peer review</strong> is a conversation between your doctor and a clinician who reviews requests for the plan. It can clear up a medical necessity or prior authorization denial without a full appeal. Your doctor's office has to ask for it, so call them <strong>the day you get the denial</strong>. Some states set a time limit for the plan to hold the call. It <strong>isn't an appeal</strong>, so keep your appeal deadline on the calendar and file on time either way.</p>",
"body": """
<h2>What a peer-to-peer review is</h2>
<p>When a plan denies care as not medically necessary, a reviewer has usually looked at paperwork, not at you. A peer-to-peer review lets the doctor who ordered the care talk directly with a clinician on the plan's side: what's wrong, what's been tried, and why this service is needed now.</p>
<p>It fits best when the denial turns on <strong>medical judgment</strong> or <strong>missing clinical details</strong>. It won't do much when the plan simply excludes the service, or when the problem is a billing mistake. For those, see <a href="/guides/not-covered-denial/">not covered</a> and <a href="/guides/billing-coding-error-denial/">billing and coding errors</a>.</p>
<p>You usually won't be on the call. Your job is to ask for it quickly, make sure your doctor has what they need, and protect your deadline.</p>

<h2>Is the plan required to offer one?</h2>
<p>It depends on your state and your plan. A December 2025 white paper from the National Association of Insurance Commissioners (NAIC), the group of state insurance regulators, counted <strong>26 jurisdictions</strong> with provisions for peer-to-peer processes in their prior authorization rules. The details vary a lot. Some examples:</p>
<ul>
<li><strong>Colorado:</strong> when a request for care that hasn't happened yet is denied, the provider can ask for a peer-to-peer conversation, orally or in writing. It must take place within <strong>5 calendar days</strong> of the carrier receiving the request.</li>
<li><strong>Maryland:</strong> if the provider believes a denial warrants immediate reconsideration, the reviewing company must let the provider speak by phone with the physician who made the decision, within <strong>24 hours</strong> of the provider asking.</li>
<li><strong>New York:</strong> if the reviewer denied the care without trying to discuss it with the provider who recommended it, that provider can request a reconsideration. Except for reviews of care already received, it must happen within <strong>one business day</strong> of the request.</li>
<li><strong>Texas:</strong> the call comes first. Before issuing a denial based on medical necessity, appropriateness, or the experimental or investigational nature of the care, the reviewing company must give the provider a reasonable opportunity to discuss the treatment plan with a physician.</li>
<li><strong>New Hampshire:</strong> a provider can request the review before the prior authorization decision, or after a denial but before a formal grievance is filed. It must be available within <strong>2 business days</strong> of the request.</li>
</ul>
<p>State insurance rules like these generally don't reach <a href="/guides/self-funded-employer-plans/">self-funded employer plans</a>. The federal claims rule for job-based plans spells out your appeal rights but doesn't mention peer-to-peer calls. Your plan may still offer them, so it's worth asking. Your <a href="/states/">state insurance department</a> can tell you what your state requires.</p>

<h2>Medicare</h2>
<ul>
<li><strong>Medicare Advantage:</strong> CMS guidance says plans <strong>may</strong> hold voluntary peer-to-peer discussions with the requesting or treating provider to gather more evidence on a prior authorization request. It also says plans shouldn't use those calls to push for substantive changes to a pending request. Once the plan has issued a denial, the formal route is a <strong>reconsideration</strong>. For care you haven't received yet, the physician treating you can request a standard reconsideration on your behalf after notifying you. The deadline is short: <strong>65 calendar days</strong> from the date on the denial notice. <a href="/guides/medicare-advantage-appeal/">How Medicare Advantage appeals work</a>.</li>
<li><strong>Original Medicare:</strong> most services don't need prior authorization, but a CMS test program called the <strong>WISeR Model</strong> began in January 2026 for selected services in six states: Arizona, New Jersey, Ohio, Oklahoma, Texas and Washington. Under it, a provider whose request isn't approved can resubmit it an unlimited number of times and can ask for a peer-to-peer review as part of the resubmission. If the claim is later denied, the usual <a href="/guides/original-medicare-appeal/">Medicare appeal rights</a> still apply.</li>
</ul>

<h2>How to ask for one</h2>
<ol>
<li><strong>Call your doctor's office right away.</strong> Ask for the person who handles prior authorizations or denials. Say: “My plan denied this. Can the doctor request a peer-to-peer review?”</li>
<li><strong>Call the plan yourself.</strong> Use the number on the denial and ask: “Do you offer a peer-to-peer review for this denial? What number should my doctor call? Is there a cutoff for requesting it, and does it have to happen before an appeal is filed?” Write down the date, the name of the person you spoke with, and the answers.</li>
<li><strong>Pass it on in writing.</strong> Send your doctor's office the denial letter, the reference number, the phone number and any cutoff date.</li>
<li><strong>Follow up.</strong> Check back in a day or two to see whether the call was scheduled, and afterward to find out what was said.</li>
</ol>
<p>The order can matter. In New Hampshire, for example, the review comes before a grievance is filed. Some states also fold these calls into their own reconsideration process, which is why it's worth asking the plan about timing on day one.</p>

<h2>What to give your doctor before the call</h2>
<p>These calls can be short. A one-page summary helps your doctor get to the point:</p>
<ul>
<li>The <strong>exact reason</strong> for the denial, copied word for word from the letter.</li>
<li>The <strong>guideline or criteria</strong> the plan used. <a href="/guides/request-claim-file-and-criteria/">How to request it</a>.</li>
<li>What you've <strong>already tried</strong>, with dates and results: medicines, therapy, other tests.</li>
<li>What's <strong>changed or getting worse</strong>, and what happens if you wait.</li>
<li>Any <strong>records the plan may not have</strong>, such as a recent scan or a specialist's note.</li>
</ul>
<p>Your doctor can also ask the reviewer some useful questions: Which requirement wasn't met? What document would change the decision? What's your specialty? In Texas, the discussion must cover the clinical basis for the decision and what documentation, if any, might lead to a different decision on appeal.</p>

<h2>A peer-to-peer review isn't an appeal</h2>
<p>This is where people get hurt. A phone call between doctors doesn't replace your written appeal, and you shouldn't assume it pauses your deadline.</p>
<ul>
<li>Colorado's rule says that if the conversation doesn't settle things, you can still appeal, and that you don't need to have the conversation before you ask for a review.</li>
<li>New York's law says nothing in that section stops the patient from starting an appeal.</li>
<li>Job-based plans must give you at least 180 days to appeal, counted from when you receive the denial. Medicare Advantage gives you less: 65 calendar days from the date on the notice. <a href="/deadline/">Check your deadline</a>.</li>
</ul>
<p>An appeal also gives you things a call may not. In a job-based plan, the appeal must be decided by someone who didn't make the first decision and doesn't work under that person. If the denial involved medical judgment, they must consult a health care professional with appropriate training and experience in that field of medicine.</p>
<p><strong>If it's urgent,</strong> don't wait on a callback. Ask for an <a href="/guides/urgent-expedited-appeal/">expedited appeal</a> at the same time.</p>

<h2>After the call</h2>
<ul>
<li><strong>If the denial is reversed,</strong> get the approval in writing: the approval number, the service, the dates it covers, and the provider or facility.</li>
<li><strong>If only part is approved,</strong> you can still appeal the rest.</li>
<li><strong>If the answer is still no,</strong> ask your doctor to write down who they spoke with, when, and what reason was given. Then build your appeal around that reason with a <a href="/guides/letter-of-medical-necessity/">letter of medical necessity</a> and the records the reviewer said were missing.</li>
<li><strong>If the plan upholds the denial on appeal,</strong> most job-based, Marketplace and other individual plans must offer an <a href="/guides/external-review/">independent external review</a>. You generally have four months from receiving the final denial to ask.</li>
</ul>
""",
"faq": [
("Can I request a peer-to-peer review myself?",
 "Usually your doctor or their office has to request it, because the conversation is between clinicians. You can call the plan to find out the phone number and any cutoff, then pass that to your doctor."),
("Does a peer-to-peer review count as an appeal?",
 "No. It's a conversation, not a formal appeal. Keep track of your appeal deadline and file on time even if a call is scheduled."),
("How long does the insurer have to hold the call?",
 "It depends on the state and plan. Colorado requires it within 5 calendar days of the request, and Maryland within 24 hours. Many plans set their own timing, so ask."),
("What if my doctor won't do a peer-to-peer call?",
 "You can still appeal. Ask the office for a letter of medical necessity and copies of your records instead, and send them with your written appeal before the deadline."),
],
"related": ['not-medically-necessary-denial', 'letter-of-medical-necessity', 'prior-authorization-denial'],
"sources": ['naic_pa', 'co_p2p', 'md_p2p', 'nh_p2p', 'ny_4903', 'tx_p2p', 'tdi_fi_si', 'erisa_lii', 'cms_cd_guidance', 'cfr_422578', 'cms_wiser_faq', 'medicare_compare', 'hcgov_external', 'cfr_147136_ecfr'],
},
# ---------------------------------------------------------------------------
{
"slug": 'out-of-network-bill-in-network-surgery',
"tags": ['reason:out_of_network'],
"reviewed": ('2026-12-21', 'December 21, 2026'),
"title": 'Out-of-Network Bill After In-Network Surgery? What to Do',
"h1": 'Out-of-network bill after surgery at an in-network hospital',
"desc": "Your hospital was in network, but the anesthesiologist, lab or assistant surgeon wasn't. When the No Surprises Act protects you, when a signed consent form counts, and how to fight the bill.",
"minutes": 7,
"short": "<p><strong>Short answer:</strong> If you have private insurance and had surgery at an <strong>in-network hospital or surgery center</strong>, out-of-network providers such as the anesthesiologist, radiologist, pathologist, lab or assistant surgeon generally <strong>can't bill you more than your in-network share</strong>, and a consent form can't change that. Another out-of-network provider, such as the surgeon, can bill you more only if you signed a proper federal consent form in advance. Compare the bill with your Explanation of Benefits, dispute it in writing, and call the No Surprises Help Desk at <strong>1-800-985-3059</strong>.</p>",
"body": """
<h2>Why this happens</h2>
<p>A single operation can bring bills from several providers: the hospital, the surgeon, an assistant surgeon, anesthesia, radiology, pathology and a lab. Each may have its own contract with your plan, or none. You chose an in-network hospital, but you probably didn't choose everyone who worked on your case.</p>
<p>The federal <strong>No Surprises Act</strong> covers this situation. It has applied since plan years beginning on or after January 1, 2022. This guide covers planned surgery at an in-network facility. For emergencies and the broader rules, see <a href="/guides/out-of-network-denial/">out-of-network denials and surprise bills</a>.</p>

<h2>Check that you're covered</h2>
<p>All of these should be true:</p>
<ul>
<li><strong>You have a job-based, Marketplace or other individual health plan.</strong> The No Surprises Act's rules don't apply to Medicare, Medicaid, CHIP, TRICARE, VA care or Indian Health Service coverage. They also don't cover short-term plans, health care sharing ministries, retiree-only plans, disease-specific policies such as cancer-only plans, hospital indemnity or accident-only policies, or standalone dental and vision plans.</li>
<li><strong>The facility was in network.</strong> The rule covers in-network hospitals, hospital outpatient departments, critical access hospitals and ambulatory surgical centers. It doesn't cover non-emergency care at a doctor's office.</li>
<li><strong>The service is one your plan covers.</strong> If the plan wouldn't have paid even in network, the problem is a coverage denial, not a surprise bill. <a href="/guides/not-covered-denial/">What to do about that</a>.</li>
</ul>
<p>The protection isn't limited to the operating room. A “visit” to the facility includes equipment and devices, telemedicine, imaging, lab work, and care before and after the operation, <strong>even if that provider wasn't at the facility</strong>. A sample sent from the hospital to an outside lab can count.</p>

<h2>Providers who can never ask you to give up protection</h2>
<p>For these services at an in-network facility, you're protected even if you signed something:</p>
<ul>
<li>Anesthesiology, pathology, radiology, neonatology and emergency medicine.</li>
<li>Assistant surgeons, hospitalists and intensivists.</li>
<li>Diagnostic services, including radiology and lab work.</li>
<li>Any service where no in-network provider was available at that facility to do it.</li>
</ul>
<p>The same goes for <strong>unforeseen, urgent needs</strong> that come up during your care. If a problem arises mid-surgery and another doctor is called in, an earlier consent form doesn't cover that.</p>

<h2>When a signed form does count</h2>
<p>Other out-of-network providers, such as the surgeon you picked, can bill you at out-of-network rates only if they gave you proper notice and you agreed in writing. To be valid:</p>
<ul>
<li><strong>Timing.</strong> If you scheduled at least 72 hours ahead, you must get the notice at least 72 hours before the service. If you scheduled within 72 hours, you must get it the day you made the appointment. If it's given on the day of the service, it must come at least 3 hours before.</li>
<li><strong>Separate.</strong> It must be physically separate from other documents, not buried in admission paperwork.</li>
<li><strong>Complete.</strong> It must say the provider is out of network, give a good-faith estimate of the charges, and say that consent is optional and you could use an in-network provider instead.</li>
<li><strong>Understandable.</strong> It must be offered in the 15 most common languages in the state or region. If yours isn't one of them and you can't understand the form, you need a qualified interpreter for the consent to count.</li>
<li><strong>Voluntary and signed.</strong> You must sign before the service, and you must get a copy.</li>
</ul>
<p>You can <strong>take back your consent</strong> in writing any time before you get the service. If the notice or consent didn't meet the rules, CMS says the protections apply as if you'd never signed.</p>
<p>One caution before surgery: a provider may refuse to treat you if you don't sign, unless state law says otherwise. If that happens, ask your plan for an in-network surgeon.</p>

<h2>What you should owe</h2>
<p>When you're protected, your plan has to:</p>
<ul>
<li>Charge you <strong>no more than your in-network cost sharing</strong> for the service.</li>
<li>Count what you pay toward your <strong>in-network deductible and out-of-pocket maximum</strong>.</li>
<li>Send the provider an initial payment or a notice of denial within 30 calendar days of getting the information it needs to decide the claim.</li>
</ul>
<p>The rest is between the plan and the provider. The provider can't bill you for it.</p>

<h2>Step by step: fighting the bill</h2>
<ol>
<li><strong>Wait for the Explanation of Benefits (EOB).</strong> If a bill arrives first, ask your plan whether the provider sent it a claim. <a href="/guides/eob-vs-denial-letter/">How to read an EOB</a>.</li>
<li><strong>Compare the two.</strong> Find the “what you owe” amount on the EOB and check whether it was worked out at in-network rates. If you can't tell, ask the plan: “Was this claim processed under the No Surprises Act?”</li>
<li><strong>If the bill is higher than the EOB amount,</strong> dispute it with the provider in writing. There's a sample below.</li>
<li><strong>If the EOB used out-of-network rates,</strong> the plan may have made the mistake. Ask it to reprocess the claim, and file a written internal appeal if it won't. For most private plans you have at least 180 days from when you receive the denial notice. <a href="/deadline/">Check your deadline</a>.</li>
<li><strong>Ask for a copy of any consent form</strong> the provider says you signed. Check the date and time, the estimate, and whether the service is on the “never” list above.</li>
<li><strong>File a complaint</strong> with the No Surprises Help Desk: 1-800-985-3059, or online at cms.gov/medical-bill-rights. The Help Desk can't force a provider to change its charges, but complaints are reviewed and sent to the right enforcement agency when appropriate.</li>
<li><strong>If the plan upholds its decision,</strong> ask for an <a href="/guides/external-review/">external review</a>. Disputes over whether the No Surprises Act applies qualify. You generally have four months from receiving the final decision to ask.</li>
</ol>
<p>If the bill has gone to collections, CMS suggests considering a complaint to the Consumer Financial Protection Bureau at 1-855-411-2372. Your state may have stronger protections too. <a href="/states/">Find your state insurance department</a>.</p>

<h2>Sample letter to the provider</h2>
<blockquote><p>Re: Patient [name], account number [number], date of service [date]</p>
<p>I received a bill for $[amount] for [anesthesia / radiology / lab / other] services connected with my surgery at [facility], which is in my health plan's network. I believe this bill is covered by the federal No Surprises Act (45 CFR 149.420), which bars billing me for more than my in-network cost sharing.</p>
<p>My plan's Explanation of Benefits, enclosed, shows my share as $[amount]. Please correct the balance to that amount. Please also put the account on hold and don't send it to collections while this is reviewed. If you believe I agreed to be billed at out-of-network rates, send me a copy of the signed notice and consent form, with the dates and times.</p>
<p>[Name, address, phone, date]</p></blockquote>

<h2>Before your next surgery</h2>
<ul>
<li>Ask the plan to confirm that <strong>both</strong> the facility and the surgeon are in network. Note the date and the name of the person you spoke with.</li>
<li>Read anything titled “Surprise Billing Protection Form” before you sign. That's the federal consent form, and it says you aren't required to sign.</li>
<li>If the surgery itself needs approval, make sure the authorization is in place. <a href="/guides/prior-authorization-denial/">Prior authorization denials</a>.</li>
</ul>
""",
"faq": [
("Can an anesthesiologist balance bill me if the hospital was in network?",
 "Generally no, if you have a job-based, Marketplace or other individual plan. The No Surprises Act limits you to in-network cost sharing for anesthesia at an in-network hospital or surgery center, and the anesthesiologist can't use a consent form to get around it."),
("I signed a form before surgery. Do I have to pay the out-of-network bill?",
 "Not necessarily. Consent never counts for services such as anesthesia, radiology, pathology, lab work or assistant surgeons. For other providers, the form must meet federal rules on timing, content and signature. Ask for a copy and check it."),
("Does the No Surprises Act apply if I have Medicare?",
 "No. Its billing protections are for job-based, Marketplace and other individual health plans. If you have Medicare, call 1-800-MEDICARE (1-800-633-4227) about a bill you don't understand."),
("Does this cover surgery at my doctor's office?",
 "No. For non-emergency care, the federal rule covers in-network hospitals, hospital outpatient departments, critical access hospitals and ambulatory surgical centers, not doctors' offices. Check whether your state has its own rules."),
],
"related": ['out-of-network-denial', 'eob-vs-denial-letter', 'external-review'],
"sources": ['cfr_149420', 'cfr_14930', 'usc_300gg132', 'cfr_2590716', 'cms_nsa_toolkit', 'cms_nsa_helping', 'cms_nsa_forms', 'dol_nsa', 'erisa_lii', 'hcgov_internal', 'cfr_147136'],
},
# ---------------------------------------------------------------------------
{
"slug": 'denial-codes-explained',
"tags": ['start'],
"reviewed": ('2026-12-21', 'December 21, 2026'),
"title": 'Denial Codes Explained: A Cheat Sheet for Patients (CARC)',
"h1": 'Denial codes explained: a cheat sheet for patients',
"desc": "What CO-50, PR-1, CO-97, OA-23 and other claim adjustment codes mean in plain language, who usually fixes each one, and what to do next.",
"minutes": 7,
"short": "<p><strong>Short answer:</strong> A code like <strong>CO-50</strong> has two parts. The <strong>letters</strong> say who is responsible for the unpaid amount: <strong>PR</strong> means the patient, and <strong>CO</strong> generally means it shouldn't be billed to you. The <strong>number</strong> says why the plan paid less or nothing. Some numbers are routine math (1, 2, 3 and CO-45), some are for the billing office to fix (16, 18, 252), and some are real denials you may want to appeal (50, 55, 96, 197, 204). Use the tables below to see which kind you have.</p>",
"body": """
<h2>Where these codes come from</h2>
<p>The numbers are <strong>Claim Adjustment Reason Codes</strong>, or CARCs. They're a national list kept by X12, a standards organization, and plans use them to tell providers how a claim was handled. Your provider's billing office can tell you which codes the plan sent. Your plan's own letter or Explanation of Benefits (EOB) may use different codes, with a key at the bottom. If so, use the plan's key, not this page.</p>
<p>X12 updates its code lists three times a year, and the official descriptions are short and technical. The meanings below are our plain-language versions. The official wording is linked in the sources.</p>

<h2>Start with the letters</h2>
<ul>
<li><strong>PR, Patient Responsibility:</strong> an amount that may be billed to you, typically a deductible or copay.</li>
<li><strong>CO, Contractual Obligation:</strong> the reduction comes from a contract between the plan and the provider, or from a regulation. CMS's manual says these amounts are generally a write-off for the provider and generally aren't billed to the patient.</li>
<li><strong>OA, Other Adjustment:</strong> used when no other group code fits.</li>
<li><strong>PI, Payor Initiated Reduction:</strong> a reduction started by the payer.</li>
</ul>
<p>For Medicare the rule is firm: CMS says people with Medicare may be billed <strong>only when group code PR is used</strong>. So if you're being billed for an amount marked CO, ask the billing office to explain why before you pay.</p>

<h2>Usually not a denial: routine math</h2>
<ul>
<li><strong>1:</strong> your deductible.</li>
<li><strong>2:</strong> your coinsurance (a percentage).</li>
<li><strong>3:</strong> your copay.</li>
<li><strong>45:</strong> the charge is more than the plan's allowed or contracted amount. With <strong>CO</strong>, that's usually the network discount and generally isn't billed to you. With <strong>PR</strong>, the plan is marking the difference as yours, which can happen with an out-of-network provider. Don't treat PR-45 as routine: <a href="/guides/out-of-network-denial/">check whether surprise billing rules protect you</a>.</li>
<li><strong>23:</strong> shows the effect of what another insurer already paid or adjusted.</li>
</ul>
<p>Apart from PR-45, there's usually nothing to appeal here unless the math is wrong. For example, the plan may have missed that you'd already met your deductible. If so, call the plan and ask it to reprocess the claim.</p>

<h2>Usually fixed by the billing office</h2>
<ul>
<li><strong>4:</strong> the procedure code doesn't match its modifier.</li>
<li><strong>11:</strong> the diagnosis doesn't match the procedure.</li>
<li><strong>16:</strong> the claim is missing information or has an error.</li>
<li><strong>18:</strong> an exact duplicate of another claim.</li>
<li><strong>29:</strong> the claim was filed too late. <a href="/guides/timely-filing-denial/">Timely filing denials</a>.</li>
<li><strong>97:</strong> the plan considers this service already included in the payment for another one (often called “bundled”).</li>
<li><strong>226:</strong> the plan asked the provider for information and didn't get it, or didn't get it in time.</li>
<li><strong>252:</strong> the plan needs an attachment or other document to decide the claim.</li>
</ul>
<p>Call the provider's billing office first, read them the code, and ask what they'll do and by when. <a href="/guides/billing-coding-error-denial/">How to get a billing error fixed</a>.</p>

<h2>Questions about your coverage</h2>
<ul>
<li><strong>22:</strong> another insurer may be responsible (coordination of benefits).</li>
<li><strong>26:</strong> the service was before your coverage started.</li>
<li><strong>27:</strong> the service was after your coverage ended.</li>
<li><strong>31:</strong> the plan can't match you to a member.</li>
<li><strong>109:</strong> the claim went to the wrong plan or contractor.</li>
<li><strong>227:</strong> the plan asked <strong>you</strong> for information and didn't get it, or it was incomplete. This one is yours to fix, so look for a letter or form you haven't answered.</li>
</ul>
<p>For 26, 27 and 31, check your member ID, name, date of birth and coverage dates with the plan. A typo or an old insurance card can be the whole problem.</p>
<p>For 22, tell each plan about the other. When you have two plans, the primary one processes the claim first, and the secondary one then handles what's left. If one of them is Medicare, report changes in your other insurance to the Benefits Coordination &amp; Recovery Center at 1-855-798-2627, and tell your providers too.</p>

<h2>Real denials you may want to appeal</h2>
<ul>
<li><strong>50:</strong> the plan doesn't consider the service medically necessary. <a href="/guides/not-medically-necessary-denial/">What to do</a>.</li>
<li><strong>55:</strong> the plan considers it experimental or investigational. <a href="/guides/experimental-investigational-denial/">What to do</a>.</li>
<li><strong>56:</strong> the plan says the treatment hasn't been proven effective.</li>
<li><strong>58:</strong> the plan says the care was given in the wrong kind of place, such as a hospital instead of an office.</li>
<li><strong>96:</strong> a non-covered charge. <a href="/guides/not-covered-denial/">What to do</a>.</li>
<li><strong>204:</strong> not covered under your current benefit plan.</li>
<li><strong>119:</strong> you've reached the benefit maximum for the period, such as a visit limit.</li>
<li><strong>151:</strong> the plan says the records don't support this many services, or this often.</li>
<li><strong>197:</strong> approval or notice was required and is missing. <a href="/guides/prior-authorization-denial/">What to do</a>.</li>
<li><strong>198:</strong> the care went beyond what was approved.</li>
<li><strong>242:</strong> the provider wasn't in network or wasn't your primary care provider. <a href="/guides/out-of-network-denial/">What to do</a>.</li>
<li><strong>288:</strong> a referral is missing.</li>
</ul>
<p>Even here, start with a call to the billing office. A 197 may mean the approval exists but its number was left off the claim. If it isn't a paperwork problem, move to a written appeal.</p>

<h2>Look for a remark code too</h2>
<p>Many reason codes come with a second code that adds detail, called a <strong>Remittance Advice Remark Code</strong>. They often start with M, MA or N. Codes 16, 96, 226, 227 and 252 are supposed to come with at least one, so ask for it if you don't see it. A few that matter to patients:</p>
<ul>
<li><strong>M51:</strong> a missing, incomplete or invalid procedure code.</li>
<li><strong>M76:</strong> a missing, incomplete or invalid diagnosis.</li>
<li><strong>N830:</strong> the claim was processed under federal or state surprise billing rules. Amounts marked OA, CO or PI can't be collected from you, and anything you paid above the PR amount must be refunded.</li>
<li><strong>N879:</strong> the provider got your consent for out-of-network billing, but consent isn't allowed for that service, so balance billing is prohibited. <a href="/guides/out-of-network-bill-in-network-surgery/">More on surprise bills after surgery</a>.</li>
</ul>

<h2>What to do with your code</h2>
<ol>
<li><strong>Write down the whole code,</strong> letters and number, plus any remark code, the claim number, and the amount next to it. One claim can have several codes.</li>
<li><strong>Match it to a group above.</strong></li>
<li><strong>Ask the plan for the full reason.</strong> For most job-based, Marketplace and other individual plans (not older “grandfathered” ones), a denial notice must include the denial code <strong>and its meaning</strong>, along with a description of the standard the plan used.</li>
<li><strong>Call the billing office</strong> if it looks like paperwork, and ask them to put your account on hold while they fix it.</li>
<li><strong>Note your appeal deadline now,</strong> even if the billing office says it will handle things. <a href="/deadline/">Work out your deadline</a>.</li>
<li><strong>Appeal in writing</strong> if the denial stands. Answer the plan's stated reason, not just the code. <a href="/guides/how-to-appeal-a-health-insurance-denial/">The six steps to appeal</a>.</li>
</ol>
<p>Stuck? Your <a href="/states/">state insurance department</a> can help with plans it regulates. For Medicare, call 1-800-MEDICARE (1-800-633-4227).</p>
""",
"faq": [
("What's the difference between CO and PR on a medical bill?",
 "PR means patient responsibility: an amount that may be billed to you, such as a deductible or copay. CO means contractual obligation: a reduction under the provider's contract or a regulation, which CMS says generally isn't billed to the patient."),
("What does CO-45 mean?",
 "The provider's charge is more than the plan's allowed or contracted amount. It's usually the network discount, not a denial. PR-45 is different: it marks the amount as your responsibility, so check whether surprise billing rules protect you before you pay."),
("What does CO-97 mean?",
 "The plan considers the service included in the payment for another service that was already processed. The provider's billing office can check whether it was coded correctly."),
("What does PR-204 mean?",
 "The plan says the service, equipment or drug isn't covered under your current benefit plan, and it has marked the amount as your responsibility. Check your plan documents and appeal if you think it should be covered."),
],
"related": ['how-to-read-a-denial-letter', 'billing-coding-error-denial', 'eob-vs-denial-letter'],
"sources": ['x12', 'x12_group', 'x12_rarc', 'x12_faq', 'cms_ch22', 'cms_remit', 'naic_using', 'medicare_cob', 'cfr_147136_ecfr'],
},
]
