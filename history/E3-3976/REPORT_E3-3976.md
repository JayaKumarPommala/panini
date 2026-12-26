# Pāṇini continuous research — E3-3976

2026-12-24. Continuation of E3-3972, not a new iteration.

11 new detailed records, 4 E1→E3 upgrades; 57 locally sourced dependency observations, 49 new distinct candidate endpoint pairs, 30 new graph pairs. 3976/3983 initial commentary; 711/3983 detailed; 0 full audits.


### 1.4.106 — प्रहासे च मन्योपपदे मन्यतेरुत्तम एकवच्च

- **padaccheda:** प्रहासे । च । मन्योपपदे । मन्यतेः । उत्तमः । एकवत् । च।
- **anvaya:** प्रहासे मन्योपपदे धातोः मध्यमः, मन्यतेः उत्तमः एकवत् च भवति।
- **inheritance:** मध्यमः (1.4.105); contextual उपपद
- **scope:** Person and number designations (1.4.101–102)
- **classification:** विधि
- **conditions:** Jesting context, accompanied by मन्यति (श्यन्-class); paired expression
- **operation:** Assign second person to other verb and first person singular to मन्यति
- **traditional_excerpt:** यत्र द्वौ मन्तारौ बहवो वा तत्रायमेकवद्भावो विधीयते
- **commentary:** Nyāsa distinguishes plural or dual thinkers where singular is genuinely imposed; class-specific citation excludes मनोति. Kāśikā describes reversal of the normal person allocation.
- **examples:** एहि मन्ये ओदनं भोक्ष्यसे
- **counterexamples:** सुष्ठु मन्यसे; एहि मनुषे रथेन यास्यामि
- **exceptions:** No application without jest or with distinct तानादि root.
- **precedence:** Special context overrides normal person allocation; full interactions pending
- **visibility:** No separate visibility restriction established
- **formalization:** E=Jest∧Cooccurs(manya); then person(other)=2, person(manya)=1, number(manya)=1.
- **computational_principle:** Correlated feature assignments across two verbs; grammatical number may differ from referent cardinality.
- **dependencies:** 1.4.105;1.4.101;1.4.102;1.4.107
- **variants:** Display numbered 1.4.105; Kāśikā header 1.4.106; मन्यौपपदे vs मन्योपपदे.
- **commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.4.105.htm
- **commentary_locator:** Kāśikā L25–26; Nyāsa L30–31
- **evidence_status:** Local lemma-aligned E3; not audited; examples not full derivations. Prior master text retained; not freshly collated.
- Additional sources: 


### 2.1.43 — कृत्यैरृणे

- **padaccheda:** कृत्यैः । ऋणे।
- **anvaya:** ऋणे नियोगे वा गम्यमाने सप्तम्यन्तं यत्प्रत्ययान्तेन सह समस्यते।
- **inheritance:** सप्तमी; अल्पशः per Nyāsa
- **scope:** 2.1.3 समासः; 2.1.4 सह सुपा; 2.1.11 विभाषा; 2.1.22 तत्पुरुषः
- **classification:** विधि
- **conditions:** Locative constituent and यत्-ending operand; debt or obligatory assignment
- **operation:** Authorize locative Tatpuruṣa compound
- **traditional_excerpt:** ऋणग्रहणं नियोगोपलक्षणार्थम्
- **commentary:** The commentators restrict कृत्य to यत् here, taking ऋण as indicative of obligatory assignment (नियोग), not just financial debt. Nyāsa offers a temporal locative explanation for मासदेयम्.
- **examples:** मासदेयम्; संवत्सरदेयम्; पूर्वाह्णगेयम्
- **counterexamples:** मासे देया भिक्षा
- **exceptions:** Mere prospective giving without obligation insufficient.
- **precedence:** Local restricted compounding within general optional scope
- **visibility:** No special visibility established
- **formalization:** E=Locative(x)∧YatEnding(y)∧Obligation(event); compound(x,y) locally allowed.
- **computational_principle:** Semantic obligation is distinct from mere futurity; inherited class may be narrowed.
- **dependencies:** 2.1.40;2.1.38;2.1.22;2.3.37
- **variants:** Electronic heading कृत्यैर्ऋणे vs master कृत्यैरृणे; numbering 2.1.42 vs 43.
- **commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.1.42.htm
- **commentary_locator:** Kāśikā L14–15; Nyāsa L19–20
- **evidence_status:** Local lemma-aligned E3; not audited; examples not full derivations. Prior master text retained; not freshly collated.
- Additional sources: 


### 3.3.41 — निवासचितिशरीरोपसमाधानेष्वादेश्च कः

- **padaccheda:** निवास-चिति-शरीर-उपसमाधानेषु । आदेः । च । कः।
- **anvaya:** निवासादिषु चिनोतेः घञ् भवति, धातोः आदेः ककारादेशश्च।
- **inheritance:** चेः 3.3.40; घञ् 3.3.18
- **scope:** 3.1.91 धातोः; 3.1.93 कृदतिङ्
- **classification:** विधि
- **conditions:** चि root with one of four semantic senses: residence, piled altar, body, collection into heap
- **operation:** Authorize घञ् and initial क substitution
- **traditional_excerpt:** राशीकरणम् उपसमाधानम्
- **commentary:** Kāśikā distinguishes deliberate heaping from merely a large quantity of wood; the two transformations are jointly prescribed.
- **examples:** चिखल्लिनिकायः; आकायम् अग्निं चिन्वीत; अनित्यकायः; गोमयनिकायः
- **counterexamples:** चयः; महान् काष्ठनिचयः
- **exceptions:** Quantity alone is not उपसमाधान.
- **precedence:** Specialized घञ् and initial substitution; full competition pending
- **visibility:** No special visibility established
- **formalization:** E=Root(ci)∧Sense∈{residence,pile/body of altar,body,heaping}; E→(Affix=ghañ, Initial=k).
- **computational_principle:** Joint output bundle conditioned by a semantic class, not simple literal substring.
- **dependencies:** 3.3.40;3.3.18;3.1.91
- **variants:** Kāśikā OCR राशीकरनम्; no Nyāsa on inspected page.
- **commentary_source:** https://sanskritdocuments.org/~sanskrit/learning_tools/sarvanisutrani/3.3.41.htm
- **commentary_locator:** Kāśikā L12–13; Laghu SK L17–19
- **evidence_status:** Local lemma-aligned E3; not audited; examples not full derivations. Prior master text retained; not freshly collated.
- Additional sources: 


### 4.2.34 — कालेभ्यो भववत्

- **padaccheda:** कालेभ्यः । भववत्।
- **anvaya:** कालविशेषवाचिभ्यः सास्य देवता इत्यर्थे भवार्थवत् प्रत्ययाः भवन्ति।
- **inheritance:** सास्य देवता 4.2.24
- **scope:** 4.1.76 तद्धिताः; 4.1.82 समर्थानां प्रथमाद्वा
- **classification:** अतिदेश / विधि
- **conditions:** Time-denoting base with deity relation, corresponding bhava prescription
- **operation:** Transfer matching affix prescription including base-specific qualification
- **traditional_excerpt:** ताभ्य एव प्रकृतिभ्यस्तेनैव विशेषणेन त एव प्रत्ययाः
- **commentary:** Nyāsa rejects transferring an arbitrary affix from one time expression to another. The वत् indicates preservation of all relevant similarity, including qualified base-affix correspondence.
- **examples:** मासिकम्; आर्धमासिकम्; सांवत्सरिकम्; वासन्तम्; प्रावृषेण्यम्
- **counterexamples:** Hypothetical ऋतु-authorized affix transferred indiscriminately to मुहूर्त (Nyāsa objection)
- **exceptions:** Not every deity; not every affix from every time base.
- **precedence:** Qualified transfer from bhava domain; not independent Cartesian combination
- **visibility:** No special visibility established
- **formalization:** R_deity={(b,a,q): (b,a,q)∈R_bhava ∧ Time(b) ∧ DeityMeaning}; preserve q, change semantic domain.
- **computational_principle:** Atideśa transfers a relation with its guards, not just a list of operations.
- **dependencies:** 4.2.24;4.3.11;4.3.16;4.3.17
- **variants:** Display 4.2.33 vs Kāśikā 4.2.34; corrupted Nyāsa characters.
- **commentary_source:** https://sanskritdocuments.org/~sanskrit/learning_tools/sarvanisutrani/4.2.33.htm
- **commentary_locator:** Kāśikā L12–13; Nyāsa L17–18
- **evidence_status:** Local lemma-aligned E3; not audited; examples not full derivations. Prior master text retained; not freshly collated.
- Additional sources: 


### 5.1.130 — हायनान्तयुवादिभ्योऽण्

- **padaccheda:** हायनान्त-युवादिभ्यः । अण्।
- **anvaya:** हायनान्तेभ्यो युवादिभ्यश्च भावकर्मणोः अण् प्रत्ययो भवति।
- **inheritance:** तस्य भावः 5.1.119; कर्मणि 5.1.124
- **scope:** 4.1.76 तद्धिताः; 4.1.82 समर्थानां प्रथमाद्वा
- **classification:** विधि / अपवाद
- **conditions:** Stem ends in हायन or belongs to युवादि; abstract property or action
- **operation:** Authorize अण्; preserve separate supplementary śrotriya operation
- **traditional_excerpt:** श्रोत्रियस्य यलोपश्च वाच्यः
- **commentary:** Kāśikā gives हायन-ending and listed bases. MB independently states घलोप in supplementary proposition 5698; Kāśikā and Bālamanoramā report यलोप and explain group deletion. Both readings retained.
- **examples:** द्वैहायनम्; त्रैहायनम्; यौवनम्; स्थाविरम्; supplementary श्रौत्रम्
- **counterexamples:** राजपुरुषत्वम् (Nyāsa on पुरुषासे, alternate display)
- **exceptions:** पुरुष group condition excludes compound; disputed group entries not canonicalized.
- **precedence:** अण् overrides age-based अञ्; supplementary deletion distinct
- **visibility:** Grouped deletion explanation involves स्थानिवद्भाव; full audit pending
- **formalization:** E=(EndsWith(hāyana)∨Member(yuvādi,witness))∧(Bhāva∨Karman). Supplementary Śrotriya branch separately keyed.
- **computational_principle:** Structural lexical predicates and versioned group memberships; source-specific alternative deletion notation.
- **dependencies:** 5.1.129;5.1.119;5.1.124;6.4.167;1.1.56
- **variants:** Shifted header; यलोप vs घलोप (MB); Gaṇapāṭha lists differ.
- **commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.1.130.htm
- **commentary_locator:** Kāśikā L12–13; Bālamanoramā L21–24; MB 5698
- **evidence_status:** Local lemma-aligned E3; not audited; examples not full derivations. Prior master text retained; not freshly collated.
- Additional sources: https://sa.wikisource.org/wiki/महाभाष्यम्/पञ्चमोऽध्यायः/प्रथमः_पादः; https://sa.wikisource.org/wiki/अष्टाध्यायी-गणपाठः; https://ashtadhyayi.com/ganapath?highlight=%E0%A4%B5%E0%A4%BF&scroll=ganapath-15&search=; https://www.ashtadhyayi.com/nyaas/18?scroll=nyaas-51115


### 6.1.213 — यतोऽनावः

- **padaccheda:** यतः । अनावः।
- **anvaya:** नौशब्दात् परं वर्जयित्वा यत्प्रत्ययान्तस्य द्व्यचः आदिरुदात्तः भवति।
- **inheritance:** आदिः 6.1.197; उदात्तः 6.1.159; द्व्यच् 6.1.205 per Kāśikā (repository omits)
- **scope:** Accent section
- **classification:** विधि / अपवाद
- **conditions:** Two-vowel यत्-ending formation, not from नौ
- **operation:** Initial udātta
- **traditional_excerpt:** द्व्यज्ग्रहणम् अनुवर्तते
- **commentary:** Kāśikā expressly inherits the two-vowel restriction although repository anuvṛtti omits it. Includes both kṛt and taddhita यत् examples; नौ excluded. Nyāsa links नाव्यम् to 6.1.79 and accent visibility of consonants.
- **examples:** चेयम् (display च इयम्); जेयम्; कण्ठ्यम्; ओष्ठ्यम्
- **counterexamples:** नाव्यम्; चिकीर्ष्यम्; ललाट्यम्
- **exceptions:** नौ and non-two-vowel formations excluded.
- **precedence:** Exception to 6.1.179 as commentary states
- **visibility:** Nyāsa invokes consonant nonexistence for accent purposes; exact interpretation pending
- **formalization:** E=Affix(yat)∧Vowels(qualified formation)=2∧Base≠nau; E→InitialUdātta.
- **computational_principle:** Inheritance of quantitative guard must not be lost in repository annotation.
- **dependencies:** 6.1.159;6.1.197;6.1.205;6.1.179;3.1.97;5.1.6;6.1.79;4.4.91
- **variants:** Header 6.1.207 vs 213; repository lacks द्व्यच्; damaged Nyāsa examples; initial example OCR.
- **commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.213.htm
- **commentary_locator:** Kāśikā L12–14; Nyāsa L18–19
- **evidence_status:** Local lemma-aligned E3; not audited; examples not full derivations. Fresh three electronic witnesses.
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt


### 6.1.214 — ईडवन्दवृशंसदुहां ण्यतः

- **padaccheda:** ईड-वन्द-वृ-शंस-दुहाम् । ण्यतः।
- **anvaya:** ईडादीनां ण्यत्प्रत्ययान्तस्य आदिरुदात्तः भवति।
- **inheritance:** आदिः 6.1.197; उदात्तः 6.1.159
- **scope:** Accent section
- **classification:** विधि / अपवाद
- **conditions:** Five specified roots and ण्यत् affix; वृङ् सम्भक्तौ in वार्यम्
- **operation:** Initial udātta
- **traditional_excerpt:** द्व्यनुबन्धकत्वात्
- **commentary:** Kāśikā says यत् citation does not encompass ण्यत् because the latter has two markers. Nyāsa identifies root-specific क्यप् restriction and traditional Dhātupāṭha citations.
- **examples:** ईड्यम्; वन्द्यम्; वार्यम्; शंस्यम्; दोह्या धेनुः
- **counterexamples:** वृञ् in क्यप् domain (commentary contrast; no independent surface counterexample supplied)
- **exceptions:** Do not extend to any root with same phonological spelling.
- **precedence:** Exception to तित् स्वरितम्; distinct from 6.1.213
- **visibility:** No independent visibility rule established
- **formalization:** E=RootID∈specified5∧AffixID=ṇyat; E→InitialUdātta.
- **computational_principle:** Marker-bearing affix identity controls citation membership; surface समानता insufficient.
- **dependencies:** 6.1.159;6.1.197;6.1.179;3.1.124;3.1.109;6.1.213
- **variants:** Header 6.1.208 vs 214; Dhātupāṭha numbering historical; शंस/शंसु noted.
- **commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.214.htm
- **commentary_locator:** Kāśikā L12–14; Nyāsa L18–19
- **evidence_status:** Local lemma-aligned E3; not audited; examples not full derivations. Fresh three electronic witnesses.
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt


### 6.1.215 — विभाषा वेण्विन्धानयोः

- **padaccheda:** विभाषा । वेणु-इन्धानयोः।
- **anvaya:** वेणोः इन्धानस्य च विभाषा आदिरुदात्तः भवति।
- **inheritance:** आदिः 6.1.197; उदात्तः 6.1.159
- **scope:** Accent section
- **classification:** विधि / विकल्प
- **conditions:** वेणु or इन्धान, with relevant derivational context; qualified comparison name overrides for वेणु
- **operation:** Optional initial udātta
- **traditional_excerpt:** इन्धाने सर्वथा अप्राप्तम् उदात्तत्वं पक्षे विधीयते
- **commentary:** वेणु has an existing initial accent from nit Uṇādi affix. इन्धान from चानश् otherwise has final accent; from शानच् a medial accent. Earlier 6.1.204 takes precedence for comparison-derived naming of वेणु, per Nyāsa.
- **examples:** वेणुः; इन्धानः (three accent patterns across histories)
- **counterexamples:** वेणुरिव वेणुः when used as a name
- **exceptions:** Comparison-name context not optional under earlier rule.
- **precedence:** पूर्वविप्रतिषेध 6.1.204; optionality from obligatory or unavailable initial accent
- **visibility:** Preserve derivational provenance for default accent
- **formalization:** O_initial(veṇu ordinary)={0,1}; O_initial(veṇu comparison name)={1}; O_initial(indhāna)={0,1}, but alternative accent depends on affix history.
- **computational_principle:** Binary operation authorization must not collapse distinct nonselected accent outputs.
- **dependencies:** 6.1.159;6.1.197;6.1.204;3.2.129;3.2.124;6.1.180;6.1.155;6.1.216
- **variants:** Header 6.1.209 vs 215; accent marks absent on repeated examples; historical Uṇādi numbering.
- **commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.215.htm
- **commentary_locator:** Kāśikā L12–13; Nyāsa L17; Uṇādi 3.38
- **evidence_status:** Local lemma-aligned E3; not audited; examples not full derivations. Fresh three electronic witnesses.
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt; https://avg-sanskrit.org/texts/उणादिप्रकरणम्/; https://ashtadhyayi.com/unaadi?highlight=%E0%A4%9A&scroll=unaadi-1026&search=


### 6.1.216 — त्यागरागहासकुहश्वठक्रथानाम्

- **padaccheda:** त्याग-राग-हास-कुह-श्वठ-क्रथानाम्।
- **anvaya:** त्यागादीनां विभाषा आदिरुदात्तः भवति।
- **inheritance:** विभाषा 6.1.215; आदिः 6.1.197; उदात्तः 6.1.159
- **scope:** Accent section
- **classification:** विधि / विकल्प
- **conditions:** Six specified formations; derivational categories differ
- **operation:** Optional initial udātta
- **traditional_excerpt:** एते घञन्ताः
- **commentary:** Kāśikā distinguishes first three as घञ्-ending, remaining three as पचाद्यच्-ending. First group retains final accent by 6.1.153 in the other branch. No complete accents recovered from electronic display.
- **examples:** त्यागः; रागः; हासः; कुहः; श्वठः; क्रथः
- **counterexamples:** Nonlisted base (model contrast, not traditional example)
- **exceptions:** No automatic extension to related roots.
- **precedence:** Local optional initial accent; prior final accent for घञ् subgroup
- **visibility:** No independent visibility rule established
- **formalization:** L={tyāga,rāga,hāsa,kuha,śvaṭha,kratha}; E=Member(L); select initial accent or derivation-specific default.
- **computational_principle:** Lexical enumeration may span heterogeneous derivational groups; retain default per member.
- **dependencies:** 6.1.215;6.1.197;6.1.159;6.1.153
- **variants:** Header 6.1.210 vs 216; तयागः typo; Nyāsa damaged श्वठ heading; accents absent.
- **commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.216.htm
- **commentary_locator:** Kāśikā L12–14; damaged Nyāsa L18–19
- **evidence_status:** Local lemma-aligned E3; not audited; examples not full derivations. Fresh three electronic witnesses.
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt


### 7.2.32 — अपरिह्वृताश्च

- **padaccheda:** अपरिह्वृताः । च।
- **anvaya:** छन्दसि अपरिह्वृताः इति निपात्यते, ह्रु आदेशो न भवति।
- **inheritance:** छन्दसि 7.2.31; न इट् 7.2.8; निष्ठायाम् 7.2.14
- **scope:** 6.4.1 अङ्गस्य
- **classification:** निपातन / प्रतिषेध
- **conditions:** Specific Vedic attested plural fixed form
- **operation:** Suppress ह्रु substitution from preceding rule; preserve other applicable conditions
- **traditional_excerpt:** ह्रु इत्येतस्यादेशस्याभावो निपात्यते
- **commentary:** Kāśikā fixes absence of preceding substitution. Nyāsa and Padamañjarī explain plural wording as restriction to attested plural. RV independently confirms form.
- **examples:** अपरिह्वृताः सनुयाम वाजम्
- **counterexamples:** Other numbers per Nyāsa; electronic examples corrupted
- **exceptions:** Do not generalize fixed plural to other number contexts.
- **precedence:** Local exception to 7.2.31
- **visibility:** Specific substitution disabled, not arbitrary rollback
- **formalization:** E=Vedic∧QualifiedFixedPlural; E→Block(substitution_7.2.31).
- **computational_principle:** Exception can inhibit a single operation, preserving other derivational conditions.
- **dependencies:** 7.2.31;7.2.8;7.2.14;1.4.102
- **variants:** Nyāsa ह्यु and corrupted other-number examples; SK अपह्वृताः vs RV अपरिह्वृताः.
- **commentary_source:** https://sanskritvidya.com/panini/7/2/32
- **commentary_locator:** Kāśikā L95–97; Nyāsa L103–104; Padamañjarī L106–108; RV 1.100.19
- **evidence_status:** Local lemma-aligned E3; not audited; examples not full derivations. Prior master text retained; not freshly collated.
- Additional sources: https://vmlt.in/rigveda/01/100/19


### 8.3.108 — सनोतेरनः

- **padaccheda:** सनोतेः । अनः।
- **anvaya:** छन्दसि पूर्वपदात् निमित्तात् अनकारान्तस्य सनोतेः सस्य मूर्धन्यादेशो भवति।
- **inheritance:** सः 8.3.56; छन्दसि 8.3.105; पूर्वपदात् 8.3.106
- **scope:** 8.2.1 पूर्वत्रासिद्धम्; 8.2.108 संहितायाम्; 8.3.55; 8.3.57
- **classification:** नियम / विधि
- **conditions:** Vedic, root san without n, qualified preceding-word trigger
- **operation:** Retroflex s to ṣ; restrict prior rule in relevant domain
- **traditional_excerpt:** पूर्वपदादित्येव सिद्धे नियमार्थमिदम्
- **commentary:** Kāśikā treats this as restrictive because preceding rule already provides operation. MB considers redundancy and alternative counterexamples involving सवनादि, causative or noncausative desiderative. RV Saṃhitā गोषा/नृषा vs Padapāṭha गोऽसाः/नृऽसाः confirmed.
- **examples:** गोषाः; नृषाः
- **counterexamples:** गोसनिम्; सिसानयिषति; सिसनीः (competing traditional contrasts)
- **exceptions:** Alternative accounts of the restrictive purpose retained.
- **precedence:** Restricts 8.3.106 in qualified domain; not a universal ban
- **visibility:** Tripādī; full causal visibility audit pending
- **formalization:** E=Vedic∧Root(san)∧NoN∧QualifiedTrigger; E→ṣatva. Rival analyses of excluded cases not collapsed.
- **computational_principle:** A rule can be a restriction on an already authorized operation; preserve its distinct justification.
- **dependencies:** 8.3.106;8.3.105;8.3.56;8.3.55;8.3.57;8.2.1;8.2.108
- **variants:** Alternate numbering 8.3.106; competing examples; no independently verified Atharvaveda counterexample.
- **commentary_source:** https://sanskritvidya.com/hi/panini/8/3/108
- **commentary_locator:** Kāśikā L98–100; Mahābhāṣya L105–106; RV 9.2.10
- **evidence_status:** Local lemma-aligned E3; not audited; examples not full derivations. Prior master text retained; not freshly collated.
- Additional sources: https://vmlt.in/rigveda/09/002; https://ashtadhyayi.github.io/sutra-details/?sutra=8.3.108

## Supporting corpus
- Mahābhāṣya / Vārttika 5.1.130 / display 5698: अण्प्रकरणे श्रोत्रियस्य घलोपश्च. Independent electronic Mahābhāṣya passage; compare यलोप in Kāśikā; manuscript not checked. https://sa.wikisource.org/wiki/महाभाष्यम्/पञ्चमोऽध्यायः/प्रथमः_पादः
- Gaṇapāṭha युवादि 154 / 168: युवन् स्थविर होतृ यजमान कमण्डलु; differing lists and पुरुषासे. Additional witnesses compared locally; group reconciliation incomplete. https://sa.wikisource.org/wiki/अष्टाध्यायी-गणपाठः; https://ashtadhyayi.com/ganapath?highlight=%E0%A4%B5%E0%A4%BF&scroll=ganapath-15&search=
- Uṇādi Pañcapādī 3.38: अजिवृरीभ्यो निच्च. Independent electronic witness; णु; वेणुः example. https://avg-sanskrit.org/texts/उणादिप्रकरणम्/
- Ṛgveda 1.100.19: अपरिह्वृताः सनुयाम वाजम्. Saṃhitā occurrence confirmed; plural attestation only. https://vmlt.in/rigveda/01/100/19
- Ṛgveda 9.2.10: गोषा इन्दो नृषा असि; गोऽसाः / नृऽसाः. Saṃhitā and Padapāṭha compared; occurrence not derivation. https://vmlt.in/rigveda/09/002
- Mahābhāṣya 8.3.108: पूर्वपदादित्येव सिद्धम्. Aligned electronic commentary; competing restrictions, not full āhnika audit. https://ashtadhyayi.github.io/sutra-details/?sutra=8.3.108
- Dhātupāṭha 6.1.214 commentary citations: ईड स्तुतौ; वदि अभिवादनस्तुत्योः; वृङ् सम्भक्तौ; शंस स्तुतौ; दुह प्रपूरणे. Nyāsa-reported historical IDs 1667,11,1509,728,1014; not independently authenticated this run. https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.214.htm

## Limitations
Fresh three-witness collation only 6.1.213–216; other master original text unchanged. 6.1.213 repository omits the explicit Kāśikā two-vowel inheritance. No independent Dhātupāṭha or Māheśvara collation. 5.1.130 घलोप/यलोप variant unresolved. Vedic citations establish occurrences, not proofs. Abstract relation test is synthetic, not linguistic validation. No full scholarly audits; R1–R4 unmodified and not revalidated. Implementation suspended.

Next: 1.4.107, 2.1.44, 3.3.42, 4.2.35, 5.1.131, 6.1.217–220, 7.2.33, 8.3.109 (verify master availability). Remaining E1: 6.1.217, 6.1.218, 6.1.219, 6.1.220, 6.1.221, 6.1.222, 6.1.223
