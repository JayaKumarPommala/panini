# E3-3968 — continuous textual research

2026-12-24. Predecessor E3-3964: all 26 archive entries CRC and byte comparison passed.

11 detailed examinations; 4 E1→E3 upgrades; 50 new candidate dependency records; 22 new graph endpoint pairs. 3983 master identifiers and original Sanskrit unchanged. No full audit.

## 1.4.104 — विभक्तिश्च

**padaccheda:** विभक्तिः । च

**anvaya:** सुपस्तिङश्च त्रीणि त्रीणि विभक्तिसंज्ञानि च भवन्ति।

**inheritance:** तिङः, त्रीणि त्रीणि 1.4.101; सुपः 1.4.103

**scope:** 1.4.1

**classification:** संज्ञा

**conditions:** Qualified sup or tiṅ inventory member/triad, depending on consuming rule

**operation:** Assign विभक्ति without erasing existing person/number labels

**traditional_excerpt:** चकारः पुरुषादिसंज्ञासमावेशार्थः।

**commentary:** Kāśikā groups sup and tiṅ in triplets; Nyāsa gives coexisting labels as purpose of ca, and 1.3.4 as practical consumer. Bālamanoramā illustrates rāmebhyaḥ and bhavāma: absent vibhakti designation the it-prohibition would fail. Group versus individual scope remains open in Bhāṣya.

**examples:** पठतः; पुरुषान्; रामेभ्यः; भवाम

**counterexamples:** No traditional counterexample independently established; synthetic destructive overwrite excluded

**exceptions:** Mahābhāṣya indexed debate over triad inheritance; full argument not retrieved

**precedence:** ca explicitly permits coexistence under single-designation scope; no blanket priority

**visibility:** No distinct visibility rule verified

**dependencies:** 1.4.1;1.4.101;1.4.103;1.3.4;7.2.84

**variants:** SD individual page misnumbered 1.4.103; complete text, GRETIL and repository identify 1.4.104.

**formalization:** L(x)←L(x)∪{vibhakti}; for a consumer of 1.3.4, test Vibhakti(x) before deleting terminal t/u/s/m markers (exact pratyāhāra scope requires audit).

**computational_principle:** Independent label coexistence protects later operations; do not overwrite number/person.

**evidence_status:** Fresh bounded traditional commentary; Sanskrit anvaya and formal model editorial; no complete audit. Fresh three-witness original collation only for four chapter 6 upgrades.

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.4.103.htm

**commentary_locator:** L22–40; lemma 1.4.104; shifted page label

**additional_sources:** 

## 2.1.41 — सिद्धशुष्कपक्वबन्धैश्च

**padaccheda:** सिद्ध-शुष्क-पक्व-बन्धैः । च

**anvaya:** सप्तम्यन्तं सिद्धशुष्कपक्वबन्धैः सह समस्यते, तत्पुरुषश्च भवति।

**inheritance:** सप्तमी from 2.1.40

**scope:** समास, सुप्सुपा, विभाषा, तत्पुरुष

**classification:** विधि

**conditions:** Locative nominal and one of four specified partners

**operation:** Authorize tatpuruṣa compounding

**traditional_excerpt:** बहुलग्रहणस्यैवायमुदाहरणप्रपञ्चः।

**commentary:** Four stated partners elaborate preceding bahulam. Two examples for each: geographical accomplishment, drying in sun/shade, cooking in pot, binding to wheel. Do not infer obligatory application from enumeration.

**examples:** सांकाश्यसिद्धः; काम्पिल्यसिद्धः; आतपशुष्कः; छायाशुष्कः; स्थालीपक्वः; कुम्भीपक्वः; चक्रबन्धः

**counterexamples:** No explicit local negative example retrieved; hypothetical wrong case not sufficient

**exceptions:** Other partners not authorized by this rule alone

**precedence:** Kāśikā treats as examples of earlier बहुल; Bālamanoramā notes absence from शौण्डादि

**visibility:** No special visibility established

**dependencies:** 2.1.32;2.1.40;2.1.22;2.1.11

**variants:** SD individual URL returns ध्वाङ्क्षेण क्षेपे (2.1.42); excluded. Existing source spelling सांकाश्य/साङ्काश्य retained as variant.

**formalization:** Eligible(x,y)=Locative(x) ∧ y∈{siddha,śuṣka,pakva,bandha}; local authorization only, not universal acceptance.

**computational_principle:** Explicit instances can elaborate a broad attestation rule without granting unbounded closure.

**evidence_status:** Fresh bounded traditional commentary; Sanskrit anvaya and formal model editorial; no complete audit. Fresh three-witness original collation only for four chapter 6 upgrades.

**commentary_source:** https://www.ashtadhyayi.com/kashika/6

**commentary_locator:** Kāśikā lemma 2.1.41; SD numeric page actually 2.1.42

**additional_sources:** ['https://sanskritvidya.com/hi/panini/2/1/41', 'https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.1.41.htm']

## 3.3.39 — व्युपयोः शेतेः पर्याये

**padaccheda:** वि-उपयोः । शेतेः । पर्याये [research segmentation]

**anvaya:** व्युपयोः शेतेः पर्याये घञ् भवति। [research reconstruction]

**inheritance:** घञ् 3.3.16

**scope:** प्रत्ययः 3.1.1; धातोः 3.1.91; भावे 3.3.18 / अकर्तरि च कारके संज्ञायाम् 3.3.19 (scope candidates)

**classification:** विधि/अपवाद

**conditions:** vi or upa + śī in turn-taking meaning

**operation:** select घञ्

**traditional_excerpt:** पर्यायोऽनुपात्यय एव

**commentary:** Nyāsa asks why repeat paryāya if anupātyaya is inherited; explicit wording blocks a competing parimāṇa prescription even where extent is intended. Kāśikā supplies service to king in turn and non-turn contrasts.

**examples:** तव विशायः; तव राजोपशायः

**counterexamples:** विशयः; उपशयः

**exceptions:** Nyāsa: explicit पर्याय overrides competing prescription even when an extent sense is intended

**precedence:** Nyāsa: explicit पर्यायग्रहणं बाधकबाधनार्थम्; full proof pending

**visibility:** Not established in this local examination; pending.

**dependencies:** 3.3.38;3.3.16;3.3.20

**variants:** No separate s discrepancy observed.

**formalization:** E=Prefix∈{vi,upa}∧Root(śī)∧Turn; in qualified extent overlap use gh-añ per Nyāsa; not a global override.

**computational_principle:** Explicit semantic condition can override a competing general operation even where meanings overlap.

**evidence_status:** Fresh bounded traditional commentary; Sanskrit anvaya and formal model editorial; no complete audit. Fresh three-witness original collation only for four chapter 6 upgrades.

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.3.39.htm

**commentary_locator:** L12–19

**additional_sources:** 

## 4.2.32 — द्यावापृथिवीशुनासीरमरुत्वदग्नीषोमवास्तोष्पतिगृहमेधाच्छ च

**padaccheda:** द्यावापृथिवी-शुनासीर-मरुत्वत्-अग्नीषोम-वास्तोष्पति-गृहमेधात् । छ । च ।

**anvaya:** द्यावापृथिव्यादिभ्यः सास्य देवतेत्यर्थे छः यच्च प्रत्ययौ भवतः।

**inheritance:** सा अस्य देवता 4.2.24; यत् 4.2.31; तद्धिताः 4.1.76; प्राग्दीव्यतोऽण् 4.1.83

**scope:** सा अस्य देवता 4.2.24; यत् 4.2.31; तद्धिताः 4.1.76; प्राग्दीव्यतोऽण् 4.1.83

**classification:** विधि

**conditions:** One of six listed bases in deity relation

**operation:** Authorize either cha or yat per base

**traditional_excerpt:** अणो ण्यस्य च अपवादः।

**commentary:** Kāśikā licenses cha and inherited yat. Nyāsa explicitly distinguishes the default ṇya for vāstoṣpati versus aṇ for other bases. Bālamanoramā gives competing deity interpretation for vāstoṣpati, Rudra vs Indra, and agnīṣomya spelling. Source cross-references 6.3.28/25/26 differ by one from master lemmas 6.3.29/26/27.

**examples:** द्यावापृथिवीयम्/द्यावापृथिव्यम्; अग्नीषोमीयम्/अग्नीषोम्यम्; गृहमेधीयम्/गृहमेध्यम्

**counterexamples:** Other base or non-deity relationship not authorized here (analytical)

**exceptions:** Exception to aṇ or ṇya depending on base; not unrestricted Cartesian product outside the six bases.

**precedence:** Exception to aṇ or ṇya depending on base; not unrestricted Cartesian product outside the six bases.

**visibility:** Full visibility audit pending

**dependencies:** 4.2.24;4.2.31;4.1.83;4.1.85;6.3.29;6.3.26;6.3.27;8.3.82

**variants:** SD hyphen and shifted references; अग्नीशोम्यम् in Kāśikā vs अग्निषोम्यम् in Bālamanoramā; preserved, not normalized; deity alternatives not conflated.

**formalization:** For b∈SixBases and deity relation, A(b)={cha,yat}; Default(b)=ṇya if vāstoṣpati else aṇ (local explanation). 12 licensed pairings, not 12 proven surface forms.

**computational_principle:** A shared specialized operation can displace different default operations for different lexical operands.

**evidence_status:** Fresh bounded traditional commentary; Sanskrit anvaya and formal model editorial; no complete audit. Fresh three-witness original collation only for four chapter 6 upgrades.

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.2.32.htm

**commentary_locator:** L12–22; shifted Nyāsa header

**additional_sources:** 

## 5.1.128 — पत्यन्तपुरोहितादिभ्यो यक्

**padaccheda:** पत्यन्त-पुरोहितादिभ्यः । यक्

**anvaya:** पत्यन्तात् प्रातिपदिकात् पुरोहितादिभ्यश्च भावे कर्मणि वा यक् प्रत्ययो भवति।

**inheritance:** तस्य भावः 5.1.119; कर्मणि च 5.1.124

**scope:** तद्धिताः; समर्थानां प्रथमाद्वा; आ च त्वात्; nominal base

**classification:** विधि

**conditions:** Base ending in pati or qualified purohitādi membership; bhāva or karman meaning; rājan member only outside compound for special route

**operation:** Authorize यक्; later ṭi deletion in rājan; do not conflate accent with alternative route

**traditional_excerpt:** राजासे

**commentary:** Nyāsa distinguishes pati-ending stems and purohitādi, with yaK overriding aṇ, ṣyañ or tvatal depending on base. Ganasūtra rājā ase restricts rajan to noncompound context; rājya vs ādhirājya illustrated. Nyāsa expressly rejects ordered pairing of two base classes with bhāva and karman.

**examples:** सैनापत्यम्; गार्हपत्यम्; प्राजापत्यम्; पौरोहित्यम्; राज्यम्

**counterexamples:** आधिराज्यम् (ṣyañ branch per Nyāsa)

**exceptions:** राजासे group proposition excludes compound rajan from this yaK branch; independent Gaṇapāṭha witness not retrieved

**precedence:** Base-specific default displacement; no universal suffix priority

**visibility:** No special asiddha established; accent may differ by affix

**dependencies:** 5.1.119;5.1.124;5.1.127;4.1.83

**variants:** SD Nyāsa header पत्यन्तपुरुहितादि; group list राजासे; retain separate supplementary layer.

**formalization:** Eligible(b,m)=((EndsPati(b)∨Purohitādi(b))∧m∈{bhāva,karman})∧¬(RajEnding(b)∧Compound(b)) for rajan branch; do not generalize exclusion to others.

**computational_principle:** Set-membership, suffix predicate and compound exclusion are distinct guards; defaults vary per base; cross-product rather than zip.

**evidence_status:** Fresh bounded traditional commentary; Sanskrit anvaya and formal model editorial; no complete audit. Fresh three-witness original collation only for four chapter 6 upgrades.

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.1.128.htm

**commentary_locator:** L12–36; lemma match; shifted heading

**additional_sources:** 

## 6.1.207 — आशितः कर्ता

**padaccheda:** आशितः । कर्ता

**anvaya:** कर्तृवाची आशितशब्द आद्युदात्तो भवति।

**inheritance:** उदात्तः 6.1.159; आदिः 6.1.197

**scope:** Accent section; complete endpoint audit pending

**classification:** विधि / अपवाद

**conditions:** आशित denotes agent; object not intended in cited derivation

**operation:** Initial udātta

**traditional_excerpt:** आशितशब्दः कर्तृवाचि आद्युदात्तो भवति।

**commentary:** Kāśikā distinguishes agent (ā + aś, kta with object not intended) from patient and event. Nyāsa refers to aś bhojane and kta prescriptions. The displaced accent rule थाथघञ् is master 6.2.144; SD cites 6.2.143.

**examples:** आशितो देवदत्तः

**counterexamples:** आशितमन्नम् (patient); आशितं देवदत्तेन (event)

**exceptions:** Non-agent uses excluded locally

**precedence:** Displaces थाथघञ् accent in qualified domain

**visibility:** No special visibility rule established

**dependencies:** 6.1.197;6.1.159;3.4.72;3.4.70;3.3.114;6.2.144

**variants:** Three originals align; SD shifted header and cross-reference; alternative indexed Kāśikā 6.2.144.

**formalization:** E=Lemma(āśita)∧AgentMeaning; Accent(first)=udātta when E; no local authorization for Patient/Event.

**computational_principle:** Semantic role is a typed guard for accent; the same unaccented stem does not suffice.

**evidence_status:** Fresh bounded traditional commentary; Sanskrit anvaya and formal model editorial; no complete audit. Fresh three-witness original collation only for four chapter 6 upgrades.

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.207.htm

**commentary_locator:** L12–19; lemma 6.1.207, header 6.1.201

**additional_sources:** ['https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'https://ashtadhyayi.com/kashika/22?scroll=kashika-61122', 'https://ashtadhyayi.com/dhatu/9.59']

## 6.1.208 — रिक्ते विभाषा

**padaccheda:** रिक्ते । विभाषा

**anvaya:** रिक्तशब्दे विभाषा आदिरुदात्तो भवति।

**inheritance:** आदिः 6.1.197; उदात्तः 6.1.159

**scope:** Accent section

**classification:** विधि / विकल्प

**conditions:** rikta; separate naming guard under 6.1.205

**operation:** Optional initial udātta except obligatory under named case

**traditional_excerpt:** परशब्दस्येष्टवाचित्वात्

**commentary:** Kāśikā gives optional initial udātta for rikta, but mandatory initial accent when it is a name under 6.1.205. Nyāsa explicitly invokes pūrvavipratiṣedha, explaining para as intended, not simply later. English Vasu display says this rule debars 6.1.205, opposite to Sanskrit commentary.

**examples:** रिक्तो घटः; रिक्तः (name)

**counterexamples:** Name use is not optional under traditional account

**exceptions:** Naming qualification 6.1.205

**precedence:** पूर्वविप्रतिषेध per Kāśikā/Nyāsa; earlier wins locally

**visibility:** No specific visibility rule verified

**dependencies:** 6.1.197;6.1.205;1.4.2;6.1.159

**variants:** SD header 6.1.202 and cites 6.1.199; alternate aligns 6.1.205. Vasu English display reverses priority; not adopted.

**formalization:** If rikta AND designation AND guards(6.1.205), initial={1}; if rikta and ordinary use, initial={0,1}. Other branches not audited.

**computational_principle:** Priority can favor an earlier rule in a specific overlap; numeric order is not a complete conflict policy.

**evidence_status:** Fresh bounded traditional commentary; Sanskrit anvaya and formal model editorial; no complete audit. Fresh three-witness original collation only for four chapter 6 upgrades.

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.208.htm

**commentary_locator:** L12–19; alternate Nyāsa confirms master 6.1.205

**additional_sources:** ['https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'https://www.ashtadhyayi.com/nyaas/22?scroll=nyaas-61095', 'https://brijs.github.io/ashtadhyayi-explorer/sutra/6.1.208/']

## 6.2.198 — सक्थं चाक्रान्तात्

**padaccheda:** सक्थम् । च । अक्रान्तात्

**anvaya:** अक्रान्तात् परः कृतसमासान्तः सक्थशब्दो विभाषान्तोदात्तो भवति।

**inheritance:** विभाषा 6.2.196; अन्तः 6.2.143; बहुव्रीहौ contextual 6.2.197

**scope:** Compound final accent; Bahuvrīhi / ṣac formation

**classification:** विधि / प्राप्तविभाषा

**conditions:** ṣac-derived saktha following constituent not ending kra

**operation:** Optional final udātta

**traditional_excerpt:** षचश्चित्वान्नित्यम् अन्तोदात्तत्वं भवति।

**commentary:** Kāśikā explicitly selects saktha after compound-final ṣac, not raw sakthi. Nyāsa defines akrānta by absence of final kra in prior constituent. Padamañjarī calls this prāpta-vibhāṣā, exception to cit accent; cakrasaktha retains obligatory final accent.

**examples:** गौरसक्थः; श्लक्ष्णसक्थः

**counterexamples:** चक्रसक्थः (obligatory final accent remains)

**exceptions:** kra-final prior member excludes optionality

**precedence:** Exception to cit accent, Padamañjarī

**visibility:** Derived saktha identity, not bare sakthi

**dependencies:** 5.4.113;6.2.196;6.2.197;6.1.163

**variants:** SD header 6.2.197; damaged चक्रस्क्थः / गौरसक्यः / श्लक्ष्म; alternate Kāśikā confirms चक्रसक्थः; no master change.

**formalization:** If Bahuvrīhi∧ṢacDerived(sakthi)∧¬EndsKra(first), final accent optional. If EndsKra, this exception fails; cit default final accent remains.

**computational_principle:** A prohibition on optionality is not a prohibition on the underlying operation; morphological history and suffix feature determine default.

**evidence_status:** Fresh bounded traditional commentary; Sanskrit anvaya and formal model editorial; no complete audit. Fresh three-witness original collation only for four chapter 6 upgrades.

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.2.198.htm

**commentary_locator:** L12–19; Padamañjarī alternate confirms

**additional_sources:** ['https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'https://sa.wikisource.org/wiki/काशिका/षष्ठोऽध्यायः/द्वितीयः_पादः', 'https://sa.wikisource.org/wiki/काशिका/पञ्चमोऽध्यायः/चतुर्थः_पादः']

## 6.2.199 — परादिश्छन्दसि बहुलम्

**padaccheda:** परादिः । छन्दसि । बहुलम्

**anvaya:** छन्दसि परस्य आदिरुदात्तो भवति बहुलम्।

**inheritance:** उदात्तः; para refers to saktha per Kāśikā; scope of other examples separate

**scope:** Vedic accent; end of 6.2

**classification:** विधि / बहुल

**conditions:** Vedic use, qualified attested form

**operation:** Qualified following constituent initial udātta; traditional broader exemplification separately

**traditional_excerpt:** परशब्देन अत्र सक्थशब्द एव गृह्यते।

**commentary:** Initial accent of following constituent in Vedic domain, bahulam. Nyāsa explains proximity limits para to saktha in immediate context, while bahulam accounts for wider attested patterns including vā k-pati and cit-pati; verse enumerates four positions. Supplementary extensions to other accent sections kept separate; do not infer unrestricted accent permutation.

**examples:** अञ्जिसक्थम्; लोमशसक्थौ; ऋजुबाहुः; वाक्पतिः; चित्पतिः

**counterexamples:** No explicit local negative example independently verified

**exceptions:** Bahulam does not license every permutation

**precedence:** No general priority proven; verse and supplementary extensions separately registered

**visibility:** Structural endpoints, not fixed character offsets

**dependencies:** 6.2.198;6.2.197;6.2.143;6.2.111

**variants:** SD header 6.2.198; verse प्रान्तश्च vs परान्तश्च, स्मृतः vs ततः; separate commentary readings; TS 5.5.23.1 not independently verified.

**formalization:** Position∈{first.begin,first.end,second.begin,second.end}; Allowed(form,position,tradition) requires attested local authorization; immediate rule second.begin for qualified Vedic saktha; broader commentary evidence separate.

**computational_principle:** Attested variability needs a bounded evidence relation over structural accent positions rather than universal random choices.

**evidence_status:** Fresh bounded traditional commentary; Sanskrit anvaya and formal model editorial; no complete audit. Fresh three-witness original collation only for four chapter 6 upgrades.

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.2.199.htm

**commentary_locator:** L12–17; alternative indexed Kāśikā/Nyāsa

**additional_sources:** ['https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'https://ashtadhyayi.com/nyaas/23?scroll=nyaas-62045']

## 7.2.30 — अपचितश्च

**padaccheda:** अपचितः च

**anvaya:** अपपूर्वस्य चायतेः निष्ठायाम् अनिट्त्वं चिभावश्च विकल्पेन निपात्यते।

**inheritance:** न, इट्, निष्ठायाम्; optional via local context

**scope:** local domain; complete adhikāra endpoint pending

**classification:** निपातन

**conditions:** specified lexical form

**operation:** Kāśikā optional fixed form and obligatory ci-bhāva in ktin reported; Nyāsa distinguishes analysis accepting independent ci root in worship sense.

**traditional_excerpt:** क्तिनि नित्यम् इति वक्तव्यम्।

**commentary:** Kāśikā fixes optional apacita from apa+cāy with no iṭ and ci substitution; ktin obligatorily has ci under supplementary proposition. Nyāsa distinguishes grammarians who accept independent ci in worship sense. Bhāṣya explicitly attests cāyeś cibhāvaś ca and ktini nityam; Bālamanoramā quotes causative ciñ analysis, distinct textual interpretation.

**examples:** अपचितोऽनेन गुरुः; अपचायितोऽनेन गुरुः; अपचितिः

**counterexamples:** Alternative interpretation of pūjā sense of ci

**exceptions:** pending except as noted in local commentary

**precedence:** pending full conflict audit

**visibility:** pending full audit

**dependencies:** 7.2.14;7.2.29;3.3.94

**variants:** SD damaged चाय्तेः; Bhāṣya cāy substitution vs Bālamanoramā quotation causative ciñ; not silently reconciled.

**formalization:** Nistha: fixed branch {NoIṭ, Cāy→Ci} or regular cāy branch. Ktin: Ci obligatory per supplementary text, not by unrestricted extrapolation.

**computational_principle:** A fixed optional form and obligatory extension in another affix domain must be modeled separately; preserve competing analyses.

**evidence_status:** Fresh bounded traditional commentary; Sanskrit anvaya and formal model editorial; no complete audit. Fresh three-witness original collation only for four chapter 6 upgrades.

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.2.30.htm

**commentary_locator:** L12–24; independent Bhāṣya 7.2.30

**additional_sources:** ['https://vishvasa.github.io/sanskrit/vyAkaraNam/pANinIyam/mUlAni/mahA-bhAShyam/sarva-prastutiH/7/02/', 'https://sanskritdocuments.org/doc_z_misc_major_works/dhatupatha.html', 'https://sanskritdocuments.org/doc_z_misc_major_works/dhatupathaindex.html']

## 8.3.106 — पूर्वपदात्

**padaccheda:** पूर्वपदात्

**anvaya:** छन्दसि पूर्वपदस्थात् निमित्तात् उत्तरस्य सकारस्य मूर्धन्यादेशः एकेषां मतेन भवति।

**inheritance:** छन्दसि 8.3.105; एकेषाम् 8.3.104; षः and earlier trigger constraints

**scope:** पूर्वत्रासिद्धम् 8.2.1

**classification:** विधि / आचार्यमत

**conditions:** Vedic domain; qualifying trigger in preceding word; subsequent s; teacher policy

**operation:** Retroflex substitution

**traditional_excerpt:** असमासे ऽपि यत् पूर्वपदं तदपि इह गृह्यते।

**commentary:** Kāśikā includes preceding independent word as well as compounds, in Vedic domain according to some teachers. Independently found dvīṣāhasraṃ cinvīta in TS 5.6.8.2, also triṣāhasraṃ. Does not independently attest both accent/retroflex alternatives; SD Nyāsa belongs to yajusy ekeṣām.

**examples:** द्विषन्धिः / द्विसन्धिः; मधुष्ठानम् / मधुस्थानम्; त्रिः षमृद्धत्वाय / त्रिः समृद्धत्वाय

**counterexamples:** Non-Vedic context (synthetic)

**exceptions:** Not limited to compounds; other teacher account lacks this specific authorization

**precedence:** Precedence against competing rules remains pending

**visibility:** Relative word order and Tripādī scope; detailed visibility pending

**dependencies:** 8.2.1;8.3.55;8.3.57;8.3.104;8.3.105

**variants:** Kāśikā 8.3.104 vs master 8.3.106; wrong SD Nyāsa excluded; TS independently attests द्विषाहस्रं, not both variants.

**formalization:** Vedic∧PriorWordTrigger∧TargetS∧TeacherPolicy → local ṣ substitution. No compound prerequisite; examples attest one form, not free variation across recensions.

**computational_principle:** Relative word reference is not restricted to compound containment; tradition-specific authorization and metrical/domain restrictions remain independent.

**evidence_status:** Fresh bounded traditional commentary; Sanskrit anvaya and formal model editorial; no complete audit. Fresh three-witness original collation only for four chapter 6 upgrades.

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.3.106.htm

**commentary_locator:** L12–19; Kāśikā lemma; wrong Nyāsa excluded

**additional_sources:** ['https://www.ashtadhyayi.com/nyaas/32?scroll=nyaas-83019', 'https://vedshala.org/taittiriya-samhita/5/6/8/2']

## Supporting corpus

{
  "scope": "Local supporting evidence; no globally unique coverage increment",
  "Mahābhāṣya": [
    {
      "rule": "7.2.30",
      "text": "चायेश्चिभावश् च; क्तिनि नित्यम्",
      "source": "https://vishvasa.github.io/sanskrit/vyAkaraNam/pANinIyam/mUlAni/mahA-bhAShyam/sarva-prastutiH/7/02/",
      "status": "Actual Sanskrit passage examined; supplementary separately from sūtra"
    }
  ],
  "Gaṇapāṭha": [
    {
      "rule": "5.1.128",
      "text": "राजासे",
      "source": "https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.1.128.htm",
      "status": "Commentary-reported group prescription; independent witness not found"
    }
  ],
  "Dhātupāṭha": [
    {
      "rule": "6.1.207",
      "id": "9.59",
      "text": "अशँ भोजने",
      "source": "https://ashtadhyayi.com/dhatu/9.59",
      "status": "Matches cited Kaumudī serial 1523 on display"
    },
    {
      "rule": "7.2.30",
      "id": "1.1023",
      "text": "चायृ पूजानिशामनयोः",
      "source": "https://sanskritdocuments.org/doc_z_misc_major_works/dhatupatha.html",
      "status": "Independent index position; Nyāsa 880 different numbering"
    }
  ],
  "Vedic": [
    {
      "rule": "8.3.106",
      "reference": "TS 5.6.8.2",
      "text": "द्विषा॑हस्रं चिन्वीत",
      "source": "https://vedshala.org/taittiriya-samhita/5/6/8/2",
      "status": "Occurrence confirmed; alternative nonretroflex not independently attested"
    }
  ],
  "Māheśvara": "Prior evidence preserved; no fresh collation",
  "Uṇādi": "References in 6.2.198–199 commentary, not independently authenticated"
}

## Blockers
Fresh original collation only for four chapter 6 upgrades. All other originals inherited. Direct pages sometimes misnumbered; wrong lemma excluded. No manuscript collation, complete derivational proofs, accent validation, full precedence or visibility audit. No fresh independent Māheśvara, Gaṇapāṭha or Uṇādi collation; no mathematical tests. R1–R4 untouched and not independently revalidated.

# Continuous Pāṇini research — E3-3972

Date: 2026-12-24. Resumed E3-3968; 26-member predecessor CRC passed, all mounted counterparts matched. No new iteration. Master text/IDs unchanged.

11 detailed additions, 4 E1→E3 upgrades, 53 dependency candidate records, 31 new graph pairs. Cumulative E3 3972, E1 11, detailed 700, complete audits 0.

## New local examinations

### 1.4.105 — युष्मद्युपपदे समानाधिकरणे स्थानिन्यपि मध्यमः

- Padaccheda: युष्मदि । उपपदे । समानाधिकरणे । स्थानिनि । अपि । मध्यमः
- Anvaya (editorial): समानाधिकरणे युष्मदि उपपदे प्रयुक्तेऽप्रयुक्ते वा तिङो मध्यमः।
- Scope: 1.4.1; person selection 1.4.105–108
- Anuvṛtti: तिङः 1.4.101; लस्य 3.4.77 via commentary
- Classification: नियम
- Conditions: Second-person referent expressed or understood, same referent and kāraka as finite ending; adjacency not necessary
- Operation: Select madhyama person
- Traditional excerpt: समानाभिधेये तुल्यकारके
- Commentary: Kāśikā allows overt or unspoken yuṣmad, intervening words, and matching referent and kāraka. Nyāsa chooses person restriction over a ban on all alternative la-substitutions: otherwise śatṛ/śānac with tvayā would be wrongly blocked. Bālamanoramā contrasts bhavān āgacchati (not second person) and figurative tvam. Explicitness is not required, but the grammatical referent and role must match.
- Examples: त्वं पचसि; पचसि; युवां पचथः; यूयं पचथ
- Counterexamples: त्वया पच्यते (role mismatch); त्वया कुर्वता / त्वया कुर्वाणेन (participial alternatives must not be blocked); भवानागच्छति (Bālamanoramā)
- Variants: SD requested 1.4.105 page has next lemma (1.4.106); recovered from 1.4.104. Nyāsa link 1.1.65 for तस्मिन्निति निर्दिष्टे पूर्वस्य aligns to master 1.1.66.
- Dependencies (candidates): 1.4.101;3.4.77;3.4.78;1.1.65;1.4.107;1.4.108;1.1.66;1.4.106
- Exceptions: Participial substitutions not indiscriminately blocked; special 1.4.106 pending
- Precedence: Nyāsa chooses restriction on person rather than all la substitutions
- Visibility: No specific asiddha rule examined
- Mathematical model (provisional): Person2(x) eligible if YuṣmadReferent(x) ∧ SameKāraka(x); overt realization and linear order are not necessary conditions. Not a constraint that all la substitutes must be second-person.
- Computational principle: Semantic co-reference and role alignment independent of realization, distance and word order; constrain a typed subset, not every substitute.
- Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.4.104.htm — L20–37; Kāśikā lemma 1.4.105; Nyāsa header shifted
- Additional sources: None newly inspected
- Evidence: E3 fresh local commentary; original-text evidence inherited from preceding checkpoint.

### 2.1.42 — ध्वाङ्क्षेण क्षेपे

- Padaccheda: ध्वाङ्क्षेण । क्षेपे
- Anvaya (editorial): ध्वाङ्क्षवाचिना सुबन्तेन सह सप्तम्यन्तं सुबन्तं क्षेपे समस्यते, तत्पुरुषश्च भवति।
- Scope: समास 2.1.3; सुप्सुपा 2.1.4; विभाषा 2.1.11; तत्पुरुष 2.1.22
- Anuvṛtti: सप्तमी 2.1.40
- Classification: विधि / समास
- Conditions: Locative nominal plus nominal denoting a crow; disparagement intended
- Operation: Authorize tatpuruṣa compound
- Traditional excerpt: ध्वाङ्क्षेण इत्यर्थग्रहणम्
- Commentary: Kāśikā permits synonyms of crow in disparaging comparison, not literal occurrence. Nyāsa distinguishes शब्दप्रधान from अर्थप्रधान designation, appeals to teaching tradition and बहुलम्, and explains that comparison is contained in the compound; iva is not independently uttered. Bālamanoramā corroborates semantic selection.
- Examples: तीर्थध्वाङ्क्षः; तीर्थकाकः; तीर्थवायसः
- Counterexamples: तीर्थे ध्वाङ्क्षस्तिष्ठति
- Variants: SD 2.1.42 returns कृत्यैर्ऋणे (master 2.1.43); recovered from 2.1.41. ध्वाङ्क्ष/ध्वाङक्ष/ध्वाड्क्ष electronic orthography kept separate.
- Dependencies (candidates): 2.1.3;2.1.4;2.1.11;2.1.22;2.1.40;1.1.68;2.1.32
- Exceptions: Literal locative report without disparagement excluded
- Precedence: Semantic designation, not fixed word form; Nyāsa gives tradition and meaning of kṣepa as evidence; precise modality outside local passage not audited
- Visibility: No special visibility statement located
- Mathematical model (provisional): E=LocativeNominal ∧ CrowDenotation(second) ∧ DisparagingComparison. No assertion that all synonyms are freely substitutable globally.
- Computational principle: Meaning-based matching versus exact lexical matching; a compound can encode an implicit comparison relation.
- Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.1.41.htm — L12–25; Kāśikā 2.1.42; Nyāsa shifted
- Additional sources: None newly inspected
- Evidence: E3 fresh local commentary; original-text evidence inherited from preceding checkpoint.

### 3.3.40 — हस्तादाने चेरस्तेये

- Padaccheda: हस्तादाने । चेः । अस्तेये [research segmentation]
- Anvaya (editorial): हस्तादाने अस्तेये चिनोतेर्घञ् भवति। [research reconstruction]
- Scope: प्रत्ययः 3.1.1; धातोः 3.1.91; भावे 3.3.18 / अकर्तरि च कारके संज्ञायाम् 3.3.19 (scope candidates)
- Anuvṛtti: घञ् 3.3.16
- Classification: विधि
- Conditions: direct hand collection; not theft
- Operation: select घञ्
- Traditional excerpt: हस्तादानग्रहणेन प्रत्यासत्तिरादेयस्य लक्ष्यते।
- Commentary: Kāśikā requires ci, taking by hand, and non-theft; Nyāsa construes hand-taking as an indication of proximity: the object can be grasped without another means. Fruit on a treetop and theft are independent counterexamples. The reported prohibition of उच्चय is supplementary, not an original rule.
- Examples: पुष्पप्रचायः; फलप्रचायः
- Counterexamples: वृक्षशिखरे फलप्रचयं करोति; फलप्रचयश्चौर्येण
- Variants: No separate s discrepancy observed.
- Dependencies (candidates): 3.3.16;3.3.18;3.3.19
- Exceptions: Commentary-reported उच्चयस्य प्रतिषेधो वक्तव्यः; independent Mahābhāṣya attribution pending.
- Precedence: supplementary उच्चयस्य प्रतिषेधो वक्तव्यः separately recorded; full priority audit pending
- Visibility: Not established in this local examination; pending.
- Mathematical model (provisional): E=RootCi ∧ DirectlyReachable(object,context) ∧ ¬Theft; separate supplementary exception for uccaya. No physical distance threshold inferred.
- Computational principle: Qualitative feasibility predicate and independent negation; wording may indicate a contextual property rather than literal physical action.
- Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.3.40.htm — L10–17 Kāśikā and Nyāsa
- Additional sources: None newly inspected
- Evidence: E3 fresh local commentary; original-text evidence inherited from preceding checkpoint.

### 4.2.33 — अग्नेर्ढक्

- Padaccheda: अग्नेः । ढक्
- Anvaya (editorial): अग्निशब्दात् सा अस्य देवता इत्यर्थे ढक् प्रत्ययो भवति।
- Scope: 3.1.1–3; 4.1.76; 4.1.82; 4.1.83
- Anuvṛtti: सा अस्य देवता 4.2.24 (repository; legacy numbering varies)
- Classification: विधि / अपवाद
- Conditions: Agni base and deity relation in original rule
- Operation: Authorize ढक् rather than general अण्
- Traditional excerpt: अणो ऽपवादः।
- Commentary: Kāśikā authorizes ढक् from Agni in the deity relation. It reports a separate extension to Agni and Kali across prāgdivyatīya meanings. Kaumudī at 4.1.86 corroborates the separately recorded proposition; the inspected Mahābhāṣya excerpt there does not independently establish this specific proposition. Modern explanatory display gives the 7.1.2, 7.2.118, 6.4.148 path to आग्नेय; full derivation not audited.
- Examples: आग्नेयोऽष्टाकपालः; आग्नेयम्
- Counterexamples: Synthetic: Kali in deity meaning not authorized by original 4.2.33 alone.
- Variants: SD Kāśikā lemma 4.2.33 with shifted header 4.2.32; no substantive Nyāsa body visible.
- Dependencies (candidates): 4.1.76;4.1.82;4.1.83;4.2.24;4.2.8;7.1.2;7.2.118;6.4.148
- Exceptions: Supplement: अग्निकलिभ्यां ढक् वक्तव्यः; distinct from original deity rule. Authorship not independently settled.
- Precedence: Local exception to अण्; supplementary extension not part of original
- Visibility: No special local visibility established; full audit pending
- Mathematical model (provisional): Original=Agni∧Deity; supplement={Agni,Kali}×PrāgdivyatīyaMeaning. Distinguish sources even where eligibility overlaps.
- Computational principle: Versioned authority-specific domain extension; original and supplementary authorization kept separately.
- Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.2.33.htm — L12–24 Kāśikā/Bālamanoramā; Nyāsa heading only
- Additional sources: https://sanskritvidya.com/hi/panini/4/1/86; https://sa.wikisource.org/wiki/काशिकावृत्तिः/चतुर्थोध्यायः
- Evidence: E3 fresh local commentary; original-text evidence inherited from preceding checkpoint.

### 5.1.129 — प्राणभृज्जातिवयोवचनोद्गात्रादिभ्योऽञ्

- Padaccheda: प्राणभृज्जाति-वयोवचन-उद्गात्रादिभ्यः । अञ्
- Anvaya (editorial): प्राणभृज्जातिवाचिभ्यो वयोवचनेभ्य उद्गात्रादिभ्यश्च भावकर्मणोरञ् स्यात्।
- Scope: तद्धित; आ च त्वात् 5.1.120
- Anuvṛtti: तस्य भावः 5.1.119; कर्मणि 5.1.124
- Classification: विधि / अपवाद
- Conditions: Living-being species term OR age-denoting term OR qualified udgātrādi entry; bhāva/karman
- Operation: Authorize अञ्; compare baseline and special affixes
- Traditional excerpt: वचनग्रहणं स्वरूपविधिनिरासार्थम्
- Commentary: Three base categories: species-denoting names of living beings, age-denoting words, and udgātrādi members. Nyāsa rejects literal वयस् only; notes later aṇ in eligible light-penultimate ig-ending cases and displaced cha for officiants. The mantra qualifier on subhaga is not a separate ordinary lexical member. Independent Gaṇapāṭha displays include praśastṛ/praśāstṛ, hotṛ, potṛ, hartṛ omitted by local Kāśikā; पक्षिगणक versus पत्तिगणक retained.
- Examples: आश्वम्; औष्ट्रम्; कौमारम्; कैशोरम्; औद्गात्रम्; औन्नेत्रम्
- Counterexamples: तृणत्वम्; देवदत्तत्वम्; सौभाग्यम् outside mantra example
- Variants: Group 167: SD embedded list lacks प्रशस्तृ/प्रशास्तृ, होतृ, पोतृ, हर्तृ; ashtadhyayi group पक्षिगणक, Sanskrit Vidya पत्तिगणक; Vasu also lists कर्तृ and पत्रिगणक alternatives. No canonical choice. SD link होत्राभ्यश्छः 5.1.134 matches master 5.1.135.
- Dependencies (candidates): 5.1.119;5.1.120;5.1.123;5.1.124;5.1.131;5.1.135;7.3.19
- Exceptions: तृण (non-animal), देवदत्त (individual), age word not restricted to वयस् itself; सुभग mantra qualification; list variants
- Precedence: Nyāsa recognizes later अण् in eligible light-penultimate i-ending case; ritual officiants normally छ; all priority conflicts not settled
- Visibility: No distinct visibility exception established
- Mathematical model (provisional): E=Meaning∈{Bhāva,Karman} ∧ ((Living∧SpeciesDenoting)∨AgeDenoting∨QualifiedListMember); qualification of subhaga scoped to mantra; no universal precedence inferred.
- Computational principle: Typed semantic union and evidence-versioned lexical sets with per-member conditions.
- Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.1.129.htm — L12–28 Kāśikā/Nyāsa/Bālamanoramā/Tattvabodhinī
- Additional sources: https://www.ashtadhyayi.com/ganapath?highlight=%E0%A4%86%E0%A4%B2&scroll=ganapath-62&search=; https://sanskritvidya.com/library/ganapatha/2; https://ashtadhyayi.com/sutraani/5/1/129
- Evidence: E3 fresh local commentary; original-text evidence inherited from preceding checkpoint.

### 6.1.209 — जुष्टार्पिते च छन्दसि

- Padaccheda: जुष्ट-अर्पिते । च । छन्दसि।
- Anvaya (editorial): छन्दसि जुष्टार्पिते विभाषा आद्युदात्ते भवतः।
- Scope: Accent domain 6.1.158 onward; Vedic domain only
- Anuvṛtti: उदात्तः 6.1.159; आदिः 6.1.197; विभाषा 6.1.208 (repository and Kāśikā agree locally)
- Classification: विधि / विकल्प
- Conditions: Lexical form juṣṭa or arpita; Vedic register
- Operation: Permit initial udātta as a local alternative
- Traditional excerpt: छन्दसि विषये विभाषा आद्युदात्ते भवतः
- Commentary: Kāśikā gives two accent alternatives for each lexical form in chandas; ordinary language keeps the final affix accent. Nyāsa identifies juṣī prītisevanayoḥ and arpita as involving ṇic with puk. The electronic SD display loses accent distinctions; do not infer identical accent from duplicated spelling.
- Examples: जुष्टः, अर्पितः (two accent alternatives each; unaccented display)
- Counterexamples: भाषा usage: प्रत्ययस्वर gives final udātta, according to Kāśikā
- Variants: SD Kāśikā writes च च्छन्दसि; GRETIL cchandasi; original SD and repo छन्दसि. Shifted header 6.1.203. Accent markings missing in SD prose examples.
- Dependencies (candidates): 6.1.159;6.1.197;6.1.208;6.1.210;7.3.36
- Exceptions: 6.1.210 mantra-specific narrowing, with contested inheritance of arpita.
- Precedence: Special optional prescription displaces ordinary affix-accent default locally; full interactions not audited.
- Visibility: No special visibility claim in aligned local commentary.
- Mathematical model (provisional): If Vedic∧lexeme∈{juṣṭa,arpita}, local initial-accent modality={apply,omit}; otherwise no authorization by this rule. 6.1.210 narrows the mantra domain.
- Computational principle: Register-sensitive override of a default accent, with subsequent lexical/domain narrowing.
- Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.209.htm — L12–20 Kāśikā/Nyāsa; original SD 2780, GRETIL 5071, repo 63560
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/dhatupatha_index_svara.html?lang=sa; https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt
- Evidence: E3 local lemma-aligned interpretation; not E4/full audit. Fresh three-witness check.

### 6.1.210 — नित्यं मन्त्रे

- Padaccheda: नित्यम् । मन्त्रे।
- Anvaya (editorial): मन्त्रे जुष्टार्पिते नित्यम् आद्युदात्ते भवतः (मुख्यव्याख्या); केषांचित् जुष्टमेव।
- Scope: Accent domain; mantra subset of chandas
- Anuvṛtti: उदात्तः 6.1.159; आदिः 6.1.197; जुष्टार्पिते 6.1.209 (contested scope)
- Classification: विधि / नित्यत्व
- Conditions: Mantra; juṣṭa and arpita per main Kāśikā interpretation; only juṣṭa per alternative
- Operation: Replace previous optional initial accent with obligatory initial accent in selected domain
- Traditional excerpt: केचिदत्र जुष्ट इत्येतदेव अनुवर्तयन्ति।
- Commentary: Kāśikā first inherits both forms, then records teachers who inherit only juṣṭa because final-accent arpita is attested in a mantra. Nyāsa explains this objection. Siddhāntakaumudī argues the sūtra can be omitted, since Vedic recitation is fixed and the preceding rule suffices. RV 1.164.48 Saṃhitā and Padapāṭha independently show अ॒र्पि॒ताः; final udātta is consistent with the reported objection.
- Examples: जुष्टं देवानाम्; अर्पितं पितॄणाम् (Kāśikā); जुष्टो दमूनाः (Kaumudī)
- Counterexamples: ऋग्वेद 1.164.48: अ॒र्पि॒ताः (Padapāṭha); challenges universal initial accent for arpita.
- Variants: SD header shifted 6.1.204; disagreement over lexical inheritance, not over original text. Repo inherits both; Kaumudī challenges necessity.
- Dependencies (candidates): 6.1.159;6.1.197;6.1.209
- Exceptions: Alternative inheritance of juṣṭa alone and Kaumudī redundancy interpretation; unresolved recension/authority scope.
- Precedence: Narrowing of 6.1.209 under main explanation; disputed for arpita.
- Visibility: No special visibility established.
- Mathematical model (provisional): Tradition A: M∧x∈{juṣṭa,arpita}⇒{initial}; Tradition B: M∧x=juṣṭa⇒{initial}, arpita retains 6.1.209; Kaumudī: fixed attestation selects permitted outcome, no independent rule necessary. Do not union these analyses as one authority.
- Computational principle: Authority-indexed inheritance and rule redundancy under fixed corpus attestation.
- Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.210.htm — L12–19 Kāśikā/Nyāsa; alternate Kaumudī; RV 1.164.48; original SD 2781, GRETIL 5073, repo 63584
- Additional sources: https://sa.wikisource.org/wiki/ऋग्वेदः_सूक्तं_१.१६४; https://ashtadhyayi.com/sutraani/6/1/210; https://akshara.ru/sutraani/6/1/210; https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt
- Evidence: E3 local lemma-aligned interpretation; not E4/full audit. Fresh three-witness check.

### 6.1.211 — युष्मदस्मदोर्ङसि

- Padaccheda: युष्मद्-अस्मदोः । ङसि।
- Anvaya (editorial): ङसि परतः युष्मदस्मदोः आदिरुदात्तो भवति।
- Scope: Accent domain; genitive singular affix ङस्
- Anuvṛtti: उदात्तः 6.1.159; आदिः 6.1.197
- Classification: विधि / स्वरापवाद
- Conditions: Base lexical identity yuṣmad or asmad; affix ṅas
- Operation: Prescribe initial udātta for qualified formation
- Traditional excerpt: युष्मदस्मदी मदिक्प्रत्ययान्ते
- Commentary: Kāśikā calls both bases madik-derived and normally final-accented. Nyāsa traces tava/mama substitution, remainder deletion, pararūpa and accent of the combined substitute; this explains why the local initial-accent prescription is needed. Padamañjarī corroborates the sequence and mentions 7.1.27. Independent Pañcapādī Uṇādi 1.136 and Uṇādikośa 1.139 show the same lemma; Nyāsa cites Daśapādī 6.50, not equated automatically.
- Examples: तव स्वम्; मम स्वम्
- Counterexamples: Other affixes not authorized by this local rule; ङे treated separately in 6.1.212 (structural contrast, not a quoted negative example).
- Variants: SD header 6.1.205; SD cross-reference 6.1.94 for अतो गुणे corrected by lemma to master 6.1.97. Uṇādi numbering systems 6.50, 1.136 and 1.139 kept distinct.
- Dependencies (candidates): 6.1.159;6.1.197;7.1.27;7.2.96;7.2.90;6.1.97;1.1.56;8.2.5
- Exceptions: No additional local exception established.
- Precedence: Exception to expected विभक्तिस्वर, as reconstructed from Nyāsa/Padamañjarī.
- Visibility: Nyāsa expressly invokes स्थानिवद्भाव of the substitute and accent transfer under 8.2.5; exact visibility interactions not audited.
- Mathematical model (provisional): E=base∈{yuṣmad,asmad}∧affix=ṅas; target=initial vowel of qualified formation. Preserve historical origin of substitutions.
- Computational principle: Substitution provenance and accent inheritance are separate from the local override.
- Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.211.htm — L12–19 Kāśikā/Nyāsa; Padamañjarī alternate; original SD 2782, GRETIL 5075, repo 63608
- Additional sources: https://akshara.ru/sutraani/6/1/211; https://www.ashtadhyayi.com/unaadi?highlight=%E0%A4%AA%E0%A4%BE%E0%A4%A8%E0%A4%AA%E0%A4%BE%E0%A4%A4%E0%A5%8D%E0%A4%B0&scroll=unaadi-3117&search=; https://sa.wikisource.org/wiki/उणादिकोशः/प्रथमपादः-१; https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt
- Evidence: E3 local lemma-aligned interpretation; not E4/full audit. Fresh three-witness check.

### 6.1.212 — ङयि च

- Padaccheda: ङयि । च।
- Anvaya (editorial): ङे परतः च युष्मदस्मदोः आदिरुदात्तो भवति।
- Scope: Accent domain; dative singular affix ङे
- Anuvṛtti: उदात्तः 6.1.159; आदिः 6.1.197; युष्मदस्मदोः 6.1.211
- Classification: विधि / स्वरापवाद
- Conditions: Base yuṣmad or asmad; affix ṅe
- Operation: Prescribe initial udātta; together with 6.1.211 both bases qualify with both affixes.
- Traditional excerpt: पृथग्योगकरणं यथासङ्ख्यशङ्कानिवृत्त्यर्थम्।
- Commentary: Kāśikā explicitly says separation avoids a possible yathāsaṅkhya interpretation. Nyāsa explains two operands and two conditioning affixes might invite equal-number pairing; separation dispels the doubt (even though accent of the rule wording would otherwise exclude such ordering). It also traces am and tubhyam/mahyam substitutions.
- Examples: तुभ्यम्; मह्यम्; compare तव and मम under 6.1.211
- Counterexamples: Synthetic excluded interpretation: only yuṣmad+ṅas and asmad+ṅe; not a traditional negative example.
- Variants: SD header 6.1.206; damaged Nyāsa spelling मह्रम् / तुम्यमह्रौ; master 7.2.95 तुभ्यमह्यौ ङयि.
- Dependencies (candidates): 6.1.159;6.1.197;6.1.211;1.3.10;7.1.28;7.2.95
- Exceptions: No local additional exception established.
- Precedence: Local exception to विभक्तिस्वर, analogous to 6.1.211.
- Visibility: No independent visibility rule established; inherited derivational interactions pending.
- Mathematical model (provisional): B={yuṣmad,asmad}; C={ṅas,ṅe}; R211∪R212=B×C, |R|=4. Pairing is about local authorization, not a complete derivation.
- Computational principle: Separate prescriptions avoid accidental one-to-one correspondence; explicit evidence for Cartesian eligibility.
- Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.212.htm — L12–19 Kāśikā/Nyāsa; original SD 2783, GRETIL 5077, repo 63632
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt
- Evidence: E3 local lemma-aligned interpretation; not E4/full audit. Fresh three-witness check.

### 7.2.31 — ह्रु ह्वरेश्छन्दसि

- Padaccheda: ह्रु । ह्वरेः । छन्दसि ।
- Anvaya (editorial): ह्वरेः धातोः निष्ठायां छन्दसि ह्रु आदेशः भवति।
- Scope: अङ्गस्य 6.4.1; Vedic domain
- Anuvṛtti: निष्ठायाम्; repository also lists न इट्, Nyāsa says already prohibited
- Classification: विधि / substitution
- Conditions: hvar root (ह्वृ कौटिल्ये); niṣṭhā; Vedic
- Operation: Substitute ह्रु; existing iṭ prohibition is not the new purpose
- Traditional excerpt: इट्प्रतिषेधोऽस्त्येवेत्यादेशार्थ वचनम्
- Commentary: Kāśikā prescribes hru substitution for hvar before niṣṭhā in Vedic usage; Nyāsa distinguishes already established iṭ prohibition due to the root’s anudātta status from the new substitution purpose. No need to duplicate the iṭ operation. The Nyāsa header reads ह्यू, inconsistent with the aligned Kāśikā lemma ह्रु.
- Examples: ह्रुतस्य चाह्रुतस्य च; अह्रुतमसि हविर्धानम्
- Counterexamples: ह्वृतम् (non-Vedic in Kāśikā)
- Variants: Nyāsa heading ह्यू vs original ह्रु; damaged spaces in ह्रुत examples. Original not modified.
- Dependencies (candidates): 1.1.52;6.4.1;7.2.8;7.2.10;7.2.14;7.2.32;7.2.33
- Exceptions: Vedic restriction; next specialized forms pending.
- Precedence: Substitution purpose distinct from existing iṭ ban; no claim all conflict resolved
- Visibility: No special local visibility established
- Mathematical model (provisional): E=RootHvar∧Niṣṭhā∧Vedic⇒Substitute(hru); iṭ ban separately authorized, not a second effect of this rule without further proof.
- Computational principle: Distinguish operative effects from already-satisfied conditions; textual redundancy reasoning reveals actual operation.
- Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.2.31.htm — L12–20 Kāśikā/Nyāsa
- Additional sources: https://sanskritvidya.com/dhatu/hvr
- Evidence: E3 fresh local commentary; original-text evidence inherited from preceding checkpoint.

### 8.3.107 — सुञः

- Padaccheda: सुञः
- Anvaya (editorial): छन्दसि पूर्वपदस्थाद् निमित्तात् परस्य सुञो निपातस्य सस्य षकारादेशः भवति।
- Scope: पूर्वत्रासिद्धम् 8.2.1; संहितायाम् 8.2.108; अपदान्तस्य 8.3.55; इण्कोः 8.3.57
- Anuvṛtti: सः 8.3.56; छन्दसि 8.3.105; पूर्वपदात् 8.3.106
- Classification: विधि / explanatory elaboration per Nyāsa
- Conditions: Vedic connected speech; qualifying previous-word trigger; particle suñ, not homonymous root
- Operation: Replace s by ṣ
- Traditional excerpt: सुञिति निपात इह गृह्यते
- Commentary: Kāśikā explicitly identifies suñ as a particle and prescribes retroflexion in Vedic usage from a trigger in a preceding word. RV 4.31.3 independently confirms saṃhitā अभी षु and padapāṭha अभि । सु. SD Nyāsa body is actually on स्तुतस्तोमयोश्छन्दसि and is excluded; prior checkpoint reports aligned Nyāsa interpretation, retained in previous_record but not freshly verified.
- Examples: अभी षु णः सखीनाम्; ऊर्ध्व ऊ षु ण ऊतये
- Counterexamples: Homonymous root षुञ् अभिषवे (Nyāsa objection)
- Variants: Kāśikā header 8.3.105 with correct lemma सुञः; Nyāsa body wrong lemma. Direct ashtadhyayi page shell. Accented RV witness confirms form, not all phonological conditions.
- Dependencies (candidates): 8.2.1;8.2.108;8.3.55;8.3.56;8.3.57;8.3.106;6.3.134;8.4.27;8.3.65;8.3.117;8.3.105
- Exceptions: Root ṣuñ excluded by technical citation convention
- Precedence: Nyāsa regards rule as prapañca of 8.3.106; independent new execution not inferred
- Visibility: Tripādī scope; full interaction with 8.4.27 pending
- Mathematical model (provisional): E=Vedic∧ParticleSuñ∧QualifiedTrigger(previous word)∧ConnectedSpeech; only local ṣatva authorization modeled.
- Computational principle: Homograph disambiguation by lexical category plus cross-word context; saṃhitā and padapāṭha remain distinct layers.
- Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.3.107.htm — L12–14 aligned Kāśikā; Nyāsa L18–19 belongs to 8.3.105; excluded; RV 4.31.3
- Additional sources: https://vedshala.org/hi/rigveda/4/31/3?b=sayana-rv; https://www.ashtadhyayi.com/nyaas/32?scroll=nyaas-83019
- Evidence: E3 fresh local commentary; original-text evidence inherited from preceding checkpoint.

## Supporting corpus (separate textual layers)

- Dhātupāṭha 6.8: जुषीँ॒ प्रीतिसेव॒नयोः॑ — Independent accented index; Nyāsa cites serial 1288; no numbering equivalence beyond lexical match. https://sanskritdocuments.org/doc_z_misc_major_works/dhatupatha_index_svara.html?lang=sa
- Dhātupāṭha 1.1080: ह्वृ कौटिल्ये — Secondary lexical index confirms root and meaning; accent not independently checked; Nyāsa 931 separate. https://sanskritvidya.com/dhatu/hvr
- Gaṇapāṭha 167 — उद्गात्रादि: उद्गातृ । उन्नेतृ । प्रतिहर्तृ । प्रशस्तृ । होतृ । पोतृ । हर्तृ । रथगणक । पक्षिगणक । सुष्ठु । दुष्ठु । अध्वर्यु । वधू । सुभग । मन्त्रे — Additional display; mantra qualifier; variant membership unresolved. https://www.ashtadhyayi.com/ganapath?highlight=%E0%A4%86%E0%A4%B2&scroll=ganapath-62&search=
- Gaṇapāṭha उद्गात्रादयः: प्रशास्तृ; पत्तिगणक — Additional witness differs from ashtadhyayi group; not harmonized. https://sanskritvidya.com/library/ganapatha/2
- Uṇādi Pañcapādī 1.136: युष्यसिभ्यां मदिक् — Independent lemma display; no automatic equivalence with Daśapādī numbering. https://www.ashtadhyayi.com/unaadi?highlight=%E0%A4%AA%E0%A4%BE%E0%A4%A8%E0%A4%AA%E0%A4%BE%E0%A4%A4%E0%A5%8D%E0%A4%B0&scroll=unaadi-3117&search=
- Uṇādikośa 1.139: युष्यसिभ्यां मदिक् — Alternate enumeration. https://sa.wikisource.org/wiki/उणादिकोशः/प्रथमपादः-१
- Ṛgveda 1.164.48: अ॒र्पि॒ताः — Independent accented Padapāṭha; final udātta supports alternative interpretation of 6.1.210. https://sa.wikisource.org/wiki/ऋग्वेदः_सूक्तं_१.१६४
- Ṛgveda 4.31.3: अभी षु / अभि । सु — Independent Saṃhitā and Padapāṭha display; occurrence verified. https://vedshala.org/hi/rigveda/4/31/3?b=sayana-rv
- Supplementary proposition 3.3.40: उच्चयस्य प्रतिषेधो वक्तव्यः — Kāśikā-reported; attribution not independently authenticated. https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.3.40.htm
- Supplementary proposition 4.2.33 / 4.1.86: अग्निकलिभ्यां ढक् वक्तव्यः — Kaumudī-reported and Kāśikā corroboration; specific Mahābhāṣya attribution not independently established. https://sanskritvidya.com/hi/panini/4/1/86
- Later commentary 6.1.210: एतत्सूत्रं शक्यमकर्तुम् — Siddhāntakaumudī alternative; do not merge with sūtrapāṭha. https://ashtadhyayi.com/sutraani/6/1/210

## Validation and blockers
Four fresh electronic witness comparisons only; seven inherited original-text records. No manuscript authentication. 6.1.210 tradition disagreement remains open; 5.1.129 group variants remain open; 8.3.107 misaligned Nyāsa excluded; 4.2.33 Nyāsa body missing. Mahābhāṣya attribution of two supplementary propositions not established; no fresh Māheśvara examination. One abstract correspondence cardinality check (4 versus 2), not a linguistic test or full mathematical audit. No complete audits. R1–R4 unmodified and not revalidated. Implementation suspended.

Next: 1.4.106, 2.1.43, 3.3.41, 4.2.34, 5.1.130, 6.1.213, 6.1.214, 6.1.215, 6.1.216, 7.2.32, 8.3.108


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


# Continuous Pāṇini textual research — E3-3983

Predecessor E3-3976; 24 December 2026. No new iteration. Initial E3 examination now 3983/3983; detailed records 725; complete audits zero. Seven initial upgrades and seven deeper records, all eight packages. E3 means local commentary examination only.

## 1.4.107 — अस्मद्युत्तमः

- **padaccheda:** अस्मदि । उत्तमः
- **anvaya:** अस्मदि समानाधिकरणे उपपदे स्थानिन्यपि उत्तमः भवति।
- **scope:** Person designation; 1.4.101–102
- **inheritance:** 1.4.105: उपपदे समानाधिकरणे स्थानिन्यपि
- **classification:** संज्ञाविधि
- **conditions:** Asmad co-referential with the kāraka expressed by verbal ending; overt or implicit
- **operation:** Assign uttama person designation
- **traditional_excerpt:** उत्तमपुरुषो नियम्यते
- **commentary:** Kāśikā explicitly treats the expressed and unexpressed pronoun alike; Tattvabodhinī identifies the kāraka signified by tiṅ.
- **examples:** अहं पचामि; आवां पचावः; वयं पचामः; पचामि
- **counterexamples:** Different kāraka is outside inherited condition (analytical contrast)
- **exceptions:** Different kāraka is outside inherited condition (analytical contrast)
- **precedence:** Restriction of first-person designation; full conflict audit pending
- **visibility:** Overt pronunciation not required; not a deletion rule
- **formalization:** E=Asmad∧SameKāraka; E⇒person=uttama, independent of overt pronoun.
- **computational_principle:** Referential role rather than overt presence controls person.
- **dependencies:** 1.4.105;1.4.101;1.4.102;1.4.108
- **variants:** Header 1.4.106, Kāśikā 1.4.107; master unchanged.
- **commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.4.106.htm
- **commentary_locator:** L22–23,39–45
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Prior original witness evidence retained.
- Additional sources: 

## 2.1.44 — संज्ञायाम्

- **padaccheda:** संज्ञायाम्
- **anvaya:** संज्ञायां सप्तम्यन्तं सुपा सह समस्यते, तत्पुरुषश्च।
- **scope:** Compound formation; 2.1.3, 2.1.4, 2.1.22
- **inheritance:** सप्तमी (2.1.40); सुप्, समासः, तत्पुरुषः
- **classification:** विधि
- **conditions:** Locative-ending first operand, sup-ending second, designation expressed by whole compound
- **operation:** Obligatory tatpuruṣa; qualified locative ending retained by 6.3.9
- **traditional_excerpt:** संज्ञा समुदायोपाधिः
- **commentary:** Kāśikā and Bālamanoramā place naming qualification on the whole, not either operand; 6.3.9 cited for aluk.
- **examples:** अरण्येतिलकाः; वनेकिंशुकाः; कूपेपिशाचकाः
- **counterexamples:** Merely literal locative phrase not a designation (analytical contrast)
- **exceptions:** Merely literal locative phrase not a designation (analytical contrast)
- **precedence:** Kāśikā interprets compound as obligatory in this semantic domain
- **visibility:** No independent visibility restriction identified
- **formalization:** E=Loc(x)∧Sup(y)∧Name(Compound(x,y)); E⇒Compound; retention evaluated separately.
- **computational_principle:** Whole-structure semantics may require composition while retaining a case ending.
- **dependencies:** 2.1.40;2.1.22;2.1.4;6.3.9
- **variants:** No new original variant claimed.
- **commentary_source:** https://sanskritvidya.com/panini/2/1/44
- **commentary_locator:** L98–113
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Prior original witness evidence retained.
- Additional sources: 

## 3.3.42 — संघे चानौत्तराधर्ये

- **padaccheda:** सङ्घे । च । अनौत्तराधर्ये
- **anvaya:** अनौत्तराधर्ये सङ्घे चिनोतेः घञ् प्रत्ययः आदेः कः च भवति।
- **scope:** Kṛt affix and substitution; 3.3.18, 3.1.1
- **inheritance:** चेः (3.3.40); घञ्; आदेः कः (3.3.41)
- **classification:** विधि
- **conditions:** Living beings as group united by shared property, not vertically arranged
- **operation:** Authorize घञ् and initial क substitution
- **traditional_excerpt:** प्राणिनां समुदायः सङ्घः
- **commentary:** Tattvabodhinī notes that pigs arranged separately can satisfy the positive condition; Nyāsa explains common-property grouping.
- **examples:** भिक्षुकनिकायः; ब्राह्मणनिकायः; वैयाकरणनिकायः
- **counterexamples:** सूकरनिचयः (piglets vertically arranged); प्रमाणसमुच्चयः (nonliving)
- **exceptions:** सूकरनिचयः (piglets vertically arranged); प्रमाणसमुच्चयः (nonliving)
- **precedence:** Specific semantic extension of preceding prescription; full audit pending
- **visibility:** Arrangement is contextual, not immutable lexical category
- **formalization:** E=Root(ci)∧LivingGroup∧¬VerticalArrangement; E⇒{ghaÑ,initialK}.
- **computational_principle:** The same lexical group can change eligibility with actual relational arrangement.
- **dependencies:** 3.3.40;3.3.41;3.3.18
- **variants:** संघे / सङ्घे orthographic representation; not substituted in master.
- **commentary_source:** https://sanskritdocuments.org/~sanskrit/learning_tools/sarvanisutrani/3.3.42.htm
- **commentary_locator:** L12–25
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Prior original witness evidence retained.
- Additional sources: 

## 4.2.35 — महाराजप्रोष्ठपदाट्ठञ्

- **padaccheda:** महाराज-प्रोष्ठपदात् । ठञ्
- **anvaya:** महाराजप्रोष्ठपदाभ्यां सास्य देवता इत्यर्थे ठञ् भवति।
- **scope:** Taddhita; 4.1.76, 4.1.83
- **inheritance:** सास्य देवता (4.2.24)
- **classification:** विधि
- **conditions:** Named bases Mahārāja (Vaiśravaṇa) or Proṣṭhapada in deity relation
- **operation:** Authorize ठञ्
- **traditional_excerpt:** महाराजो वैश्रवणः
- **commentary:** Kāśikā gives deity forms; Bālamanoramā identifies Vaiśravaṇa. Mahābhāṣya separately extends to नवयज्ञादि temporal occurrence and full moon with अण्.
- **examples:** माहाराजिकम्; प्रौष्ठपदिकम्
- **counterexamples:** Temporal occurrence sense is supplementary, not original rule domain.
- **exceptions:** Temporal occurrence sense is supplementary, not original rule domain.
- **precedence:** Special prescription against previously available affixes; Padamañjarī notes preceding time-related prescription for Proṣṭhapada.
- **visibility:** No new visibility evidence
- **formalization:** E=Base∈{mahārāja,proṣṭhapada}∧DeityRelation; E⇒ṭhañ.
- **computational_principle:** Semantic-domain extension must preserve original versus supplementary authorization.
- **dependencies:** 4.2.24;4.2.34;4.1.76;4.1.83
- **variants:** Page number 4.2.34 versus lemma 4.2.35; Bhāṣya display ठञ्ञ्; preserve separately.
- **commentary_source:** https://sanskritdocuments.org/~sanskrit/learning_tools/sarvanisutrani/4.2.34.htm
- **commentary_locator:** L12–23; Mahābhāṣya 4.2.35 propositions 5350–5351
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Prior original witness evidence retained.
- Additional sources: https://sa.wikisource.org/wiki/महाभाष्यम्/चतुर्थोऽध्यायः/द्वितीयः_पादः

## 5.1.131 — इगन्ताच्च लघुपूर्वात्

- **padaccheda:** इगन्तात् । च । लघुपूर्वात्
- **anvaya:** इगन्तात् लघुपूर्वात् प्रातिपदिकात् भावकर्मणोः अण् भवति।
- **scope:** Taddhita; 4.1.76, 5.1.120
- **inheritance:** अण् (5.1.130); भावः (5.1.119), कर्मणि (5.1.124)
- **classification:** विधि
- **conditions:** Stem ending in ik with light preceding syllable, abstraction or action sense
- **operation:** Authorize अण्
- **traditional_excerpt:** इक्सन्निधानादिकः
- **commentary:** Kāśikā reports two syntactic analyses of लघुपूर्व; one makes अन्त redundant. Padamañjarī corroborates condition adjacency.
- **examples:** शौचम्; मौनम्; पाटवम्; लाघवम्
- **counterexamples:** पटत्वम्; घटत्वम्; कण्डूत्वम्; पाण्डुत्वम्
- **exceptions:** पटत्वम्; घटत्वम्; कण्डूत्वम्; पाण्डुत्वम्
- **precedence:** Other group-based authorizations remain possible; काव्यम् via ब्राह्मणादि.
- **visibility:** No separate visibility established; exact prosodic computation pending
- **formalization:** E=LastVowel∈ik∧EndsInIk∧Light(PrecedingSyllable)∧Sense∈{bhāva,karman}; E⇒aṇ.
- **computational_principle:** Relative prosodic predicate with independently authorized lexical exceptions.
- **dependencies:** 5.1.119;5.1.124;5.1.130;5.1.120;1.4.10
- **variants:** Display header 5.1.130; Kāśikā typo इगन्ताश्; alternatives not treated as different original rules.
- **commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.1.131.htm
- **commentary_locator:** L12–13; Padamañjarī 5.1.131
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Prior original witness evidence retained.
- Additional sources: https://www.ashtadhyayi.com/padamanjari/18?scroll=padamanjari-51115

## 6.1.217 — उपोत्तमं रिति

- **padaccheda:** उपोत्तमम् । रिति
- **anvaya:** रित्प्रत्ययान्तस्य उपोत्तमम् उदात्तं भवति।
- **scope:** Accent; general affix accent 3.1.3
- **inheritance:** उदात्तः (6.1.159)
- **classification:** विधि
- **conditions:** r-it-ending formation, at least three vowels/syllables in traditional analysis
- **operation:** Set penultimate vowel udātta
- **traditional_excerpt:** प्रत्ययस्वरापवादोऽयम्
- **commentary:** Kāśikā defines उपोत्तम through a sequence of three or more; Mahābhāṣya 2654 compares पूर्वम् wording and rejects loss of downstream restriction.
- **examples:** करणीयम्; हरणीयम्; पटुजातीयः
- **counterexamples:** Two-vowel sequence lacks उपोत्तम in this technical sense; Bhāṣya discusses following rule's मा हि स्म दधत्.
- **exceptions:** Two-vowel sequence lacks उपोत्तम in this technical sense; Bhāṣya discusses following rule's मा हि स्म दधत्.
- **precedence:** Exception to affix accent; Mahābhāṣya explains wording also serves 6.1.218.
- **visibility:** Vowel coordinates, not grapheme/byte offsets
- **formalization:** E=RitEnding∧n≥3; target=n−2 (zero-based vowel index).
- **computational_principle:** Technical relative position has cardinality guard; lexical economy serves subsequent inheritance.
- **dependencies:** 6.1.159;3.1.3;6.1.218;3.1.96;5.3.69
- **variants:** Three original displays align; differing accent notation in commentary examples not audited.
- **commentary_source:** https://ashtadhyayi.com/sutraani/6/1/217
- **commentary_locator:** Kāśikā; Mahābhāṣya 2654
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Fresh three electronic witnesses.
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt; https://vishvasa.github.io/sanskrit/vyAkaraNam/pANinIyam/mUlAni/mahA-bhAShyam/sarva-prastutiH/6/01/; https://sa.wikisource.org/wiki/महाभाष्यम्/षष्ठोऽध्यायः/प्रथमः_पादः

## 6.1.218 — चङ्यन्यतरस्याम्

- **padaccheda:** चङि । अन्यतरस्याम्
- **anvaya:** चङन्तस्य अन्यतरस्याम् उपोत्तमम् उदात्तं भवति।
- **scope:** Accent; चङ् formation
- **inheritance:** उपोत्तमम् (6.1.217); उदात्तः
- **classification:** विधि
- **conditions:** Caṅ-ending formation with at least three vowels
- **operation:** Optionally assign penultimate udātta; other branch retains default
- **traditional_excerpt:** उपोत्तमग्रहणाद् द्वयोर्न भवति
- **commentary:** Kāśikā gives two alternative accents in चीकरताम्; lack of visible contrast in unaccented text not evidence of identity.
- **examples:** मा हि चीकरताम् (two accented alternatives reported)
- **counterexamples:** मा हि दधत् (two vowels; excluded)
- **exceptions:** मा हि दधत् (two vowels; excluded)
- **precedence:** Kāśikā discusses 6.4.74, 8.1.34, 6.1.186 in example; exact path pending.
- **visibility:** No independent visibility rule identified
- **formalization:** E=CaṅEnding∧n≥3; Allowed=Default∪{n−2}.
- **computational_principle:** Optional operation cannot evade inherited minimum-cardinality guard.
- **dependencies:** 6.1.217;6.1.159;6.4.74;8.1.34;6.1.186
- **variants:** Three originals align; example spelling and accent display vary.
- **commentary_source:** https://sa.wikisource.org/wiki/काशिका/षष्ठोऽध्यायः/प्रथमः_पादः
- **commentary_locator:** Kāśikā 6.1.218
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Fresh three electronic witnesses.
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

## 6.1.219 — मतोः पूर्वमात् संज्ञायां स्त्रियाम्

- **padaccheda:** मतोः । पूर्वम् । आत् । संज्ञायाम् । स्त्रियाम्
- **anvaya:** मतोः पूर्वः अकारः स्त्रियां संज्ञायाम् उदात्तः भवति।
- **scope:** Accent; matup-derived feminine name
- **inheritance:** उदात्तः
- **classification:** विधि
- **conditions:** Matup-derived feminine designation, preceding a/ā qualified by tradition
- **operation:** Accent the preceding a-vowel
- **traditional_excerpt:** मतोः पूर्वः अकार उदात्तो भवति
- **commentary:** Kāśikā supplies one contrasting example for each guard; cites शरादीनां च for lengthening.
- **examples:** उदुम्बरावती; पुष्करावती; वीरणावती; शरावती
- **counterexamples:** इक्षुमती; द्रुमवती; खट्वावती; शरावान्; गवादिनी
- **exceptions:** इक्षुमती; द्रुमवती; खट्वावती; शरावान्; गवादिनी
- **precedence:** General affix accent displaced locally; 6.3.120 lengthening cited.
- **visibility:** Target relative to affix boundary; not arbitrary penultimate position
- **formalization:** E=Matup∧Feminine∧Name∧PrevA; E⇒accent(PrevA).
- **computational_principle:** Affix-relative targeting and independent gender, naming and vowel predicates.
- **dependencies:** 6.1.159;5.2.94;6.3.120;6.1.217;6.1.220
- **variants:** Three original displays align; accent details not fully verified.
- **commentary_source:** https://www.ashtadhyayi.com/kashika/22?scroll=kashika-61095
- **commentary_locator:** Kāśikā 6.1.219
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Fresh three electronic witnesses.
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

## 6.1.220 — अन्तोऽवत्याः

- **padaccheda:** अन्तः । अवत्याः
- **anvaya:** अवतीशब्दान्तस्य स्त्रियां संज्ञायाम् अन्तः उदात्तः भवति।
- **scope:** Accent; feminine names
- **inheritance:** संज्ञायाम्, स्त्रियाम् (6.1.219); उदात्तः
- **classification:** विधि
- **conditions:** Qualified visible avatī-ending feminine name
- **operation:** Final vowel udātta
- **traditional_excerpt:** वत्वं पुनराश्रयात्सिद्धम्
- **commentary:** Kāśikā and Mahābhāṣya distinguish n-deletion and v substitution rather than making all later effects equally invisible.
- **examples:** अजिरवती; खदिरवती; हंसवती; कारण्डवती
- **counterexamples:** राजवती (n-deletion invisible)
- **exceptions:** राजवती (n-deletion invisible)
- **precedence:** Special exception to normal ङीप् accent; interaction with 6.1.219 pending.
- **visibility:** n-deletion treated as asiddha; v substitution recognized owing to dependence (āśraya).
- **formalization:** E=Name∧Feminine∧EndsWith(View_r(x),avatī); target=last vowel.
- **computational_principle:** Visibility depends on particular operation and dependency, not just rule ordering.
- **dependencies:** 6.1.219;8.2.1;8.2.7;8.2.9;6.1.159
- **variants:** Three originals align; Bhāṣya next lemma इर्वत्याः vs ईवत्याः; no canonical change.
- **commentary_source:** https://www.ashtadhyayi.com/kashika/22?scroll=kashika-61095
- **commentary_locator:** Kāśikā 6.1.220; Mahābhāṣya 2657–2658
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Fresh three electronic witnesses.
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt; https://sa.wikisource.org/wiki/महाभाष्यम्/षष्ठोऽध्यायः/प्रथमः_पादः

## 6.1.221 — ईवत्याः

- **padaccheda:** ईवत्याः
- **anvaya:** ईवतीशब्दान्तस्य स्त्रियां संज्ञायाम् अन्तः उदात्तः भवति।
- **scope:** Accent; feminine names
- **inheritance:** अन्तः (6.1.220); संज्ञायाम्, स्त्रियाम् (6.1.219); उदात्तः
- **classification:** विधि
- **conditions:** Qualified īvatī-ending feminine name
- **operation:** Final vowel udātta
- **traditional_excerpt:** ईवतीशब्दान्तस्यान्त उदात्तो भवति
- **commentary:** Kāśikā states feminine naming condition; Bhāṣya discusses need for separate avatyāḥ and īvatyāḥ prescriptions.
- **examples:** अहीवती; कृषीवती; मुनीवती
- **counterexamples:** Non-name or different ending (analytical contrast)
- **exceptions:** Non-name or different ending (analytical contrast)
- **precedence:** Specific accent authorization; full conflict audit pending.
- **visibility:** Related Bhāṣya debate under 6.1.220–221; individual proof pending.
- **formalization:** E=Name∧Feminine∧EndsWith(īvatī); target=last vowel.
- **computational_principle:** Distinct suffix patterns share operation without merging guards.
- **dependencies:** 6.1.219;6.1.220;6.1.159
- **variants:** Primary witnesses ईवत्याः; electronic Bhāṣya heading इर्वत्याः, not adopted.
- **commentary_source:** https://sa.wikisource.org/wiki/काशिका/षष्ठोऽध्यायः/प्रथमः_पादः
- **commentary_locator:** Kāśikā 6.1.221; Bhāṣya 2658
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Fresh three electronic witnesses.
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt; https://sa.wikisource.org/wiki/महाभाष्यम्/षष्ठोऽध्यायः/प्रथमः_पादः

## 6.1.222 — चौ

- **padaccheda:** चौ
- **anvaya:** लुप्तनकारे अञ्चतौ परे पूर्वस्यान्त उदात्तः भवति।
- **scope:** Accent; añc formation
- **inheritance:** अन्तः (6.1.220); उदात्तः; पूर्वस्य reconstructed from commentary
- **classification:** विधि
- **conditions:** Following technical añc form with deleted n; supplementary non-Taddhita qualification
- **operation:** Accent final vowel of preceding member
- **traditional_excerpt:** उदात्तनिवृत्तिस्वरापवादोऽयम्
- **commentary:** Nyāsa explains prior accent and deletion; commentary reports चावतद्धित qualification and alternative व्यवस्थितविभाषा interpretation.
- **examples:** दधीचः; दधीचा; मधूचः
- **counterexamples:** दाधीचः; माधूचः (supplementary Taddhita exclusion)
- **exceptions:** दाधीचः; माधूचः (supplementary Taddhita exclusion)
- **precedence:** Exception to उदात्तनिवृत्तिस्वर (6.1.161); normal suffix accent in Taddhita.
- **visibility:** Requires identity of añc and elision history; not surface substring matching.
- **formalization:** E=AñcAfter∧NDeleted∧¬Taddhita (supplementary); target=LastVowel(PreviousMember).
- **computational_principle:** Accent relocation targets a preceding constituent after context-specific deletion.
- **dependencies:** 6.1.220;6.1.161;6.2.139;6.4.138
- **variants:** Three original witnesses align; Sanskrit Documents header 6.1.216 and shifted references 6.1.155/6.2.138; use master 6.1.161/6.2.139 by lemma.
- **commentary_source:** https://ashtadhyayi.com/sutraani/6/1/222
- **commentary_locator:** Kāśikā, Nyāsa, Padamañjarī
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Fresh three electronic witnesses.
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt; https://sanskritdocuments.org/~sanskrit/learning_tools/ashtadhyayi/vyakhya/6/6.1.222.htm

## 6.1.223 — समासस्य

- **padaccheda:** समासस्य
- **anvaya:** समासस्य अन्तः उदात्तः भवति।
- **scope:** Accent; compound default
- **inheritance:** अन्तः (6.1.220); उदात्तः
- **classification:** विधि
- **conditions:** Compound, absent specialized competing prescription
- **operation:** Final vowel udātta
- **traditional_excerpt:** नानापदस्वरस्यापवादः
- **commentary:** Kāśikā cites स्वरविधौ व्यञ्जनमविद्यमानम् and illustrates consonant-final compounds.
- **examples:** राजपुरुषः; ब्राह्मणकम्बलः; राजपृषत्; ब्राह्मणसमित्
- **counterexamples:** Qualified compound-specific accent rules in 6.2 (analytical contrast)
- **exceptions:** Qualified compound-specific accent rules in 6.2 (analytical contrast)
- **precedence:** Exception to separate word accents; specialized chapter 6.2 rules may supersede.
- **visibility:** Consonants ignored for accent target; Kāśikā cites separate paribhāṣā.
- **formalization:** E=Compound; target=max(VowelPositions); specialized rules evaluated separately.
- **computational_principle:** Default applies to structural domain; last accentable element is not necessarily last character.
- **dependencies:** 6.1.220;6.1.159;6.2.1;6.2.2
- **variants:** Three original displays align; electronic paribhāṣā numbering 37, not independently reconciled.
- **commentary_source:** https://sa.wikisource.org/wiki/काशिका/षष्ठोऽध्यायः/प्रथमः_पादः
- **commentary_locator:** Kāśikā 6.1.223
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Fresh three electronic witnesses.
- Additional sources: https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

## 7.2.33 — सोमे ह्वरितः

- **padaccheda:** सोमे । ह्वरितः
- **anvaya:** छन्दसि सोमे ह्वरतेः निष्ठायाम् ह्वरितः निपात्यते।
- **scope:** Fixed-form prescription; 6.4.1
- **inheritance:** छन्दसि (7.2.31), निष्ठायाम् (7.2.14)
- **classification:** विधि
- **conditions:** Vedic use of hvṛ in Niṣṭhā with Soma referent
- **operation:** Correlated iṭ augment and guṇa
- **traditional_excerpt:** इडागमो गुणश्च निपात्यते
- **commentary:** Kāśikā gives both operations, not separate arbitrary optionalities; secondary Dhātupāṭha display lists ह्वृ कौटिल्ये.
- **examples:** मा नः सोमो ह्वरितः
- **counterexamples:** Non-Soma context (analytical contrast)
- **exceptions:** Non-Soma context (analytical contrast)
- **precedence:** Overrides otherwise applicable no-iṭ and hru substitution; full proof pending.
- **visibility:** No distinct visibility evidence
- **formalization:** E=Vedic∧Hvṛ∧Niṣṭhā∧Soma; E⇒{Iṭ,Guṇa}.
- **computational_principle:** Semantic referent can trigger an exceptional correlated operation bundle.
- **dependencies:** 7.2.31;7.2.14;7.2.8;7.3.84
- **variants:** No new text variant; inherited न इट् is prior blocked default, not result.
- **commentary_source:** https://sanskritvidya.com/panini/7/2/33
- **commentary_locator:** L98–104
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Prior original witness evidence retained.
- Additional sources: https://sanskritvidya.com/dhatu/hvr

## 8.3.109 — सहेः पृतनर्ताभ्यां च

- **padaccheda:** सहेः । पृतना-ऋताभ्याम् । च
- **anvaya:** पृतनर्ताभ्याम् उत्तरस्य सहिसकारस्य षः भवति।
- **scope:** Retroflexion; Tripādī
- **inheritance:** षः (8.3.59); पूर्वपदात् (8.3.106); Vedic domain context to audit
- **classification:** विधि
- **conditions:** Qualified sah following pṛtanā or ṛta; commentary extends ṛti in Saṃhitā
- **operation:** Replace s with ṣ in qualified context
- **traditional_excerpt:** चकारोऽनुक्तसमुच्चयार्थः
- **commentary:** Kāśikā records two explanations for ṛtīṣaham and distinguishes avagraha; displayed Nyāsa belongs to सुञः and excluded.
- **examples:** पृतनाषाहम्; ऋताषाहम्; ऋतीषहम्
- **counterexamples:** ऋतिसहम् in avagraha (Kāśikā)
- **exceptions:** ऋतिसहम् in avagraha (Kāśikā)
- **precedence:** Alternative yogavibhāga versus inclusive ca; no universal extension.
- **visibility:** Saṃhitā vs avagraha changes eligibility via vowel length; Tripādī visibility audit pending.
- **formalization:** E=Sah∧Preceding∈{pṛtanā,ṛta}; extension ṛti guarded by Saṃhitā per Kāśikā.
- **computational_principle:** Alternative interpretive paths can authorize same surface form under boundary condition.
- **dependencies:** 8.3.59;8.3.106;6.3.116;8.2.1
- **variants:** Kāśikā numbering 8.3.107; split versus single rule traditional dispute; master unchanged.
- **commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.3.109.htm
- **commentary_locator:** L12–19
- **evidence_status:** Local lemma-aligned E3; no complete derivation or audit. Prior original witness evidence retained.
- Additional sources: 

## Validation and blockers

59 local dependency observations; 50 novel candidate endpoint pairs; 36 novel graph pairs. Three synthetic coordinate assertions passed. Original text/IDs unchanged. No manuscript audit; no full linguistic derivation; no independent Māheśvara or Gaṇapāṭha collation. Vedic quotations under 7.2.33 and 8.3.109 not independently located. 6.1.222 Vārttika attribution remains pending. R1–R4 untouched, not revalidated. Implementation suspended.


# E3-3983-D733 — continuous detailed research

Date: 2026-12-24. Predecessor E3-3983; no new iteration. All eight work packages.

Initial E3 examination unchanged at 3983; eight additional detailed records; no full audits.

## 1.4.108 — शेषे प्रथमः

**padaccheda**: शेषे । प्रथमः

**anvaya**: मध्यमोत्तमयोः अविषये प्रथमपुरुषसंज्ञा भवति।

**scope**: 1.4.1; person selection 1.4.105–108

**inheritance**: Person designation from 1.4.101 and prior domains 1.4.105, 107; Padamañjarī discontinues उपपद.

**classification**: संज्ञा / residual designation

**conditions**: No eligible co-referential asmad or yuṣmad participant; understood pronoun counts. Padamañjarī reads locative as domain, not adjacent operand.

**operation**: Assign prathama (third person), leaving number selection independent.

**traditional_excerpt**: युष्मदस्मदोरभावः शेषः

**commentary**: Kāśikā defines the residual domain; Padamañjarī distinguishes absence of eligible speech participants from presence of another referent. Bhāṣya examines mixed groups and preference of uttama over madhyama.

**examples**: पचति; पचतः; पचन्ति; त्वं चाहं च पचावः (Bhāṣya contrast)

**counterexamples**: त्वं च देवदत्तश्च पचथः; अहं च देवदत्तश्च पचावः

**formalization**: Let A,Y be eligible first/second-person referents: person=uttama if A, else madhyama if Y, else prathama. Local ordinary joint-subject model only; 1.4.106 special context excluded.

**computational_principle**: Default by complement, not existence of a third-person referent.

**dependencies**: 1.4.105;1.4.107;1.4.101;1.4.102

**precedence**: 1.4.107 prevails over 1.4.105 in Bhāṣya mixed case; 1.4.108 is residual, not a later-number override.

**visibility**: Referential availability independent of overt pronunciation; no new asiddha assertion.

**variants**: Direct URL 1.4.108 gives next lemma; use 1.4.107 URL with Kāśikā heading 1.4.108. No original reading disagreement.

**evidence_status**: Fresh three electronic text witnesses; local lemma-aligned Kāśikā, other sources as specified; full manuscript/derivational audit pending.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.4.107.htm (23; Bālamanoramā 38; Padamañjarī alternate; Mahābhāṣya local propositions 2–4); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html line 367; https://textgridrep.de/browse/49kb7.0 line 694; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt line 8360; https://sanskritvidya.com/hi/panini/1/4/108; https://akshara.ru/sutraani/1/4/108


## 2.1.45 — क्तेनाहोरात्रावयवाः

**padaccheda**: क्तेन । अहोरात्र-अवयवाः

**anvaya**: अहरवयवाः रात्र्यवयवाश्च सप्तम्यन्ताः क्तान्तेन सह विकल्पेन समस्यन्ते।

**scope**: समास; सुप्सुपा; locative tatpuruṣa

**inheritance**: सप्तमी; क्तेन explicit; विभाषा; तत्पुरुष

**classification**: विधि

**conditions**: Locative-denoting proper part of day or night, related to kta-ending member; compound conditions.

**operation**: Authorize qualified Tatpuruṣa compound.

**traditional_excerpt**: कृत्स्नमेवाहः, कृत्स्ना च रात्रिः

**commentary**: Nyāsa contrasts entire day/night with a constituent part. Kāśikā separately admits certain attested forms via bahula.

**examples**: पूर्वाह्णकृतम्; अपराह्णकृतम्; पूर्वरात्रकृतम्; अपररात्रकृतम्

**counterexamples**: अहनि भुक्तम्; रात्रौ वृत्तम् (whole interval); रात्रिवृत्तम् and सन्ध्यगर्जितम् separately attested

**formalization**: E=Locative(x) ∧ ProperPart(x,DayOrNight) ∧ Kta(y) ∧ Related(x,y); E does not quantify the time division.

**computational_principle**: Proper-part predicate differs from membership in a temporal domain.

**dependencies**: 2.1.3;2.1.4;2.1.11;2.1.22;2.1.40;2.1.32

**precedence**: Failure of local guard does not preclude separately attested bahula formations.

**visibility**: Semantic relation, no new visibility proof.

**variants**: Direct 2.1.45 page gives तत्र; aligned 2.1.44 page used. No numerical duration inferred.

**evidence_status**: Fresh three electronic text witnesses; local lemma-aligned Kāśikā, other sources as specified; full manuscript/derivational audit pending.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.1.44.htm (15,21); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html line 427; https://textgridrep.de/browse/49kb7.0 line 784; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt line 9488; 


## 3.3.43 — कर्मव्यतिहारे णच् स्त्रियाम्

**padaccheda**: कर्म-व्यतिहारे । णच् । स्त्रियाम्

**anvaya**: कर्मव्यतिहारे भावे स्त्रियां धातोः णच् प्रत्ययो भवति।

**scope**: भावे 3.3.18; धातोः 3.1.91; कृत् 3.1.93; exact scope endpoints pending

**inheritance**: भावे 3.3.18; धातोः 3.1.91; कृत् 3.1.93

**classification**: विधि

**conditions**: Reciprocal action, feminine event noun, root; lexical blocking and attestations require further evidence.

**operation**: Authorize ṇac; downstream añ 5.4.14, ṅīp 4.1.15 and ai augmentation prohibition 7.3.6.

**traditional_excerpt**: व्यतिहारः परस्परकरणम्

**commentary**: Nyāsa distinguishes action from object and explains rule location outside the feminine adhikāra, allowing coexistence via 3.1.94; not every blocking domain admits ṇac.

**examples**: व्यावक्रोशी; व्यावलेखी; व्यावहासी; व्यावचोरी; व्यावचर्ची; व्यात्युक्षी

**counterexamples**: व्यतिपाकः (masculine); व्यतीक्षा; व्यतीहा (competing अ)

**formalization**: E=ReciprocalAction∧Bhāva∧Feminine; candidate ṇac; conflict resolved by lexical evidence under 3.3.113, not universal permission.

**computational_principle**: Scope location changes competition; bahula is evidence-bounded.

**dependencies**: 3.1.91;3.1.94;3.3.18;3.3.94;3.3.103;3.3.107;3.3.113;5.4.14;4.1.15;7.3.6

**precedence**: Nyāsa reports yuc/ac competing domains and selected exceptions; complete conflict proof pending.

**visibility**: No new visibility rule asserted.

**variants**: Nyāsa heading OCR करमव्यतिहारे; body lemma aligned.

**evidence_status**: Fresh three electronic text witnesses; local lemma-aligned Kāśikā, other sources as specified; full manuscript/derivational audit pending.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.3.43.htm (13,18); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html line 1060; https://textgridrep.de/browse/49kb7.0 line 1939; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt line 23984; 


## 4.2.36 — पितृव्यमातुलमातामहपितामहाः

**padaccheda**: पितृव्य-मातुल-मातामह-पितामहाः

**anvaya**: पितृव्यादयः निर्दिष्टेषु सम्बन्धेषु निपात्यन्ते।

**scope**: 4.1.76 तद्धिताः; 4.1.82; 4.1.83

**inheritance**: No local inherited relation asserted; explicit enumerated forms

**classification**: निपातन (fixed forms)

**conditions**: Specified kinship relation and base; affix/markers reconstructed by traditional propositions, not overt in original rule.

**operation**: Father brother → व्यत्; mother brother → डुलच्; either parent father → डामहच्; grandmother extension षित् supplementary.

**traditional_excerpt**: समर्थविभक्तिः, प्रत्ययः, प्रत्ययार्थो ऽनुबन्धः

**commentary**: Kāśikā explains these properties are inferred from nipātana; Bhāṣya 5352–5355 articulates two distinct affix mappings, shared grandparent affix, feminine extension and Vedic मह alternative.

**examples**: पितृव्यः; मातुलः; मातामहः; पितामहः; पितामही; मातामही (supplementary)

**counterexamples**: No traditional negative example verified; arbitrary relative is not authorized by the local list.

**formalization**: R={(Father,Brother,Vyat),(Mother,Brother,Ḍulac),(Father,Father,Ḍāmahac),(Mother,Father,Ḍāmahac)}; supplementary branches separately tagged.

**computational_principle**: Fixed outputs carry recoverable typed morphology and relations, not merely strings.

**dependencies**: 4.1.76;4.1.82;4.1.83;6.4.143

**precedence**: Exact lexical authorization; no universal extension; original and Vārttika layers separate.

**visibility**: No new complete visibility audit.

**variants**: SD page original heading numbered 4.2.35; Kāśikā 4.2.36. GRETIL and repository align.

**evidence_status**: Fresh three electronic text witnesses; local lemma-aligned Kāśikā, other sources as specified; full manuscript/derivational audit pending.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.2.36.htm (13,18; Mahābhāṣya 283–299); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html line 1548; https://textgridrep.de/browse/49kb7.0 line 2829; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt line 35120; https://sa.wikisource.org/wiki/महाभाष्यम्/चतुर्थोऽध्यायः/द्वितीयः_पादः


## 5.1.132 — योपधाद्गुरूपोत्तमाद्वुञ्

**padaccheda**: य-उपधात् । गुरु-उपोत्तमात् । वुञ्

**anvaya**: योपधात् गुरूपोत्तमात् प्रातिपदिकात् भावकर्मणोः वुञ् भवति।

**scope**: तस्य भावः, कर्मणि च; तद्धिताः, ङ्याप्प्रातिपदिकात्, आ च त्वात्

**inheritance**: तस्य भावः, कर्मणि च; तद्धिताः, ङ्याप्प्रातिपदिकात्, आ च त्वात्

**classification**: विधि

**conditions**: Penultimate phoneme y; penultimate syllable guru in sequence of ≥3; inherited bhāva or karman.

**operation**: Authorize vuñ, whose realized suffix follows other rules.

**traditional_excerpt**: त्रिप्रभृतीनाम् अन्तस्य समीपम् उपोत्तमम्

**commentary**: Kāśikā and Nyāsa specify upottama; Bālamanoramā flags सहायाद्वा attribution as requiring search.

**examples**: रामणीयकम्; वासनीयकम्; साहायकम्/साहाय्यम् (supplementary)

**counterexamples**: विमानत्वम् (no y upadhā); क्षत्रियत्वम् (no guru upottama)

**formalization**: E=UpadhaPhoneme(x)=y ∧ SyllableCount≥3 ∧ Guru(Syllable[n−2]) ∧ (Bhāva∨Karman).

**computational_principle**: Two positional operators use different coordinate spaces.

**dependencies**: 1.1.65;1.4.11;1.4.12;5.1.119;5.1.120;5.1.124;6.1.217

**precedence**: Supplementary optional sahāya reading retained, not independently verified in Bhāṣya.

**visibility**: Phoneme versus syllable coordinates; no new asiddha claim.

**variants**: Kāśikā heading यौपधाद् versus original योपधाद्; Nyāsa heading OCR and numbering shifted.

**evidence_status**: Fresh three electronic text witnesses; local lemma-aligned Kāśikā, other sources as specified; full manuscript/derivational audit pending.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.1.132.htm (14,19,24–26); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html line 2121; https://textgridrep.de/browse/49kb7.0 line 3891; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt line 48392; 


## 6.2.1 — बहुव्रीहौ प्रकृत्या पूर्वपदम्

**padaccheda**: बहुव्रीहौ । प्रकृत्या । पूर्वपदम्

**anvaya**: बहुव्रीहौ पूर्वपदस्थ उदात्तः स्वरितो वा प्रकृत्या अवतिष्ठते।

**scope**: Bahuvrīhi; preserve first-member accent only.

**inheritance**: उदात्त / स्वरित (Kāśikā); 6.1.223 competing general accent

**classification**: विधि / अपवाद

**conditions**: Bahuvrīhi and prior udātta or svarita on first member; all-anudātta first member excluded.

**operation**: Preserve the first member’s relevant accent; not entire original phoneme sequence.

**traditional_excerpt**: स्वभावेन अवतिष्ठते

**commentary**: Kāśikā contrasts default final accent with retained first-member initial, medial, final or svarita accent; if entirely anudātta, default remains.

**examples**: कार्ष्णोत्तरासङ्गाः; यूपवलजः; अध्यापकपुत्रः; ब्रह्मचारिपरिस्कन्दः; मनुष्यनाथः (display मन्ष्यनाथः)

**counterexamples**: समाभ्यागः (first member all anudātta)

**formalization**: If Bahuvrīhi and Accent(first)∈{udātta,svarita}, preserve position/type from first member; else local rule silent, default final accent available.

**computational_principle**: Property-specific retention is not copying full surface state.

**dependencies**: 6.1.152;6.1.179;6.1.223;4.3.152

**precedence**: Explicit exception to compound-final accent; later exceptions not fully audited.

**visibility**: Preserve accent provenance; no general rollback claimed.

**variants**: SD Kāśikā OCR मन्ष्यनाथः and ब्रहमचारि; retain as display defects, normal forms labelled. Nyāsa not freshly obtained.

**evidence_status**: Fresh three electronic text witnesses; local lemma-aligned Kāśikā, other sources as specified; full manuscript/derivational audit pending.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.2.1.htm (13); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html line 2795; https://textgridrep.de/browse/49kb7.0 line 5132; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt line 63920; 


## 7.2.34 — ग्रसितस्कभितस्तभितोत्तभितचत्तविकस्तविशस्तॄशंस्तृशास्तृतरुतृतरूतृवरुतृवरूतृवरुत्रीरुज्ज्वलितिक्षरितिक्षमितिवमित्यमितीति च

**padaccheda**: ग्रसित / स्कभित / स्तभित / उत्तभित / चत्त / विकस्ताः / विशस्तृ / शंस्तृ / शास्तृ / तरुतृ / तरूतृ / वरुतृ / वरूतृ / वरूत्रीः / उज्ज्वलिति / क्षरिति / क्षमिति / वमिति / अमिति / इति / च (Kāśikā segmentation)

**anvaya**: एतानि छन्दसि यथाप्रयोगं निपात्यन्ते।

**scope**: 6.4.1 अङ्गस्य; Vedic local scope; Nyāsa says छन्दसि not continued beyond this rule

**inheritance**: छन्दसि 7.2.31; heterogeneous group-specific operations.

**classification**: निपातन

**conditions**: Vedic domain; lexical entry, affix, prefix and operation vary by group.

**operation**: Group A insert iṭ (4 forms); B suppress iṭ (2); C suppress iṭ before tṛc (3); D u/ū augment (5); E finite forms: śap→i or śap-luk + iṭ as alternative analysis (5).

**traditional_excerpt**: इत्येतानि छन्दसि विषये निपात्यन्ते

**commentary**: Kāśikā distinguishes five families, including ut-prefix restriction, vikastā plural explanation, varūtrī feminine exemplification, and iti as illustration of attested variants.

**examples**: ग्रसितम्/ग्रस्तम्; स्तभितम्/स्तब्धम्; चत्ता/चतिता; तरुतारम्/तरितारम्; उज्ज्वलिति/उज्ज्वलति; RV 10.178.1 तरुतारम्

**counterexamples**: Ordinary language counterparts are not authorized by Vedic fixed form alone; other prefixes of stabhita excluded by commentary.

**formalization**: Partition 19 enumerated items by operation families 4+2+3+5+5; each family has its own guard. No free cross-product or assertion of 19 distinct derivations.

**computational_principle**: Long enumerative rule is a dispatch table of heterogeneous operations.

**dependencies**: 7.2.14;7.2.31;7.2.35;7.2.38;3.1.68;3.1.82

**precedence**: Local exceptional routes, not general iṭ override.

**visibility**: No new full visibility proof; distinguish śap substitution versus deletion+augmentation.

**variants**: Master/SD विकस्तविशस्तॄ and वरुत्री vs repository विकस्ताविशस्तृ and वरूत्री; Kāśikā/GRETIL support latter segmentation. Keep original master unchanged.

**evidence_status**: Fresh three electronic text witnesses; local lemma-aligned Kāśikā, other sources as specified; full manuscript/derivational audit pending.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.2.34.htm (13); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html line 3469–3471; https://textgridrep.de/browse/49kb7.0 line 6377; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt line 79496; https://vedshala.org/rigveda/10/178/1


## 8.3.110 — न रपरसृपिसृजिस्पृशिस्पृहिसवनादीनाम्

**padaccheda**: न । रपर-सृपि-सृजि-स्पृशि-स्पृहि-सवनादीनाम्

**anvaya**: रपरस्य सकारस्य सृप्यादीनां सवनादीनां च मूर्धन्यादेशो न भवति।

**scope**: पूर्वत्रासिद्धम् 8.2.1; संहितायाम् 8.2.108; अपदान्तस्य मूर्धन्यः 8.3.55; इण्कोः 8.3.57 (interactions debated)

**inheritance**: सः 8.3.56

**classification**: प्रतिषेध

**conditions**: Otherwise eligible s-retroflexion; s followed by r, specified roots or savanādi membership.

**operation**: Block local retroflexion; retain s subject to other rules.

**traditional_excerpt**: पूर्वपदातिति प्राप्ते प्रतिषेधः

**commentary**: Kāśikā uses aśvasani inclusion as indirect evidence for retroflexion after non-iṇ antecedent; examples जलाषाहम्, अश्वषाहम्. Alternative prior Bhāṣya interpretation retained but not freshly verified.

**examples**: विस्रब्धः; विसृपः; विसर्जनात्; दिविस्पृशम्; निस्पृहम्; गोसनिम्; अश्वसनिम्

**counterexamples**: जलाषाहम्; अश्वषाहम् (contrast, not universal authorization)

**formalization**: Block=OtherwiseRetroflexible∧(FollowedByR∨NamedRoot∨WitnessQualifiedGaṇa); preserve alternative domain inference as candidate.

**computational_principle**: Prohibition can expose latent upstream domain; not logically conclusive without alternative explanations.

**dependencies**: 8.2.1;8.2.108;8.3.55;8.3.56;8.3.57;8.3.106;8.3.108

**precedence**: Local prohibition against पूर्वपदात् route; complete conflicts pending.

**visibility**: Tripādī scope; no new complete asiddha audit.

**variants**: GRETIL PS_8,3.108 and Kāśikā 8.3.108 vs SD/repository 8.3.110; Kāśikā alternate list differs from independent Gaṇapāṭha witnesses.

**evidence_status**: Fresh three electronic text witnesses; local lemma-aligned Kāśikā, other sources as specified; full manuscript/derivational audit pending.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.3.110.htm (13; independent Gaṇapāṭha group 258); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html line 4082; https://textgridrep.de/browse/49kb7.0 line 7512; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt line 93728; https://www.ashtadhyayi.com/ganapath?highlight=%E0%A4%86%E0%A4%B2&scroll=ganapath-62&search=; https://sanskritvidya.com/hi/library/ganapatha/15


## Supporting evidence
{
  "Mahābhāṣya": [
    {
      "rule": "1.4.108",
      "source": "https://sanskritvidya.com/hi/panini/1/4/108",
      "finding": "mixed participants; first person over second in ordinary qualified case; supplementary debate retained"
    },
    {
      "rule": "4.2.36",
      "source": "https://sa.wikisource.org/wiki/महाभाष्यम्/चतुर्थोऽध्यायः/द्वितीयः_पादः",
      "locator": "283–299",
      "propositions": {
        "5352": "पितृमातृभ्यां भ्रातरि व्यड्डुलचौ",
        "5353": "मातृपितृभ्यां पितरि डामहच्",
        "5354": "मातरि षिच्च",
        "5355": "महो वा छन्दस्यानङोऽवग्रहदर्शनात्"
      }
    }
  ],
  "Gaṇapāṭha": {
    "rule": "8.3.110",
    "sources": [
      "https://www.ashtadhyayi.com/ganapath?highlight=%E0%A4%86%E0%A4%B2&scroll=ganapath-62&search=",
      "https://sanskritvidya.com/hi/library/ganapatha/15"
    ],
    "variants": "group 258 longer list, including बृहस्पतिसव and शकुनिसवन; Sanskrit Vidya shorter list and अस्वसनिम् display; no merged canon"
  },
  "Vedic": {
    "rule": "7.2.34",
    "source": "https://vedshala.org/rigveda/10/178/1",
    "locator": "RV 10.178.1",
    "occurrence": "तरुतारम्",
    "status": "attestation only"
  },
  "Māheśvara": {
    "source": "https://vishvasa.github.io/sanskrit/vyAkaraNam/pANinIyam/meta/articles/svarUpaH/mAheshvara-sUtrANi/",
    "status": "14-unit display rechecked, no new unique count; no manuscript audit"
  },
  "Dhātupāṭha": {
    "status": "Kāśikā/Nyāsa lexical references only; independent index not recovered this run"
  },
  "Uṇādi": {
    "status": "6.2.1 commentary refers to यूप derivation; independent text not checked"
  },
  "new_unique_supporting_count_claimed": false
}

## Validation and limitations
{
  "initial": 3983,
  "detailed": 733,
  "new_detailed": 8,
  "local_dependency_observations": 48,
  "new_dependency_candidates": 37,
  "cumulative_dependency_candidates": 13856,
  "graph_previous": 23754,
  "graph_current": 23766,
  "graph_new": 12,
  "complete_audits": 0,
  "predecessor_members": 37,
  "mounted_matches": 24,
  "synthetic_assertions_passed": 3
}
No complete audit. No fresh independent Dhātupāṭha or Uṇādi check. GRETIL direct find failed; same GRETIL electronic text via TextGrid used, not an independent manuscript. Master readings preserved. R1–R4 not modified or revalidated. Implementation remains suspended.

# Pāṇini continuous textual research — E3-3983-D773

2026-12-25. Prior E3-3983-D765; 8 deeper analyses, 48 local dependency observations, 44 new candidate rows, 17 new numeric graph pairs. Initial 3983; detailed 773; full audits zero.

## 1.1.4 — न धातुलोप आर्धधातुके

- **padaccheda**: न । धातुलोपे । आर्धधातुके
- **anvaya**: धात्वेकदेशलोपनिमित्ते आर्धधातुके तन्निमित्ते गुणवृद्धी न भवतः।
- **inheritance**: इकः, गुणवृद्धी (1.1.3)
- **scope**: Local prohibition, not independent strengthening
- **classification**: प्रतिषेध
- **conditions**: A part of the root is deleted in the relevant ārdhadhātuka environment; guṇa/vṛddhi would be occasioned by that same affix.
- **operation**: Suppress the qualified strengthening only.
- **traditional_excerpt**: धात्वेकदेशो धातुः
- **commentary**: Kāśikā treats root part as dhātu; yaṅ loss before ac illustrates the relation. Nyāsa considers alternative compound analyses; causal guard preferred locally, not global deletion flag.
- **examples**: लोलुवः; पोपुवः; मरीमृजः
- **counterexamples**: लविता (different causal locus); synthetic: unrelated affix deletion
- **dependencies**: 1.1.3;2.4.74;3.1.134;7.3.84;7.3.86;3.4.114
- **exceptions**: Deletion elsewhere does not establish local prohibition.
- **precedence**: Restricts otherwise available guṇa/vṛddhi.
- **visibility**: Track affix identity and deletion provenance; no full visibility audit.
- **formalization**: Block(a,o)=Ardhadhatuka(a) ∧ RootPartLossDueTo(a) ∧ StrengtheningDueTo(o,a).
- **computational_principle**: Inhibition depends on shared causal identity, not mere history of deletion.
- **variants**: Three original readings agree modulo transcription.
- **evidence_status**: Three electronic text displays compared; local commentary examined; not complete audit.
- **commentary_source**: https://www.ashtadhyayi.com/kashika/2
- **Witnesses**: {"Sanskrit Documents": {"url": "https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html", "locator": 16, "text": "न धातुलोप आर्धधातुके"}, "GRETIL": {"url": "https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm", "locator": 57, "text": "na dhātu-lopa ārdhadhātuke"}, "repository": {"url": "https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt", "locator": 80, "text": "न धातुलोप आर्धधातुके"}}
- Additional: https://www.ashtadhyayi.com/kashika/2

## 2.2.4 — प्राप्तापन्ने च द्वितीयया

- **padaccheda**: प्राप्त-आपन्ने । च । द्वितीयया
- **anvaya**: प्राप्तापन्ने द्वितीयान्तेन सह समस्येते, तत्पुरुषश्च भवति।
- **inheritance**: Part-whole and single substrate cease; alternative ordinary compound remains.
- **scope**: समास, सुप्सुपा, विभाषा, तत्पुरुष
- **classification**: विधि
- **conditions**: Qualified prāpta or āpanna with semantically connected accusative.
- **operation**: Authorize exceptional ordering alongside ordinary accusative compound.
- **traditional_excerpt**: एकदेशिना-एकाधिकरणे इति निवृत्तम्
- **commentary**: Nyāsa identifies ordinary rule द्वितीया श्रित... . Padamañjarī discusses shortening, gender and competing bahuvrīhi analysis; accent can distinguish otherwise similar derivations.
- **examples**: प्राप्तजीविकः / जीविकाप्राप्तः; आपन्नजीविकः / जीविकापन्नः
- **counterexamples**: Synthetic: non-accusative partner; no general ban.
- **dependencies**: 2.2.1;2.1.24;2.1.22;1.2.44;1.2.48;6.1.223
- **exceptions**: Other compound analysis can independently yield similar form.
- **precedence**: Ordinary 2.1.24 remains available in master numbering; commentary cites 2.1.23, align by lemma.
- **visibility**: No full accent/visibility proof.
- **formalization**: AllowedOrder={verb-first,accusative-first} for local qualified pair; semantic guards from 2.2.1 are not retained.
- **computational_principle**: Structural reorder authorization can coexist with independent ordinary order.
- **variants**: No original difference; commentary numerical reference differs from master.
- **evidence_status**: Three electronic text displays compared; local commentary examined; not complete audit.
- **commentary_source**: https://www.ashtadhyayi.com/nyaas/7?scroll=nyaas-22008
- **Witnesses**: {"Sanskrit Documents": {"url": "https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html", "locator": 460, "text": "प्राप्तापन्ने च द्वितीयया"}, "GRETIL via TextGrid": {"url": "https://textgridrep.de/browse/49kb7.0", "locator": 843, "text": "prāptāpanne ca dvitīyayā"}, "repository": {"url": "https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt", "locator": 10232, "text": "प्राप्तापन्ने च द्वितीयया"}}
- Additional: https://www.ashtadhyayi.com/nyaas/7?scroll=nyaas-22008

## 3.1.4 — अनुदत्तौ सुप्पितौ

- **padaccheda**: अनुदात्तौ । सुप्-पितौ
- **anvaya**: सुपः पितश्च प्रत्यया अनुदात्ता भवन्ति।
- **inheritance**: प्रत्ययः 3.1.1; default 3.1.3 overridden
- **scope**: प्रत्ययाधिकार
- **classification**: अपवाद / स्वरविधि
- **conditions**: Affix belongs to technical sup inventory or bears p marker.
- **operation**: Assign anudātta to eligible affix.
- **traditional_excerpt**: पूर्वस्यायमपवादः
- **commentary**: Nyāsa excludes interpreting sup as locative plural ending; that ending already qualifies through p marker. In पचति the example concerns शप्, not तिप्; other rules establish the latter accent.
- **examples**: दृषदौ; दृषदः; पचति; पठति
- **counterexamples**: Synthetic: neither sup nor pit — not covered by local exception.
- **dependencies**: 3.1.3;4.1.2;1.3.3;1.2.30;3.1.68
- **exceptions**: Independent accent prescriptions may apply.
- **precedence**: Exception to 3.1.3.
- **visibility**: Affix metadata before marker loss relevant; no complete proof.
- **formalization**: Exception(x)=Sup(x) ∨ Pit(x); default accent if neither and no other exception.
- **computational_principle**: Interpret the technical class rather than homographic member; overlapping reasons do not duplicate the assignment.
- **variants**: SD Sūtrapāṭha अनुदत्तौ vs GRETIL, repository and Kāśikā अनुदात्तौ; preserve master.
- **evidence_status**: Three electronic text displays compared; local commentary examined; not complete audit.
- **commentary_source**: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.1.4.htm
- **Witnesses**: {"Sanskrit Documents": {"url": "https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html", "locator": 664, "text": "अनुदत्तौ सुप्पितौ"}, "GRETIL via TextGrid": {"url": "https://textgridrep.de/browse/49kb7.0", "locator": 1218, "text": "anudāttau sup-pitau"}, "repository": {"url": "https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt", "locator": 14936, "text": "अनुदात्तौ सुप्पितौ"}}
- Additional: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.1.4.htm

## 4.1.4 — अजाद्यतष्टाप्

- **padaccheda**: अजादि-अतः । टाप्
- **anvaya**: अजादिभ्यः अकारान्ताच्च प्रातिपदिकात् स्त्रियां टाप् प्रत्ययो भवति।
- **inheritance**: स्त्रियाम् 4.1.3; प्रातिपदिकात् 4.1.1
- **scope**: प्रत्यय, पर, feminine scope
- **classification**: विधि / lexical exception
- **conditions**: Feminine semantic domain and qualified ajādi member OR short-a-final stem; consider special competing rules.
- **operation**: Authorize ṭāp.
- **traditional_excerpt**: तपरकरणं तत्कालार्थम्
- **commentary**: Kāśikā gives independent functions to ṭ and p; short duration matters. Group membership may override class/age/relation based feminine affixes; special Śūdrā condition includes naming of class and non-mahat prefix; Nyāsa/gaṇa details not globally audited.
- **examples**: अजा; देवदत्ता; क्रुञ्चा; शूद्रा (class)
- **counterexamples**: अजः; देवदत्तः; शूद्री (wife relation); महाशूद्री
- **dependencies**: 4.1.1;4.1.3;1.1.70;1.1.72;4.1.5;4.1.63;3.1.4
- **exceptions**: Qualified other feminine affixes and group conditions; do not equate lexical list with unrestricted suffix.
- **precedence**: Local group-based exceptions to other feminine rules; full conflict audit pending.
- **visibility**: Marker-bearing affix and original base retained; no full audit.
- **formalization**: Eligible(x)=Feminine(x) ∧ (AjadiQualified(x) ∨ ShortAFinal(x)); resolve specialized competition separately.
- **computational_principle**: Lexical and structural alternatives are independent; group entries can carry guards.
- **variants**: Original aligns; Gaṇapāṭha display includes दंष्ट्रा and पूर्वापिहाणा in addition to cited local list; spelling variations.
- **evidence_status**: Three electronic text displays compared; local commentary examined; not complete audit.
- **commentary_source**: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.1.4.htm
- **Witnesses**: {"Sanskrit Documents": {"url": "https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html", "locator": 1331, "text": "अजाद्यतष्टाप्"}, "GRETIL via TextGrid": {"url": "https://textgridrep.de/browse/49kb7.0", "locator": 2426, "text": "ajādy-ataṣ ṭāp"}, "repository": {"url": "https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt", "locator": 30080, "text": "अजाद्यतष्टाप्"}}
- Additional: https://ashtadhyayi.com/ganapath

## 5.2.4 — विभाषा तिलमाषोमाभङ्गाऽणुभ्यः

- **padaccheda**: विभाषा । तिल-माष-उमा-भङ्गा-अणुभ्यः
- **anvaya**: तिलादिभ्यः भवने क्षेत्रे यत् वा खञ् वा भवति।
- **inheritance**: धान्यानां भवने क्षेत्रे खञ् 5.2.1; यत् 5.2.3
- **scope**: तद्धित, समर्थानां प्रथमाद्वा
- **classification**: प्राप्तविभाषा
- **conditions**: Five specified grain stems; field of growth, qualified relation.
- **operation**: Permit yat or retain ordinary khañ.
- **traditional_excerpt**: खञि प्राप्ते वचनं, पक्षे सोऽपि भवति
- **commentary**: Nyāsa and Padamañjarī distinguish ritual enumeration from lexical grain class. Mahābhāṣya display records objection that umā/bhaṅgā are not grains; do not mistake objection for settled reading.
- **examples**: तिल्यम्/तैलीनम्; माष्यम्/माषीणम्; उम्यम्/औमीनम्; भङ्ग्यम्/भाङ्गीनम्; अणव्यम्/आणवीनम्
- **counterexamples**: Synthetic: non-field referent; absence from ritual list is insufficient exclusion.
- **dependencies**: 5.2.1;5.2.3;1.1.44;4.1.76;6.4.146;6.1.78
- **exceptions**: Original rule limited to five; ordinary field formation remains.
- **precedence**: Optional exception to default 5.2.1.
- **visibility**: No full derivational audit.
- **formalization**: Local relation={tila,māṣa,umā,bhaṅgā,aṇu} × {yat,khañ} under FieldGrowth; cardinality 10, not 10 independently proven derivations.
- **computational_principle**: List membership is not closed-world classification; optional exception preserves default branch.
- **variants**: SD अणवीनम् vs later कौमुदी आणवीनम्; lemma avagraha variation; raw an omits affix alternatives but ss includes both.
- **evidence_status**: Three electronic text displays compared; local commentary examined; not complete audit.
- **commentary_source**: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.2.4.htm
- **Witnesses**: {"Sanskrit Documents": {"url": "https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html", "locator": 2129, "text": "विभाषा तिलमाषोमाभङ्गाऽणुभ्यः"}, "GRETIL via TextGrid": {"url": "https://textgridrep.de/browse/49kb7.0", "locator": 3906, "text": "vibhāṣā tila-māṣa-umā-bhaṅgā-aṇubhyaḥ"}, "repository": {"url": "https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt", "locator": 48584, "text": "विभाषा तिलमाषोमाभङ्गाऽणुभ्यः"}}
- Additional: https://ashtadhyayi.com/sutraani/5/2/4

## 6.3.4 — मनसः संज्ञायाम्

- **padaccheda**: मनसः । संज्ञायाम्
- **anvaya**: मनस उत्तरस्यास्तृतीयाया उत्तरपदे संज्ञायामलुग् भवति।
- **inheritance**: तृतीयायाः 6.3.3
- **scope**: अलुक्, उत्तरपदे 6.3.1
- **classification**: प्रतिषेध / अलुक्
- **conditions**: Qualified compound with instrumental manas and naming usage.
- **operation**: Retain instrumental affix rather than delete it.
- **traditional_excerpt**: संज्ञायाम् अलुग् भवति
- **commentary**: Kāśikā and Bālamanoramā contrast proper naming and descriptive use; Nyāsa heading only at inspected SD page.
- **examples**: मनसादत्ता; मनसासङ्गता; मनसागुप्ता (Bālamanoramā)
- **counterexamples**: मनोदत्ता; मनोगुप्ता
- **dependencies**: 6.3.1;6.3.3;6.3.5;2.4.71
- **exceptions**: 6.3.5 separately covers ājñāyin.
- **precedence**: Exception to ordinary sup deletion, not authorization of compounding.
- **visibility**: Lexical root and case identity retained; no full audit.
- **formalization**: BlockLuk=CompoundAuthorized ∧ Stem=manas ∧ Case=Instrumental ∧ NameUse.
- **computational_principle**: Pragmatic naming can alter morphological retention without changing the base.
- **variants**: SD Kāśikā मनसगुप्ता vs Bālamanoramā मनसागुप्ता; keep both as electronic readings.
- **evidence_status**: Three electronic text displays compared; local commentary examined; not complete audit.
- **commentary_source**: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.4.htm
- **Witnesses**: {"Sanskrit Documents": {"url": "https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html", "locator": 3001, "text": "मनसः संज्ञायाम्"}, "GRETIL via TextGrid": {"url": "https://textgridrep.de/browse/49kb7.0", "locator": 5519, "text": "manasaḥ sañjñāyām"}, "repository": {"url": "https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt", "locator": 68768, "text": "मनसः संज्ञायाम्"}}
- Additional: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.4.htm

## 7.3.4 — द्वारादीनां च

- **padaccheda**: द्वारादीनाम् । च
- **anvaya**: द्वारादीनां य्वाभ्यां वृद्धिर्न भवति, पूर्वौ तु ताभ्यामैच् आगमौ भवतः।
- **inheritance**: 7.3.3 correlated prohibition/augmentation; earlier qualified vṛddhi context; relax पदान्त
- **scope**: अङ्गस्य, qualified taddhita
- **classification**: अपवाद / domain extension
- **conditions**: Qualified dvārādi member or traditional tadādi extension, eligible y/v-associated vṛddhi.
- **operation**: Block relevant vṛddhi and insert corresponding ai/au before y/v even without pada-final position.
- **traditional_excerpt**: अपदान्तार्थोऽयम् आरम्भः
- **commentary**: Kāśikā explicitly says this is for non-pada-final cases; accepts initial-member extension. It calls explicit svādhyāya listing redundant under two analyses. Nyāsa preserves competing derivations.
- **examples**: दौवारिकः; दौवारपालम्; सौवरः; वैयल्कशः; सौवस्तिकः; शौवनम्; सौवम्
- **counterexamples**: Synthetic: unlisted non-pada-final y/v with no qualified tadādi relation.
- **dependencies**: 7.3.3;7.2.115;7.2.117;7.2.118;7.3.5;6.4.167;6.4.144
- **exceptions**: Specialized subsequent rules including 7.3.5; group differences unresolved.
- **precedence**: Domain extension of 7.3.3, not literal inheritance of every guard.
- **visibility**: Preserve lexical and compound provenance; no full audit.
- **formalization**: Local E=OtherwiseVṛddhi ∧ QualifiedYV ∧ (PadaFinal ∨ DvaradiQualified); map y→ai, v→au, only in local combined abstraction.
- **computational_principle**: Inheritance can preserve a correlated operation while relaxing a specific guard.
- **variants**: Repository an explicitly retains पदान्ताभ्याम्, while Kāśikā relaxes it. Gaṇa includes स्वग्राम/स्वाध्याय/श्वस्; स्वादु and मृदु separate vs स्वादुमृदु.
- **evidence_status**: Three electronic text displays compared; local commentary examined; not complete audit.
- **commentary_source**: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.3.4.htm
- **Witnesses**: {"Sanskrit Documents": {"url": "https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html", "locator": 3559, "text": "द्वारादीनां च"}, "GRETIL via TextGrid": {"url": "https://textgridrep.de/browse/49kb7.0", "locator": 6546, "text": "dvārādīnāṃ ca"}, "repository": {"url": "https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt", "locator": 81608, "text": "द्वारादीनां च"}}
- Additional: https://ashtadhyayi.com/ganapath?highlight=%E0%A4%B0%E0%A4%B5&scroll=ganapath-11&search=

## 8.1.4 — नित्यवीप्सयोः

- **padaccheda**: नित्य-वीप्सयोः
- **anvaya**: आभीक्ष्ण्ये वीप्सायां च योग्यस्य पदस्य द्वे भवतः।
- **inheritance**: सर्वस्य द्वे 8.1.1; subsequent designation/accent 8.1.2–3
- **scope**: Repetition scope; pad domain in later explanation
- **classification**: विधि
- **conditions**: Repeated action in tiṅ or indeclinable kṛt; distributive pervasion in sup forms.
- **operation**: Repeat entire qualified expression twice.
- **traditional_excerpt**: आभीक्ष्ण्यं च क्रियाधर्मः
- **commentary**: Kāśikā distinguishes repeated action from distributive intent across distinct referents; yaṅ independently denotes repetition. Mahābhāṣya excludes permanent existence from local nitya.
- **examples**: पचति पचति; भुक्त्वा भुक्त्वा व्रजति; ग्रामो ग्रामो रमणीयः
- **counterexamples**: हिमवान्; समुद्र (permanent existence, not iterative action)
- **dependencies**: 8.1.1;8.1.2;8.1.3;3.1.22;3.4.22;1.4.14;8.1.16
- **exceptions**: Yaṅ may express repetition independently; repeated yaṅ context further differentiated.
- **precedence**: Does not equate repeated semantic events with arbitrary number of copies.
- **visibility**: Separate occurrence identity and accent; full ordering audit pending.
- **formalization**: Eligible=(IterativeAction ∧ (Ting ∨ IndeclinableKrt)) ∨ (DistributiveIntent ∧ Sup); output=(x,x).
- **computational_principle**: Same duplication operation serves distinct semantic predicates; semantic cardinality does not fix copy count.
- **variants**: Originals agree; Mahābhāṣya digital OCR damaged; use corroborating Sanskrit Vidya display.
- **evidence_status**: Three electronic text displays compared; local commentary examined; not complete audit.
- **commentary_source**: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.1.4.htm
- **Witnesses**: {"Sanskrit Documents": {"url": "https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html", "locator": 3789, "text": "नित्यवीप्सयोः"}, "GRETIL via TextGrid": {"url": "https://textgridrep.de/browse/49kb7.0", "locator": 6963, "text": "nitya-vīpsayoḥ"}, "repository": {"url": "https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt", "locator": 86816, "text": "नित्यवीप्सयोः"}}
- Additional: https://sanskritvidya.com/hi/library/mahabhasya/31

## Supporting corpus
{
  "Mahabhasya": [
    {
      "id": "8.1.4",
      "url": "https://sanskritvidya.com/hi/library/mahabhasya/31",
      "finding": "nitya as repeated action, not permanence",
      "status": "local direct passage read"
    },
    {
      "id": "5.2.4",
      "url": "https://akshara.ru/sutraani/5/2/4",
      "finding": "5699 तिलादिभ्यः खञ्ञ्च; 5701 उमाभङ्गयोरधान्यत्वात्; both appear in objection sequence; ending conclusion not independently located",
      "status": "partial; separate from original"
    }
  ],
  "Ganapatha": [
    {
      "id": "4.1.4",
      "group": "45",
      "url": "https://ashtadhyayi.com/ganapath",
      "variants": "दंष्ट्रा, पूर्वापिहाणा and spelling variations compared with local Kāśikā"
    },
    {
      "id": "7.3.4",
      "group": "244",
      "url": "https://ashtadhyayi.com/ganapath?highlight=%E0%A4%B0%E0%A4%B5&scroll=ganapath-11&search=",
      "variants": "स्वग्राम, स्वाध्याय, श्वस्; स्वादु/मृदु separated vs स्वादुमृदु; commentary treats स्वाध्याय as redundant"
    }
  ],
  "Māheśvara": "Prior evidence retained; no fresh comparison",
  "Dhātupāṭha": "Prior evidence retained; no fresh comparison",
  "Uṇādi": "Prior evidence retained; no fresh comparison",
  "supporting_unique_increase": 0
}

## Correction
Prior D749 illustration assigned आनङृतो द्वन्द्वे to 6.3.24; SD lines 3021–3023 and GRETIL/TextGrid 5555–5559 place it at 6.3.25, after विभाषा स्वसृपत्योः 6.3.24. Preserve original historical report; scope endpoint correction by lemma, audit pending. Master 6.3.24=विभाषा स्वसृपत्योः; master 6.3.25=आनङ् ऋतो द्वंद्वे.

## Limitations
Direct downloads failed DNS; bounded web pages used. Direct GRETIL returned errors after 1.1.4; same electronic text via TextGrid for seven. Master text untouched. No complete manuscript, derivational, visibility or mathematical audit. R1–R4 untouched and not revalidated; all implementation suspended. Three synthetic assertions passed, no linguistic proof.



# E3-3983-D789 — continuous research, 2026-12-25

Predecessor D781: 72 archive members CRC verified. Eight new detailed records, 789 cumulative / 3983. No complete audits. 45 dependency observations, 41 new candidate pairs, 14 new graph pairs. Original master fields preserved.

## 1.1.6 दीधीवेवीटाम्

**id:** 1.1.6

**original:** दीधीवेवीटाम्

**padaccheda:** दीधी-वेवी-इटाम्

**anvaya:** दीधीवेव्योः इटश्च इकः गुणवृद्धी न भवतः।

**inheritance:** इकः गुणवृद्धी 1.1.3; न 1.1.4

**scope:** Local inhibition

**classification:** प्रतिषेध

**conditions:** Otherwise eligible strengthening of ik in named roots or technical iṭ augment

**operation:** Suppress candidate strengthening

**traditional_excerpt:** वृद्धिरिटो न संभवति

**commentary:** Kāśikā explains that only light-penultimate guṇa is at issue for iṭ; Bhāṣya challenges necessity for Vedic roots using attested strengthening, so do not treat the printed prohibition as an unqualified statement about all Vedic usage.

**examples:** आदीध्यनम्; आदीध्यकः; आवेव्यनम्; कणिता श्वः; रणिता श्वः

**counterexamples:** दीधेत्/अदीधयुः as Bhāṣya-reported Vedic objections (not fresh attestation)

**exceptions:** Bhāṣya alternative analysis and Vedic attestation unresolved

**precedence:** Local inhibition of otherwise eligible operation; not a universal vowel ban

**visibility:** Identify technical augment versus identical vowel; no complete visibility audit

**formalization:** Block(o)=Eligible(o) AND TargetOwner(o)∈{dīdhī,vevī,iṭ}; separately record Vedic objection

**computational_principle:** Type-specific target restriction; a prohibition may have a vacuous branch for an impossible operation

**variants:** SD Kāśikā examples आदीछ्यनम्/आदीद्यकः damaged versus Prathamāvṛtti and Bhāṣya; original displays align after segmentation.

**dependencies:** 1.1.3;1.1.4;7.3.86;7.2.35

**source:** https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.1.6.htm

**commentary_locator:** SD 18–27; Bhāṣya Āhnika 4 under 1.1.6

**status:** Detailed local extraction; reconstructed anvaya and provisional mathematical model; full audit pending.

**extraction_level:** E3

**evidence_status:** Three electronic Sūtrapāṭha displays compared; local Kāśikā read; no manuscript or complete derivation audit.

**witness_gretil:** dīdhī-vevī-iṭām

**witness_gretil_url:** https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm

**additional_sources:** ['https://ashtadhyayi.com/bhashya/4']

**fresh_witnesses:** {'Sanskrit Documents': {'url': 'https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'locator': 18, 'text': 'दीधीवेवीटाम्'}, 'GRETIL': {'url': 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'locator': 61, 'text': 'dīdhī-vevī-iṭām'}, 'repository': {'url': 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'locator': 128, 'text': 'दीधीवेवीटाम्'}}

## 2.2.6 नञ्

**id:** 2.2.6

**original:** नञ्

**padaccheda:** नञ्

**anvaya:** नञ् समर्थेन सुबन्तेन सह समस्यते, तत्पुरुषश्च भवति।

**inheritance:** समासः 2.1.3; सुप्सुपा 2.1.4; विभाषा 2.1.11; तत्पुरुष domain

**scope:** Tatpuruṣa compounding

**classification:** विधि

**conditions:** Technical nañ + semantically compatible subanta

**operation:** Authorize tatpuruṣa compound

**traditional_excerpt:** उत्तरपदार्थसदृशः समासार्थो जायते

**commentary:** Nyāsa discusses why neither bare absence nor an unmodified positive referent accounts for abrahmaṇa; resemblance is invoked in the described analysis. Technical ñ disambiguates downstream deletion.

**examples:** अब्राह्मणः; अवृषलः

**counterexamples:** पामनपुत्रः (not technical nañ, marker discussion)

**exceptions:** Other nañ meanings and compound classifications not audited

**precedence:** Compound authorization distinct from subsequent n deletion

**visibility:** Retain nañ technical identity after marker loss; no global ordering claim

**formalization:** Compound(Nañ,x) if Compatible(x); semantic domain C(x)∩¬P(x) only for local resemblance analysis

**computational_principle:** Negation can be context-restricted rather than complement of the entire universe

**variants:** SD Nyāsa OCR-like ब्राआहृण forms; downstream नलोपो नञः numbered 6.3.72 in local display; master lemma alignment pending.

**dependencies:** 2.1.1;2.1.3;2.1.4;2.1.11;6.3.73

**source:** https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.2.6.htm

**commentary_locator:** SD 14–20

**status:** Detailed local extraction; reconstructed anvaya and provisional mathematical model; full audit pending.

**extraction_level:** E3

**evidence_status:** Three electronic Sūtrapāṭha displays compared; local Kāśikā read; no manuscript or complete derivation audit.

**witness_gretil:** nañ

**witness_gretil_url:** https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm

**additional_sources:** []

**fresh_witnesses:** {'Sanskrit Documents': {'url': 'https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'locator': 462, 'text': 'नञ्'}, 'GRETIL': {'url': 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'locator': 814, 'text': 'nañ'}, 'repository': {'url': 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'locator': 10280, 'text': 'नञ्'}}

## 3.1.6 मान्बधदान्शान्भ्यो दीर्घश्चाभ्यासस्य

**id:** 3.1.6

**original:** मान्बधदान्शान्भ्यो दीर्घश्चाभ्यासस्य

**padaccheda:** मान्-बध-दान्-शान्भ्यः । दीर्घः । च । अभ्यासस्य

**anvaya:** मान्बधदान्शान्भ्यः सन् भवति अभ्यासस्य च इकारस्य दीर्घः।

**inheritance:** सन् 3.1.5; वा 3.1.7 per Kāśikā

**scope:** प्रत्ययः 3.1.1 and associated defaults

**classification:** विधि; correlated operations

**conditions:** Four specified roots in qualified senses; san branch

**operation:** Authorize san and lengthen reduplicative i

**traditional_excerpt:** सन् प्रत्ययो भवति

**commentary:** Kāśikā supplies four roots, semantic qualifications and optionality from following rule; Bālamanoramā reads आभ्यासस्य as modification of abhyāsa and links it to i substitution.

**examples:** मीमांसते; बीभत्सते; दीदांसते; शीशांसते

**counterexamples:** मानयति; बाधयति; दानयति; निशानयति (non-san examples)

**exceptions:** No exhaustive semantic list established; alternative segmentation आभ्यासस्य retained

**precedence:** Lengthening linked to san, not unconditional root-vowel change

**visibility:** Keep abhyāsa occurrence distinct from base; ordering requires derivation audit

**formalization:** SanBranch(r) ⇒ AddSan(r) AND LengthenAbhyasaI(r)

**computational_principle:** Coupled updates share a branch choice; later rule can supply optionality

**variants:** Repository splits अभ्यासस्य; Bālamanoramā explicitly proposes आभ्यासस्य; no emendation.

**dependencies:** 3.1.1;3.1.5;3.1.7;6.1.1;7.4.79

**source:** https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.1.6.htm

**commentary_locator:** SD 12–13, 21–22

**status:** Detailed local extraction; reconstructed anvaya and provisional mathematical model; full audit pending.

**extraction_level:** E3

**evidence_status:** Three electronic Sūtrapāṭha displays compared; local Kāśikā read; no manuscript or complete derivation audit.

**witness_gretil:** mān-badha-dān-śānbhyo dīrghaś ca abhyāsasya

**witness_gretil_url:** https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm

**additional_sources:** []

**fresh_witnesses:** {'Sanskrit Documents': {'url': 'https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'locator': 666, 'text': 'मान्बधदान्शान्भ्यो दीर्घश्चाभ्यासस्य'}, 'GRETIL': {'url': 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'locator': 1190, 'text': 'mān-badha-dān-śānbhyo dīrghaś ca abhyāsasya'}, 'repository': {'url': 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'locator': 14984, 'text': 'मान्बधदान्शान्भ्यो दीर्घश्चाभ्यासस्य'}}

## 4.1.6 उगितश्च

**id:** 4.1.6

**original:** उगितश्च

**padaccheda:** उगितः । च

**anvaya:** उगिच्छब्दरूपान्तात् प्रातिपदिकात् स्त्रियां ङीप् भवति।

**inheritance:** ङीप् 4.1.5; स्त्रियाम् 4.1.3; relevant प्रातिपदिक 4.1.1

**scope:** Feminine affix domain

**classification:** विधि

**conditions:** Qualified terminal ugit element (phoneme, affix or stem); feminine meaning; root exceptions separately

**operation:** Authorize ṅīp

**traditional_excerpt:** यदि वर्ण उगित् सम्भवति, यदि प्रत्ययः

**commentary:** Nyāsa explicitly distinguishes phoneme, affix, stem as carriers; Mahābhāṣya debates terminal inclusion, root exclusion and añc restriction.

**examples:** भवती; अतिभवती; पचन्ती; यजन्ती; गोमती; अर्वती

**counterexamples:** उखास्रत्; पर्णध्वत् ब्राह्मणी

**exceptions:** अञ्चतेश्चोपसंख्यानम्; root exclusions and alternative semantic explanation separately recorded

**precedence:** Later 4.1.8 optionality analysis is व्यवस्थितविभाषा, not universal free choice

**visibility:** Technical markers belong to typed constituent; retain marker provenance

**formalization:** E(s)=Feminine(s) AND ExistsTerminalUgitCarrier(s) AND QualifiedRootPolicy(s)

**computational_principle:** A designation can be queried across multiple constituent types without conflating them

**variants:** Bhāṣya witness अञ्ञ्चतेः vs Kāśikā अञ्चतेः; SD example damage. Original aligns.

**dependencies:** 4.1.1;4.1.3;4.1.5;4.1.8;1.1.72;6.4.127;3.2.75

**source:** https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.1.6.htm

**commentary_locator:** SD 12, 23; Bhāṣya 5127–5129

**status:** Detailed local extraction; reconstructed anvaya and provisional mathematical model; full audit pending.

**extraction_level:** E3

**evidence_status:** Three electronic Sūtrapāṭha displays compared; local Kāśikā read; no manuscript or complete derivation audit.

**witness_gretil:** ugitaś ca

**witness_gretil_url:** https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm

**additional_sources:** ['https://ashtadhyayi.com/sutraani/4/1/6?expand=sutra-commentary-sudha-region&scroll=sutra-commentary-sudha-region']

**fresh_witnesses:** {'Sanskrit Documents': {'url': 'https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'locator': 1333, 'text': 'उगितश्च'}, 'GRETIL': {'url': 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'locator': 2398, 'text': 'ugitaś ca'}, 'repository': {'url': 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'locator': 30128, 'text': 'उगितश्च'}}

## 5.2.6 यथामुखसंमुखस्य दर्शनः खः

**id:** 5.2.6

**original:** यथामुखसंमुखस्य दर्शनः खः

**padaccheda:** यथामुख-संमुखस्य । दर्शनः । खः

**anvaya:** यथामुखसम्मुखाभ्यां समर्थाभ्यां दर्शनार्थे खः प्रत्ययो भवति।

**inheritance:** Taddhita 4.1.76; compatible base 4.1.82; general affix scope

**scope:** Taddhita semantic domain

**classification:** विधि

**conditions:** Specified bases and mirror-like locus of reflection

**operation:** Authorize kha

**traditional_excerpt:** निपातनात् सादृश्येऽव्ययीभावः

**commentary:** Kāśikā defines darśana as a reflection-support such as a mirror. Nyāsa examines exceptional resemblance compound despite 2.1.7 and alternative case compatibility analyses.

**examples:** यथामुखीनः; सम्मुखीनः

**counterexamples:** Ordinary resemblance yathā construction under 2.1.7 is not independently licensed by that rule (commentary objection)

**exceptions:** Fixed-form authorization permits exceptional avyayībhāva; competing case analyses remain

**precedence:** Specific lexical authorization, not global repeal of असादृश्ये

**visibility:** Retain compound analysis and semantic case separate

**formalization:** E(b,x)=b∈{yathāmukha,sammukha} AND ReflectionLocus(x); exceptional compound licensing separate

**computational_principle:** Lexical licensing may override structural eligibility without changing the general rule

**variants:** संमुख in SD/repository original vs सम्मुख in GRETIL/Kāśikā and repository pc; Nyāsa example यतामुखीनः damaged.

**dependencies:** 2.1.7;4.1.76;4.1.82;2.4.83;3.3.117

**source:** https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.2.6.htm

**commentary_locator:** SD 12–19

**status:** Detailed local extraction; reconstructed anvaya and provisional mathematical model; full audit pending.

**extraction_level:** E3

**evidence_status:** Three electronic Sūtrapāṭha displays compared; local Kāśikā read; no manuscript or complete derivation audit.

**witness_gretil:** yathāmukha-sammukhasya darśanaḥ khaḥ

**witness_gretil_url:** https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm

**additional_sources:** []

**fresh_witnesses:** {'Sanskrit Documents': {'url': 'https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'locator': 2131, 'text': 'यथामुखसंमुखस्य दर्शनः खः'}, 'GRETIL': {'url': 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'locator': 3878, 'text': 'yathāmukha-sammukhasya darśanaḥ khaḥ'}, 'repository': {'url': 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'locator': 48632, 'text': 'यथामुखसंमुखस्य दर्शनः खः'}}

## 6.3.6 आत्मनश्च पूरणे

**id:** 6.3.6

**original:** आत्मनश्च पूरणे

**padaccheda:** आत्मनः । च । पूरणे

**anvaya:** आत्मनः तृतीयायाः पूरणप्रत्ययान्ते उत्तरपदे अलुक् भवति।

**inheritance:** तृतीयायाः 6.3.3; अलुक् उत्तरपदे 6.3.1

**scope:** Aluk and right-member scopes

**classification:** विधि

**conditions:** Instrumental of ātman in qualified compound with ordinal-affix-ending right member

**operation:** Retain instrumental ending

**traditional_excerpt:** पूरणप्रत्ययान्त उत्तरपदे

**commentary:** Nyāsa interprets pūraṇa through the technical ordinal-affix authority, not literal word; examines independent instrumental and compound licenses. Bahuvrīhi counterexample has nominative structure.

**examples:** आत्मनापञ्चमः; आत्मनाषष्ठः

**counterexamples:** आत्मचतुर्थः (bahuvrīhi analysis)

**exceptions:** Alternative instrumental/compound authorization routes; supplementary occurrence under 6.3.5 separate

**precedence:** Aluk only after case and compounding eligible

**visibility:** Right-member technical suffix and compound structure, not surface numeral alone

**formalization:** Retain(s)=AtmanInstrumental(s) AND Compound(s) AND OrdinalAffixFinal(Right(s))

**computational_principle:** A retention rule depends on independently licensed structure and typed right-member suffix

**variants:** SD commentary heading parenthesizes पूरणे but original inventory and GRETIL/repository include it; prior Bhāṣya supplementary occurrence not double-counted.

**dependencies:** 6.3.1;6.3.3;5.2.48;5.2.49;5.2.51;2.3.18;2.1.32;2.2.24

**source:** https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.6.htm

**commentary_locator:** SD 12–19

**status:** Detailed local extraction; reconstructed anvaya and provisional mathematical model; full audit pending.

**extraction_level:** E3

**evidence_status:** Three electronic Sūtrapāṭha displays compared; local Kāśikā read; no manuscript or complete derivation audit.

**witness_gretil:** ātmanaś ca pūraṇe

**witness_gretil_url:** https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm

**additional_sources:** []

**fresh_witnesses:** {'Sanskrit Documents': {'url': 'https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'locator': 3003, 'text': 'आत्मनश्च पूरणे'}, 'GRETIL': {'url': 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'locator': 5491, 'text': 'ātmanaś ca pūraṇe'}, 'repository': {'url': 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'locator': 68816, 'text': 'आत्मनश्च पूरणे'}}

## 7.3.6 न कर्मव्यतिहारे

**id:** 7.3.6

**original:** न कर्मव्यतिहारे

**padaccheda:** न । कर्मव्यतिहारे

**anvaya:** कर्मव्यतिहारे वृद्धिप्रतिषेधः ऐजागमश्च न भवतः।

**inheritance:** Correlated operations 7.3.3; relevant taddhita vṛddhi context

**scope:** अङ्गस्य 6.4.1

**classification:** प्रतिषेध of compound operation

**conditions:** Reciprocal-action derivational context with otherwise applicable preceding pair

**operation:** Cancel strengthening prohibition and aic augmentation

**traditional_excerpt:** प्रतिषेधागमयोरयं प्रतिषेधः

**commentary:** Nyāsa explains two prohibitions restore the ordinary effect: vṛddhi remains available; separate authorization from 7.2.117 etc still needed.

**examples:** व्यावक्रोशी; व्यावलेखी; व्याववर्ती; व्यावहासी

**counterexamples:** Nonreciprocal context: rule unavailable (model negative)

**exceptions:** Do not infer vṛddhi if independently ineligible

**precedence:** Local exception to prohibition-plus-augmentation pair

**visibility:** Track paired operation and its cancellation separately; no global temporal claim

**formalization:** If Reciprocal AND PairEligible then cancel pair; VṛddhiAllowed=BaseEligible AND NOT OtherBlock

**computational_principle:** Cancellation of an inhibition restores eligibility, not unconditional execution

**variants:** Nyāsa example व्यावक्रोशो / व्याक्रोशी vs Kāśikā व्यावक्रोशी; root examples differ from Kāśikā list.

**dependencies:** 7.3.3;7.2.117;7.2.118;3.3.43;5.4.14;4.1.15

**source:** https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.3.6.htm

**commentary_locator:** SD 14–19

**status:** Detailed local extraction; reconstructed anvaya and provisional mathematical model; full audit pending.

**extraction_level:** E3

**evidence_status:** Three electronic Sūtrapāṭha displays compared; local Kāśikā read; no manuscript or complete derivation audit.

**witness_gretil:** na karmavyatihāre

**witness_gretil_url:** https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm

**additional_sources:** []

**fresh_witnesses:** {'Sanskrit Documents': {'url': 'https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'locator': 3561, 'text': 'न कर्मव्यतिहारे'}, 'GRETIL': {'url': 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'locator': 6518, 'text': 'na karmavyatihāre'}, 'repository': {'url': 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'locator': 81656, 'text': 'न कर्मव्यतिहारे'}}

## 8.1.6 प्रसमुपोदः पादपूरणे

**id:** 8.1.6

**original:** प्रसमुपोदः पादपूरणे

**padaccheda:** प्र-सम्-उप-उदः । पादपूरणे

**anvaya:** प्रसमुपोदां द्वे भवतः यदि द्विर्वचनेन पादः पूर्यते।

**inheritance:** सर्वस्य द्वे 8.1.1

**scope:** Word duplication scope

**classification:** विधि

**conditions:** Specified preverbs; repetition completes Vedic metrical pāda

**operation:** Duplicate qualified expression

**traditional_excerpt:** सामार्थ्याच् छन्दस्येव एतद् विधानम्

**commentary:** Kāśikā limits to Vedic use by contextual inference; Nyāsa explains completion as an outcome of duplication rather than a pre-existing fact.

**examples:** प्रप्रायम्; संसमिद्युवसे वृषन्; उपोप मे; उदुदु

**counterexamples:** प्र देवं देव्या धिया (no pāda-completion need)

**exceptions:** Vedic inference, not unrestricted repetition of every short pāda; exact metrical derivations pending

**precedence:** Local semantic trigger distinct from nitya/vīpsā and other repetition rules

**visibility:** Evaluate prospective outcome; do not require already completed pāda

**formalization:** E(s,p)=Vedic(p) AND s∈{pra,sam,upa,ud} AND Completes(Duplicate(s),p)

**computational_principle:** A guard can be defined by a candidate operation’s resulting state

**variants:** SD Kāśikā heading प्रसमुपौदः vs original प्रसमुपोदः; text has damaged पूर्वते; independent RV 10.191.1 attests sam repetition, not full derivation.

**dependencies:** 8.1.1;8.1.2;8.1.3;2.3.37;5.4.106

**source:** https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html

**commentary_source:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.1.6.htm

**commentary_locator:** SD 14–19; RV 10.191.1 separate attestation

**status:** Detailed local extraction; reconstructed anvaya and provisional mathematical model; full audit pending.

**extraction_level:** E3

**evidence_status:** Three electronic Sūtrapāṭha displays compared; local Kāśikā read; no manuscript or complete derivation audit.

**witness_gretil:** pra-sam-upa-udaḥ pādapūraṇe

**witness_gretil_url:** https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm

**additional_sources:** ['https://theaum.org/pages/hinduism/books/text/vedas/rigveda_translated/10/rigveda_10_191']

**fresh_witnesses:** {'Sanskrit Documents': {'url': 'https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html', 'locator': 3791, 'text': 'प्रसमुपोदः पादपूरणे'}, 'GRETIL': {'url': 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm', 'locator': 6935, 'text': 'pra-sam-upa-udaḥ pādapūraṇe'}, 'repository': {'url': 'https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt', 'locator': 86864, 'text': 'प्रसमुपोदः पादपूरणे'}}

## Limits

- Electronic text, not manuscript authentication
- No fresh independent Dhātupāṭha, Gaṇapāṭha, Māheśvara or Uṇādi collation
- Reconstructed anvaya and models provisional; no complete derivation verification
- Local citation numbers and damaged electronic readings pending alignment
R1–R4 not modified or revalidated; implementation suspended.
Next: 1.1.7, 2.2.7, 3.1.7, 4.1.7, 5.2.7, 6.3.7, 7.3.7, 8.1.7

# Continuous research E3-3983-D797

Resumed E3-3983-D789; 77 archive members CRC verified, 21 mounted files equal. Master 3983 originals unchanged; 797 unique deeper records; 3186 remain. 52 local dependency observations; 48 new candidate pairs; 25 new graph pairs. No complete audit.

- 1.1.7 हलोऽनन्तराः संयोगः: Kāśikā gives two- and three-consonant examples and contrasts nonconsonants and vowel-separated consonants. Mahābhāṣya explicitly debates aggregate versus adjacent pairs and avagraha; do not assume maximal-run-only as universal. **Principle:** A designation can belong to a span rather than each element; granularity is a consumer-sensitive question. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.1.7.htm
- 2.2.7 ईषदकृता: Nyāsa treats optionality as systematically restricted, not arbitrary. Pīta and unnata can be treated as underived for this local analysis despite apparent kṛt morphology. **Principle:** Lexical category and derivational analysis may be independent guards. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.2.7.htm
- 3.1.7 धातोः कर्मणः समानकर्तृकादिच्छायां वा: Kāśikā excludes attachment to entire prefixed expression; distinguishes instrument relation and mere knowledge. Reports conjecture/fear extension and desire-san recursion prohibition separately. Bhāṣya tests recursion and allows new san after non-desire san (juguptsā etc.). **Principle:** Equality constraint over semantic role bindings; optional expression strategies are not random independent edits. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.1.7.htm
- 4.1.7 वनो र च: Kāśikā says ṅīp already available by 4.1.5, so purpose is coupled r. Nyāsa treats vano na haśaḥ as restricted, not universal (śarvarī despite haś-final root). It also derives managed optionality from 4.1.8. **Principle:** A specialized rule may correlate an already available affix with a new stem change. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.1.7.htm
- 5.2.7 तत्सर्वादेः पथ्यङ्गकर्मपत्रपात्रं व्याप्नोति: Nyāsa distinguishes whole compound as object from its component nouns; interprets latter as base qualifiers. Compound-final a after path does not erase its eligibility, because samāsānta belongs to compound. **Principle:** Semantic object scope and morphological membership must be independently represented. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.2.7.htm
- 6.3.7 वैयाकरणाख्यायां चतुर्थ्याः: Nyāsa rejects narrower meaning “designation made in a grammar”; terms used by grammarians count. Separates next sūtra parasya ca. Discusses yogavibhāga of caturthī for compounding. **Principle:** Usage-based technical domain distinct from source-document provenance. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.7.htm
- 7.3.7 स्वागतादीनां च: Kāśikā and Nyāsa distinguish ordinary conduct meaning of vyavahāra from reciprocal action; 7.3.6 would already cover latter. svapati eligibility arises from sva in dvārādi and tadādi extension. **Principle:** Exceptions can be redundant in one semantic sense and necessary in another; membership is versioned. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.3.7.htm
- 8.1.7 उपर्यध्यधसः सामीप्ये: Nyāsa says physical proximity alone is insufficient; speaker must intend proximity. Temporal example can denote recent past or near future. Mentions supplementary accusative construction for spatial example. **Principle:** Semantic intent can determine operation eligibility even with identical objective facts. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.1.7.htm

## E3-3983-D797 — provisional local abstractions

- 1.1.7: S(i,j): j-i≥2 AND all sounds in [i,j) ∈ Hal; whether maximal or overlapping groups is interpretation-specific.. A designation can belong to a span rather than each element; granularity is a consumer-sensitive question.
- 2.2.7: E=IsIshat AND Supanta AND QualityDenoting AND NonKrtAnalysis; qualification scope alternative retained.. Lexical category and derivational analysis may be independent guards.
- 3.1.7: E=Desire(d) AND Object(d,e) AND Agent(d)=Agent(e); output set {phrase,san(root(e))} under local guards.. Equality constraint over semantic role bindings; optional expression strategies are not random independent edits.
- 4.1.7: E=Feminine AND EndsWithTechnicalVan AND QualifiedContext; O=(ReplaceFinalNWithR,AddNgip); block pair in attested exception.. A specialized rule may correlate an already available affix with a new stem change.
- 5.2.7: E=StartsWithConstituent(sarva) AND LastLexicalMember∈{path,anga,karman,patra,patra-vessel} AND Pervades(object=whole base).. Semantic object scope and morphological membership must be independently represented.
- 6.3.7: E=Stem(ātman) AND Case(Dative) AND Compound AND TechnicalUsageByGrammarians; Block(SupDeletion).. Usage-based technical domain distinct from source-document provenance.
- 7.3.7: E=Member(group,witness) AND RelevantSense AND PairEligible; disable pair; independently evaluate ordinary operation.. Exceptions can be redundant in one semantic sense and necessary in another; membership is versioned.
- 8.1.7: E=ListedExpression AND Intended(Proximity(spatial OR temporal)); PhysicalNear alone does not imply E.. Semantic intent can determine operation eligibility even with identical objective facts.

Three synthetic checks passed: agent equality cardinality, possible contiguous spans of three consonants (not an assertion of all grammatical saṃyoga spans), and differing gaṇa sets. No derivation or implementation test.

Supporting evidence: see JSON. Next: 1.1.8, 2.2.8, 3.1.8, 4.1.8, 5.2.8, 6.3.8, 7.3.8, 8.1.8.

R1–R4 preserved as inherited; no independent revalidation. No bit storage, CRUD, Mahāchakra or Java benchmark. No manuscript authentication or full supporting corpus collation.



# 25 December 2026 — E3-3983-D805 (continuation of D797)

8 newly deepened records, 805/3983 detailed; 0 complete audits. 59 local dependency observations, 47 new candidate endpoint pairs, 22 new graph pairs. Three electronic witnesses checked per record.

## 1.1.8 — मुखनासिकावचनोऽनुनासिकः

**padaccheda:** मुखनासिकावचनः । अनुनासिकः

**anvaya:** मुखसहितया नासिकया उच्चार्यमाणो वर्णोऽनुनासिकसंज्ञो भवति। [editorial reconstruction]

**inheritance:** None

**scope:** None

**classification:** संज्ञा

**conditions:** A sound articulated with both oral and nasal participation, per Kāśikā; neither single channel suffices in this explanation.

**operation:** Assign anunāsika designation; no phoneme rewrite.

**traditional_excerpt:** मुखसहिता नासिका मुखनासिका

**commentary:** Kāśikā contrasts anusvāra and oral stops; Mahābhāṣya debates compound analysis, partial participation and whether explicit मुख is necessary using the palace-resident analogy. Do not collapse the debate into an acoustic claim.

**examples:** अभ्र आँ अपः; गभीर आँ उग्रपुत्रे; च न आँ इन्द्रः

**counterexamples:** अनुस्वार (nasal alone in this traditional argument); कचटतप (oral alone)

**exceptions:** No general acoustic threshold established; technical it designation under 1.3.2 is a separate downstream operation.

**precedence:** No local competition established; Mahābhāṣya wording debate retained.

**visibility:** Articulatory features are inputs; designation does not erase phonetic detail.

**formalization:** A(x)=Oral(x) AND Nasal(x), local Kāśikā interpretation only.

**computational_principle:** Conjunction of distinct articulatory features; distinction between classification and transformation.

**variants:** All original displays agree after transliteration; commentary link gives आङोऽनुनासिकश्छन्दसि as both 6.1.122 and 6.1.26, reconcile to master by lemma.

**dependencies:** 1.3.2;6.1.126;8.3.4;8.4.45

**evidence_status:** Three electronic original displays inspected by bounded line lookup; local traditional commentary examined; no full audit.

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.1.8.htm, lines 24–25.

**Witness locators:** Sanskrit Documents: line 20, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; GRETIL: line 65, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; repository: line 176, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Additional: https://sa.wikisource.org/wiki/महाभाष्यम्/प्रथमोऽध्यायः/प्रथमः_पादः — Mahābhāṣya 1.1.8: मुखग्रहण / नासिकाग्रहण debate

## 2.2.8 — षष्ठी

**padaccheda:** षष्ठी

**anvaya:** षष्ठ्यन्तं समर्थेन सुबन्तेन सह विभाषा समस्यते, तत्पुरुषश्च भवति। [editorial reconstruction]

**inheritance:** सुप्, सुपा, विभाषा, तत्पुरुषः

**scope:** 2.1.3–4, 2.1.11, Tatpuruṣa authority

**classification:** विधि

**conditions:** Genitive nominal with semantically compatible nominal; subject to subsequent specific bans and supplementary permissions.

**operation:** Authorize optional Tatpuruṣa compounding.

**traditional_excerpt:** कृद्योगा च षष्ठी समस्यत इति वक्तव्यम्

**commentary:** Nyāsa infers permission for kṛt-related genitives from later prohibitions, whose purpose presupposes an applicable domain. Mahābhāṣya M.2.430 distinguishes general genitive from specifically prescribed genitive and records Vārttika 1346.

**examples:** राजपुरुषः; ब्राह्मणकम्बलः; इध्मप्रव्रश्चनः; पलाशशातनः

**counterexamples:** घृतस्य तीव्रो गन्धः (separate supplementary prohibition 1348, not a blanket ban)

**exceptions:** 2.2.9–16 specialize or inhibit; 1346–1348 retained separately, not merged into original.

**precedence:** Specific prohibition can defeat general authorization; exact global ordering not audited.

**visibility:** Genitive licensing origin (शेष vs कृत्-related) and semantic compatibility must remain available.

**formalization:** Eligible=Genitive AND Compatible AND NOT ApplicableBlock, with separate supplementary guards.

**computational_principle:** Negative rules can supply evidence of otherwise eligible domains, not unconditional proof of every derivation.

**variants:** Original readings align. Commentary metadata points to Tatpuruṣa 2.1.21 while repository points 2.1.22; lemma reconciliation pending.

**dependencies:** 2.1.3;2.1.4;2.1.11;2.1.22;2.2.10;2.2.11;2.2.12;2.2.13;2.2.14;2.2.15;2.3.65;3.3.113

**evidence_status:** Three electronic original displays inspected by bounded line lookup; local traditional commentary examined; no full audit.

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.2.8.htm, lines 14–26.

**Witness locators:** Sanskrit Documents: line 464, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; GRETIL: line 818, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; repository: line 10328, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Additional: https://sa.wikisource.org/wiki/महाभाष्यम्/द्वितीयोऽध्यायः/द्वितीयः_पादः — M.2.430–431; Vārttikas 1346–1348

## 3.1.8 — सुप आत्मनः क्यच्

**padaccheda:** सुपः । आत्मनः । क्यच्

**anvaya:** एषितुरात्मसम्बन्धिन इषिकर्मणः सुबन्तादिच्छायां वा क्यच् प्रत्ययो भवति। [editorial reconstruction]

**inheritance:** कर्मणः इच्छायां वा (3.1.7)

**scope:** प्रत्ययः परश्च आद्युदात्तश्च

**classification:** विधि

**conditions:** Desired object is related to desirer, and expressed by a suitable single sup-ending unit (possibly a completed compound).

**operation:** Optionally authorize kyac; subsequent ī substitution separately governed.

**traditional_excerpt:** कर्मणः इच्छायां वा इत्यनुवर्तते

**commentary:** Nyāsa distinguishes modifying the desired nominal from modifying desire itself; rejects arbitrary multiword phrases as the input because the derived meaning would differ. Completed compound महापुत्र differs from phrase महान्तं पुत्रम्. Kāśikā reports Vedic other-directed desire and m-final/indeclinable restriction. Mahābhāṣya debates c-marker purpose.

**examples:** आत्मनः पुत्रम् इच्छति → पुत्रीयति; महापुत्रीयति (completed compound)

**counterexamples:** राज्ञः पुत्रम् इच्छति; महान्तं पुत्रम् इच्छति (uncompounded phrase); इदम् इच्छति; उच्चैरिच्छति

**exceptions:** मान्ताव्ययप्रतिषेध and छन्दसि परेच्छायाम् reported separately; Vedic example मा त्वा वृका अघायवो विदन् not independently located this run.

**precedence:** 3.1.7 root-based san contrasted; 3.1.9 additional affix; local optionality not global precedence.

**visibility:** Semantic owner and operand constituency persist after affix addition; marker provenance preserved.

**formalization:** E=SupUnit(x) AND DesireObject(x,d) AND RelatedTo(x,Experiencer(d)); optional choice, except special guards.

**computational_principle:** Ownership/semantic-role binding and syntactic atomicity are separate constraints.

**variants:** Original readings align; written सुप in sandhi, padaccheda सुपः. SD example नीचिअरिच्छति damaged.

**dependencies:** 3.1.7;3.1.1;3.1.2;3.1.3;3.1.9;1.4.15;7.4.33;7.4.37;3.2.170

**evidence_status:** Three electronic original displays inspected by bounded line lookup; local traditional commentary examined; no full audit.

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.1.8.htm, lines 10–21.

**Witness locators:** Sanskrit Documents: line 668, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; GRETIL: line 1194, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; repository: line 15032, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Additional: https://vishvasa.github.io/sanskrit/vyAkaraNam/pANinIyam/mUlAni/mahA-bhAShyam/sarva-prastutiH/3/01/ — 3.1.8 marker-purpose debate

## 4.1.8 — पादोऽन्यतरस्याम्

**padaccheda:** पादः । अन्यतरस्याम्

**anvaya:** कृतसमासान्तपाच्छब्दान्तात् प्रातिपदिकात् स्त्रियां ङीप् वा भवति। [editorial reconstruction]

**inheritance:** ङीप् (4.1.5)

**scope:** 4.1.1, 4.1.3; 3.1.1–3

**classification:** विधि / विकल्प

**conditions:** Feminine stem ends in pād after relevant compound-final operation; not an unattested homographic root-derived form.

**operation:** Optional ṅīp; pad substitution in qualified branch is separate.

**traditional_excerpt:** पाद इति कृतसमासान्तः पादशब्दो निर्दिश्यते

**commentary:** Nyāsa distinguishes hypothetical kvip derivative from attested compound-final stem. Padamañjarī uses following ṛc rule as evidence. Bālamanoramā explains bh designation in ṅīp branch and pād→pad.

**examples:** द्विपात् / द्विपदी; त्रिपात् / त्रिपदी; चतुष्पाद् / चतुष्पदी

**counterexamples:** Hypothetical pād from pādayati + kvip, not attested per Nyāsa.

**exceptions:** 4.1.9 restricts following metrical ṛc domain; complete interaction pending.

**precedence:** Optional ṅīp branch vs nonapplication; no blanket feminine suffix suppression.

**visibility:** Derivational origin of final segment and compound-final operation history remain visible.

**formalization:** E=Feminine AND EndsIn(CompoundFinalPād); allowed local choice {ṅīp, noṅīp}.

**computational_principle:** Surface ending alone does not establish eligibility; use provenance.

**variants:** Original witnesses align; direct SD commentary unavailable, alternative Akshara aligned.

**dependencies:** 4.1.1;4.1.3;4.1.5;4.1.9;5.4.138;5.4.140;6.4.130;1.4.18;3.3.130

**evidence_status:** Three electronic original displays inspected by bounded line lookup; local traditional commentary examined; no full audit.

**Commentary:** https://akshara.ru/sutraani/4/1/8, lines 275–288.

**Witness locators:** Sanskrit Documents: line 1335, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; GRETIL: line 2402, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; repository: line 30176, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Additional: https://akshara.ru/sutraani/4/1/8 — Kāśikā, Nyāsa, Padamañjarī and Bālamanoramā

## 5.2.8 — आप्रपदं प्राप्नोति

**padaccheda:** आप्रपदम् । प्राप्नोति

**anvaya:** आप्रपदम् इति द्वितीयासमर्थात् प्राप्नोतीत्यर्थे खः प्रत्ययो भवति। [editorial reconstruction]

**inheritance:** खः (5.2.6), तत् (5.2.7)

**scope:** 4.1.76, 4.1.82

**classification:** विधि

**conditions:** A referent is capable of reaching the front/end of the foot; boundary meaning of āṅ; no actual contact required for cloth measurement.

**operation:** Authorize kha taddhita.

**traditional_excerpt:** सम्बन्धमात्रं प्राप्तिः, सम्बन्ध एव साकल्येन व्याप्तिः

**commentary:** Nyāsa separates simple reach from total coverage and explains potential reach of detached cloth. No numerical unit conversion implied.

**examples:** आप्रपदीनः पटः

**counterexamples:** Cloth too short to reach the specified boundary (constructed counterexample, not quoted).

**exceptions:** No specific exception established locally.

**precedence:** Distinct semantic trigger from 5.2.7 coverage; not a general override.

**visibility:** Potential reach can be inferred without present physical attachment.

**formalization:** E=CanReach(object, FootBoundary); full coverage is not required.

**computational_principle:** Modal capability predicate differs from realized contact and complete coverage.

**variants:** Original displays align; Nyāsa heading प्रप्नोति differs from original प्राप्नोति.

**dependencies:** 2.1.12;5.2.6;5.2.7;4.1.76;4.1.82;7.1.2

**evidence_status:** Three electronic original displays inspected by bounded line lookup; local traditional commentary examined; no full audit.

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.2.8.htm, lines 12–19.

**Witness locators:** Sanskrit Documents: line 2133, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; GRETIL: line 3881, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; repository: line 48680, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt



## 6.3.8 — परस्य च

**padaccheda:** परस्य । च

**anvaya:** परस्य च या चतुर्थी तस्या वैयाकरणाख्यायामुत्तरपदे अलुग् भवति। [editorial reconstruction]

**inheritance:** वैयाकरणाख्यायाम् चतुर्थ्याः (6.3.7)

**scope:** अलुगुत्तरपदे (6.3.1)

**classification:** विधि / अलुक्

**conditions:** Dative of para in independently authorized compound used as grammarians’ technical name.

**operation:** Retain dative ending rather than ordinary sup deletion.

**traditional_excerpt:** परस्य च या चतुर्थी तस्य वैयाकरणाख्यायाम् अलुग् भवति

**commentary:** Kāśikā gives a separate lemma despite combined page heading with 6.3.7. Nyāsa discussion for previous rule treats grammatical community usage as deciding the domain.

**examples:** परस्मैपदम्; परस्मैभाषा

**counterexamples:** Nontechnical naming or nondative para (constructed local negative tests).

**exceptions:** No separate exception established; 6.3.7 compound authorization discussion not assumed universal.

**precedence:** Specific retention defeats ordinary deletion when structural preconditions hold.

**visibility:** Case identity and usage survive compound formation.

**formalization:** E=Para AND Dative AND CompoundAuthorized AND GrammarianTechnicalName; E inhibits luk.

**computational_principle:** Shared domain, different lexical target; commentary heading cannot merge rule identities.

**variants:** Original displays separate 6.3.7 and 6.3.8; combined SD header recorded.

**dependencies:** 6.3.1;6.3.7;2.4.71;2.1.36

**evidence_status:** Three electronic original displays inspected by bounded line lookup; local traditional commentary examined; no full audit.

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.8.htm, lines 16–18 (6.3.8); 22–23 context.

**Witness locators:** Sanskrit Documents: line 3005, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; GRETIL: line 5495, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; repository: line 68864, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt



## 7.3.8 — श्वादेरिञि

**padaccheda:** श्वादेः । इञि

**anvaya:** श्वादेरङ्गस्य इञि परतः पूर्वोक्तौ प्रतिषेधागमौ न भवतः। [editorial reconstruction]

**inheritance:** न (7.3.6); paired 7.3.3–4 treatment

**scope:** अङ्गस्य (6.4.1); taddhita context

**classification:** प्रतिषेध / ज्ञापक

**conditions:** Śva-initial base in iñ context; traditional extension to i-initial taddhitas separately recorded.

**operation:** Cancel earlier vṛddhi-inhibition and aic insertion, restoring default strengthening if eligible.

**traditional_excerpt:** तत्र च तदादिविधिर् भवति इति एतदेव वचनं ज्ञापकम्

**commentary:** Kāśikā uses this restriction as evidence that dvārādi operates on śva-initial bases. Nyāsa distinguishes locative of following context from causal locative; invokes sthānivadbhāva after iñ deletion in further taddhita.

**examples:** श्वाभस्त्रिः; श्वादंष्ट्रिः; श्वागणिकः; श्वायूथिकः; श्वाभस्त्रम्

**counterexamples:** Unqualified base lacking śva-initial structure or relevant affix (constructed).

**exceptions:** Supplementary इकारादिग्रहणम् and further taddhita case separately retained.

**precedence:** Cancels prior correlated exception, not every other strengthening restriction.

**visibility:** Following-affix provenance may remain relevant after deletion via sthānivadbhāva, subject to local restrictions.

**formalization:** E=ŚvaInitial AND FollowingIñ; cancel paired exception; extensions separately guarded.

**computational_principle:** A restriction can reveal the domain of an earlier rule; distinguish causal from following-context relations.

**variants:** All original witnesses align; repository inheritance does not explicitly carry kit; Nyāsa display badly corrupted, no repaired text asserted.

**dependencies:** 7.3.3;7.3.4;7.3.6;7.2.117;7.2.118;6.4.148;1.1.56;4.2.111

**evidence_status:** Three electronic original displays inspected by bounded line lookup; local traditional commentary examined; no full audit.

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.3.8.htm, lines 12–19.

**Witness locators:** Sanskrit Documents: line 3563, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; GRETIL: line 6522, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; repository: line 81704, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Additional: https://sanskritvidya.com/hi/library/ganapatha/6 — Dvārādi list includes श्व; no independent manuscript claim

## 8.1.8 — वाक्यादेरामन्त्रितस्यासूयासम्मतिकोपकुत्सनभर्त्सनेषु

**padaccheda:** वाक्यादेः । आमन्त्रितस्य । असूया-सम्मति-कोप-कुत्सन-भर्त्सनेषु

**anvaya:** वाक्यादेः आमन्त्रितस्य असूयादिषु द्वे भवतः। [editorial reconstruction]

**inheritance:** सर्वस्य द्वे (8.1.1)

**scope:** 8.1.1; subsequent 8.1.2–3 designation/accent

**classification:** विधि

**conditions:** Sentence-initial vocative within a sentence, with one of five speaker attitudes.

**operation:** Duplicate qualified vocative; differentiated pluta/accent in later rules.

**traditional_excerpt:** एते च प्रयोक्तृधर्माः, नाभिधेयधर्माः

**commentary:** Kāśikā defines five attitudes as properties of the speaker, not referent; distinguishes prior occurrence pluta in first four from later occurrence in threat.

**examples:** माणवक ३ माणवक (असूया/सम्मति/कोप); शक्तिके ३ शक्तिके (कुत्सन); चौर चौर ३ (भर्त्सन)

**counterexamples:** शोभनः खल्वसि माणवक (final); उदारो देवदत्तः (not vocative); देवदत्त गामभ्याज शुक्लाम् (attitude absent)

**exceptions:** 8.1.9–11 subsequent structure; pluta rules 8.2.95 and 8.2.103 separate.

**precedence:** Distinct attitude cases select later prosodic target; tripādī visibility audit pending.

**visibility:** Speaker attitude, sentence boundary, vocative designation and occurrence identity must remain distinct.

**formalization:** E=SentenceInitial AND Vocative AND Attitude∈{envy,approval,anger,disparagement,threat}; target=2 if threat else 1 (local commentary).

**computational_principle:** Pragmatic features determine repetition and occurrence-specific prosodic selection.

**variants:** Original witnesses align; commentary spelling सम्मातौ/सम्मतौ variation.

**dependencies:** 8.1.1;8.1.2;8.1.3;8.1.9;8.2.95;8.2.103;2.3.47

**evidence_status:** Three electronic original displays inspected by bounded line lookup; local traditional commentary examined; no full audit.

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.1.8.htm, lines 12–13.

**Witness locators:** Sanskrit Documents: line 3793, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html; GRETIL: line 6939, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm; repository: line 86912, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt




## Outstanding
- Electronic displays do not constitute independent manuscript authentication.
- Direct Sanskrit Documents 4.1.8 commentary failed; Akshara supplied aligned traditional passages.
- Fresh independent Dhātupāṭha, Māheśvara and Uṇādi collation not performed.
- No full derivation, precedence, visibility or scholarly audit.
- R1–R4 unmodified; implementation suspended.

Next rotated batch (least-covered pāda per chapter, first unexamined ID): 1.2.1, 2.3.1, 3.4.1, 4.4.1, 5.3.1, 6.3.9, 7.4.1, 8.2.1



# Continuous textual research — E3-3983-D813

25 December 2026. Prior D805. Eight deeper records, all provisional; no complete audits.

## 1.2.1 — गाङ्कुटादिभ्योऽञ्णिन्ङ् इत्

**padaccheda:** गाङ्कुटादिभ्यः । अञ्णित् । ङित्

**anvaya:** गाङ्कुटादिभ्यः परः अञ्णित् प्रत्ययः ङिद्वद् भवति। [editorial reconstruction]

**inheritance:** No local inherited clause; affix understood.

**classification:** अतिदेश

**conditions:** Base is गाङ् substitute for इङ् or member of Kuṭādi root interval; following affix is neither ñit nor ṇit.

**operation:** Treat affix as ṅit for relevant downstream behavior; do not insert a literal marker into output.

**traditional_excerpt:** अतिदेशो ऽयम्।

**commentary:** Kāśikā distinguishes substitute गाङ् from homographic गाङ् गतौ; bounds Kuṭādi by कुट कौटिल्ये and कुङ् शब्दे. It separately reports व्यचेः कुटादित्वमनसीति वक्तव्यम्.

**examples:** अध्यगीष्ट; कुटिता; उत्पुटितुम्; विचिता (supplementary)

**counterexamples:** उत्कोटयति; उच्चुकोट; उरुव्यचाः (supplementary exclusion)

**formalization:** E=(GaṅSubstituteOfIṅ OR KuṭādiMember) AND NOT(Ñit OR Ṇit); E ⇒ effective Ṅit

**computational_principle:** Virtual marker attribution requires provenance and excludes explicit competing markers.

**dependencies:** 1.1.5;2.4.50;1.2.18

**exceptions:** 1.2.18 and other marker exceptions need local audit; supplement व्यच् outside अस् separately.

**precedence:** Local override of strengthening via marker behavior; no universal conflict order asserted.

**visibility:** Separate actual it marker and attributed behavior; original root identity retained.

**variants:** SD separates ङ् इत्; repository joins ङित्. Master retained.

**evidence_status:** Three electronic original displays inspected; GRETIL via TextGrid; local traditional commentary; no full audit.

**Original witnesses:** Sanskrit Documents: गाङ्कुटादिभ्योऽञ्णिन्ङ् इत् (line 90, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html); GRETIL/TextGrid: gāṅ-kuṭādibhyo 'ñṇinṅit (line 170, https://textgridrep.de/browse/49kb7.0); repository: गाङ्कुटादिभ्योऽञ्णिन्ङित् (line 1808, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt)

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.2.1.htm lines 27–28

https://sa.wikisource.org/wiki/काशिका/प्रथमोऽध्यायः/द्वितीयः_पादः — Kāśikā root interval 1367–1402 in its numbering

https://thevyasa.in/dhatupatha/ — Accented root entry 6.93: कुटँ कौटि॑ल्ये (display accent retained in supporting notes)

## 2.3.1 — अनभिहिते

**padaccheda:** अनभिहिते

**anvaya:** अनभिहिते कर्मादौ यथाविहिता विभक्तिर्भवति। [editorial reconstruction]

**inheritance:** Authority through 2.3; qualified kāraka case rules, not indiscriminate upapada rules.

**classification:** अधिकार

**conditions:** Relevant role not already expressed in qualifying morphological construction.

**operation:** Guard case licensing; do not assign a case directly from this rule alone.

**traditional_excerpt:** तिङ्कृत्तद्धितसमासैः परिसङ्ख्यानम्।

**commentary:** Kāśikā enumerates four expression mechanisms. Mahābhāṣya considers and challenges necessity of enumeration because agreement can still license accusative adjectives; do not equate any lexical expression with prior role expression.

**examples:** कटं करोति; ग्रामं गच्छति

**counterexamples:** क्रियते कटः; कृतः कटः; agreement: कटं करोति भीष्ममुदारम्

**formalization:** Eligible(r,e)=CaseRule(r,e) AND NOT AlreadyExpressed(r,e,qualified mechanism); agreement handled separately

**computational_principle:** Track semantic role realization by construction, not a global expressed flag.

**dependencies:** 2.3.2;2.3.13;2.3.18;2.3.36;2.3.46;2.3.50

**exceptions:** Prathamā and agreement discussion not settled by Boolean model; upapada case distinct.

**precedence:** No universal blocking; Mahābhāṣya debate retained.

**visibility:** Role-specific semantic provenance.

**variants:** No original discrepancy observed.

**evidence_status:** Three electronic original displays inspected; GRETIL via TextGrid; local traditional commentary; no full audit.

**Original witnesses:** Sanskrit Documents: अनभिहिते (line 495, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html); GRETIL/TextGrid: anabhihite (line 910, https://textgridrep.de/browse/49kb7.0); repository: अनभिहिते (line 11072, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt)

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.1.htm lines 25–26

https://sa.wikisource.org/wiki/महाभाष्यम्/द्वितीयोऽध्यायः/तृतीयः_पादः — Mahābhāṣya 2.3.1, lines 159–168, enumeration and counterargument

## 3.4.1 — धातुसम्बन्धे प्रत्ययाः

**padaccheda:** धातुसम्बन्धे । प्रत्ययाः

**anvaya:** धात्वर्थानां सम्बन्धे अयथाकालोक्ता अपि प्रत्ययाः साधवः। [editorial reconstruction]

**inheritance:** 3.1.1 affix authority; explicit पुनः प्रत्ययग्रहण broadens beyond root-affixes.

**classification:** विधि / कालान्तरसाधुत्व

**conditions:** Qualified qualifier–qualified relation between verbal meanings; affix ordinarily licensed for another time.

**operation:** Permit contextual temporal interpretation of dependent expression; do not globally shift principal time.

**traditional_excerpt:** विशेषणविशेष्यभावः।

**commentary:** Kāśikā and Nyāsa make qualifier follow principal time, explicitly including Taddhita मतुप्. Mahābhāṣya alternative distinguishes original affix time and temporal interpretation of upapada.

**examples:** कृतः कटः श्वो भविता; गोमानासीत्; गोमान् भविता

**counterexamples:** Reverse reading of अग्निष्टोमयाज्यस्य पुत्रो जनिता as already-born son is rejected in Nyāsa.

**formalization:** Rel(q,p) ⇒ contextualTime(q) constrained by time(p); time(p) not rewritten by q. Separate lexical tense from contextual interpretation.

**computational_principle:** Directed semantic time dependency; retain competing accounts of where time change is represented.

**dependencies:** 3.1.1;3.2.85;3.3.3;5.2.93

**exceptions:** No unqualified time substitution; Mahābhāṣya vārttikas 5024–5025 separate.

**precedence:** Principal governs qualifier; alternative analyses preserved.

**visibility:** Lexical time and interpreted time distinct.

**variants:** Repository lists कृत् inheritance; explicit broadening to non-dhātu affixes must be represented.

**evidence_status:** Three electronic original displays inspected; GRETIL via TextGrid; local traditional commentary; no full audit.

**Original witnesses:** Sanskrit Documents: धातुसम्बन्धे प्रत्ययाः (line 1196, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html); GRETIL/TextGrid: dhātu-sambandhe pratyayāḥ (line 2197, https://textgridrep.de/browse/49kb7.0); repository: धातुसम्बन्धे प्रत्ययाः (line 27200, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt)

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.4.1.htm lines 12–17

https://sa.wikisource.org/wiki/महाभाष्यम्/तृतीयोऽध्यायः/चतुर्थः_पादः — Mahābhāṣya 3.4.1, 5024–5025, lines 87–107

## 4.4.1 — प्राग्वहतेष्ठक्

**padaccheda:** प्राक् । वहतेः । ठक्

**anvaya:** वहतेः प्राग् वक्ष्यमाणेष्वर्थेषु ठक् अधिकृतः। [editorial reconstruction]

**inheritance:** 3.1.1;4.1.1;4.1.76;4.1.82; local affix authority

**classification:** अधिकार

**conditions:** Subsequent qualified Taddhita semantic prescription in bounded scope.

**operation:** Supply default ठक्; local exceptions and successor authority select other affixes.

**traditional_excerpt:** ठक् प्रत्ययस् तेष्वधिकृतो वेदितव्यः।

**commentary:** Kāśikā locates verbal anchor at 4.4.76; intervening 4.4.75 explicitly installs यत् authority, so distinguish textual anchor from effective default endpoint (4.4.74).

**examples:** अक्षैर् दीव्यति → आक्षिकः; supplementary माशब्दिकः; प्राभूतिकः

**counterexamples:** रथ्यः at 4.4.76 uses यत्, not ठक्.

**formalization:** ScopeAnchor=4.4.76; default effective before successor authority 4.4.75, subject to exceptions.

**computational_principle:** Separate boundary reference from effective default and specialized override.

**dependencies:** 4.1.76;4.1.82;4.4.2;4.4.4;4.4.75;4.4.76

**exceptions:** Kāśikā supplementary propositions on speech, inquiry, motion separate; 4.4.4 अण् etc.

**precedence:** 4.4.75 superseding authority; no blanket rule-order algorithm.

**visibility:** Active scope and selected affix are different.

**variants:** Repository endpoint 44074 vs textual anchor 4.4.76; reconciled by intervening authority, not a spelling variant.

**evidence_status:** Three electronic original displays inspected; GRETIL via TextGrid; local traditional commentary; no full audit.

**Original witnesses:** Sanskrit Documents: प्राग्वहतेष्ठक् (line 1832, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html); GRETIL/TextGrid: prāg vahateṣ ṭhak (line 3362, https://textgridrep.de/browse/49kb7.0); repository: प्राग्वहतेष्ठक् (line 41792, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt)

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.4.1.htm lines 12–18

https://sanskritvidya.com/panini/4/4/75 — Successor यत् authority

https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.76.htm — Boundary example यत्

## 5.3.1 — प्राग्दिशो विभक्तिः

**padaccheda:** प्राक् । दिशः । विभक्तिः

**anvaya:** दिक्शब्देभ्य इत्यतः प्राग्विहिताः प्रत्ययाः विभक्तिसंज्ञकाः। [editorial reconstruction]

**inheritance:** Taddhita scope; 4.1.82 वा persists while समर्थ and प्रथम terminate per Kāśikā.

**classification:** संज्ञा / अधिकार

**conditions:** Affix prescribed before directional anchor 5.3.27; role is affix, not any text in interval.

**operation:** Assign technical विभक्ति designation to eligible Taddhita affixes.

**traditional_excerpt:** वावचनं तु वर्तत एव।

**commentary:** Nyāsa explains endpoint specificity, effects on marker non-elision and pronoun changes; substantive relation and firstness no longer useful in svārthika section, optionality remains.

**examples:** ततः; यतः; कुतः; कुत्र / कस्मिन्

**counterexamples:** 5.3.27 is excluded from this local designation scope; not a ban on other designation rules.

**formalization:** Vibhakti(x)=Affix(x) AND 5.3.1 < source(x) < 5.3.27; inherited वा retained independently.

**computational_principle:** Technical class extends across affix families; selective scope termination.

**dependencies:** 1.3.4;4.1.82;5.3.2;5.3.7;5.3.27;7.2.102;7.2.104

**exceptions:** Accent example इह vs इति/इतः discussed by Nyāsa; not independently resolved.

**precedence:** No general priority conclusion; qualified consumer rules.

**visibility:** Technical designation separate from surface nominal ending.

**variants:** No original discrepancy; Nyāsa flags printed accent wording variant.

**evidence_status:** Three electronic original displays inspected; GRETIL via TextGrid; local traditional commentary; no full audit.

**Original witnesses:** Sanskrit Documents: प्राग्दिशो विभक्तिः (line 2269, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html); GRETIL/TextGrid: prāg-diśo vibhaktiḥ (line 4168, https://textgridrep.de/browse/49kb7.0); repository: प्राग्दिशो विभक्तिः (line 51872, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt)

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.3.1.htm lines 12–23

## 6.3.9 — हलदन्तात् सप्तम्याः संज्ञायाम्

**padaccheda:** हलदन्तात् । सप्तम्याः । संज्ञायाम्

**anvaya:** हलन्ताद् अदन्ताच्च परस्याः सप्तम्याः संज्ञायाम् उत्तरपदे अलुक् भवति। [editorial reconstruction]

**inheritance:** अलुक्; उत्तरपदे (6.3.1)

**classification:** विधि / अलुक्

**conditions:** Qualified compound in naming usage, left stem consonant-final or short-a-final, locative ending.

**operation:** Retain locative ending against ordinary sup deletion.

**traditional_excerpt:** हलन्ताददन्ताच् च उत्तरस्याः सप्तम्याः

**commentary:** Kāśikā distinguishes गविष्ठिर as separately supported by गवियुधिभ्यां स्थिरः; reports supplementary हृद्द्युभां ङेः.

**examples:** युधिष्ठिरः; त्वचिसारः; अरण्येतिलकाः; वनेकिंशुकाः

**counterexamples:** नदीकुक्कुटिका; भूमिपाशाः (stem class); अक्षशौण्डः (not naming)

**formalization:** E=Compound AND Locative AND (HalFinal OR ShortAFinal) AND NameUse; E ⇒ Block(supLuk)

**computational_principle:** Morphological retention is guarded by stem shape and naming usage.

**dependencies:** 6.3.1;2.4.71;6.3.10;8.3.95

**exceptions:** Separate हृद्द्युभां ङेः and गविष्ठिर case; exact downstream numbering by lemma still pending.

**precedence:** Local inhibition of deletion only; independent compound licensing.

**visibility:** Case ending remains actual, not merely historically visible.

**variants:** Commentary heading 6.3.8, Kāśikā lemma 6.3.9; Laghu heading omits अदन्त. Three original witnesses align.

**evidence_status:** Three electronic original displays inspected; GRETIL via TextGrid; local traditional commentary; no full audit.

**Original witnesses:** Sanskrit Documents: हलदन्तात् सप्तम्याः संज्ञायाम् (line 3006, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html); GRETIL/TextGrid: hal-adantāt saptamyāḥ sañjñāyām (line 5528, https://textgridrep.de/browse/49kb7.0); repository: हलदन्तात् सप्तम्याः संज्ञायाम् (line 68888, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt)

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.9.htm lines 8–13

## 7.4.1 — णौ चङ्युपधाया ह्रस्वः

**padaccheda:** णौ । चङि । उपधायाः । ह्रस्वः

**anvaya:** चङ्परे णौ यदङ्गं तस्य उपधाया ह्रस्वः भवति। [editorial reconstruction]

**inheritance:** अङ्गस्य 6.4.1

**classification:** विधि

**conditions:** Aṅga before Ṇic with Caṅ following; target penultimate phoneme vowel, subject to exceptions.

**operation:** Shorten qualified upadhā before reduplication.

**traditional_excerpt:** परत्वादुपधाह्रस्वत्वम्

**commentary:** Kāśikā explicitly compares shortening and reduplication, invokes ऋदित् of ओण् as jñāpaka even against nitya reduplication; discusses separate nested causative supplement.

**examples:** अचीकरत्; अजीहरत्; अलीलवत्; अपीपवत्

**counterexamples:** कारयति; हारयति (no Caṅ); अचकाङ्क्षत् (upadhā condition)

**formalization:** When both locally eligible: Reduplicate(ShortenUpadha(s)); not a universal precedence algorithm.

**computational_principle:** Noncommuting operations require local precedence evidence and distinguish nested contexts.

**dependencies:** 1.1.65;1.4.2;3.1.48;6.1.1;6.4.1;7.4.2;7.4.3

**exceptions:** 7.4.2 blocks; 7.4.3 optional; णेर्णिच्युपसङ्ख्यानम् separate.

**precedence:** Kāśikā gives local shortening-before-reduplication and jñāpaka.

**visibility:** Evaluate target on proper aṅga; nesting and sthānivad debate pending.

**variants:** No original discrepancy; prior Pāda navigation omits 7.3.120 in display.

**evidence_status:** Three electronic original displays inspected; GRETIL via TextGrid; local traditional commentary; no full audit.

**Original witnesses:** Sanskrit Documents: णौ चङ्युपधाया ह्रस्वः (line 3677, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html); GRETIL/TextGrid: ṇau caṅy upadhāyā hrasvaḥ (line 6771, https://textgridrep.de/browse/49kb7.0); repository: णौ चङ्युपधाया ह्रस्वः (line 84416, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt)

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.4.1.htm lines 12–13

## 8.2.1 — पूर्वत्रासिद्धम्

**padaccheda:** पूर्वत्र । असिद्धम्

**anvaya:** उत्तर उत्तरः त्रिपादीयोगः पूर्वत्र असिद्धवद् भवति। [editorial reconstruction]

**inheritance:** Authority through end of 8.4; each downstream rule inherits relative पूर्वत्र.

**classification:** अधिकार / असिद्धत्व

**conditions:** Effect or prescription in Tripādī is considered in relation to an earlier prescription; explicit exceptions and interpretive metarules separate.

**operation:** Suppress relevant later-rule effect for earlier-rule evaluation; do not erase operation globally.

**traditional_excerpt:** सिद्धकार्यम् न करोति इत्यर्थः।

**commentary:** Kāśikā distinguishes preventing substitution-triggered effects and preserving default-triggered effects; allows necessary interpretive metarules and later apavāda. Bālamanoramā distinguishes śāstra-asiddha from kārya-asiddha; do not conflate.

**examples:** शुष्किका; शुष्कजङ्घा; अमुष्मै; गुडलिण्मान्; दोग्धा (exception)

**counterexamples:** Later 8.2.77 does not automatically defeat earlier guṇa in विस्फोर्यम्; apavāda treated differently.

**formalization:** Default Visible(j,i)=NOT(Tripadi(j) AND j>i), with qualified exceptions; model is directional, not actual complete evaluator.

**computational_principle:** Rule-relative visibility is separate from occurrence, storage, priority and rollback.

**dependencies:** 1.1.48;1.1.49;1.1.66;1.1.67;1.4.2;8.2.2;8.2.31;8.2.51;8.2.77;8.4.68

**exceptions:** Kāśikā metarules and later apavāda exceptions; 8.2.2–3 separately scoped.

**precedence:** Do not use universal later-wins; relative asiddha modifies competition.

**visibility:** Both pre-Tripādī and earlier Tripādī observers; exception-sensitive.

**variants:** No original discrepancy; competing śāstra vs kārya interpretations recorded.

**evidence_status:** Three electronic original displays inspected; GRETIL via TextGrid; local traditional commentary; no full audit.

**Original witnesses:** Sanskrit Documents: पूर्वत्रासिद्धम् (line 3862, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html); GRETIL/TextGrid: pūrvatra asiddham (line 7099, https://textgridrep.de/browse/49kb7.0); repository: पूर्वत्रासिद्धम् (line 88520, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt)

**Commentary:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.2.1.htm lines 10–11; Bālamanoramā 26–27

https://sa.wikisource.org/wiki/महाभाष्यम्/अष्टमोऽध्यायः/द्वितीयः_पादः — Mahābhāṣya 8.2.1 opening debate, lines 88 onward


## Counts and limitations
805 → 813 detailed; 47 local observations, 40 new candidate endpoint pairs, 20 new graph pairs. Prior archive CRC verified. No original changes. All mathematical abstractions provisional. GRETIL direct bounded retrieval unsuccessful for exact lines; TextGrid mirror used. No fresh complete supporting corpus audit. R1–R4 and implementation suspension unchanged. Next: 1.3.1, 2.3.2, 3.4.2, 4.4.2, 5.4.1, 6.3.10, 7.4.2, 8.4.1.


# E3-3983-D821 — 25 December 2026

Continues D813; no new research iteration. Predecessor CRC verified (92 members). Original IDs/readings unchanged (3983). Eight new deeper records (821 unique total); all were previously E3, so no E-level upgrades or complete audits.

| Package | Newly detailed | Cumulative | Remaining |
|---|---|---:|---:|
| PN-A01 | 1.3.1 | 97 | 254 |
| PN-A02 | 2.3.2 | 97 | 171 |
| PN-A03 | 3.4.2 | 95 | 536 |
| PN-A04 | 4.4.2 | 95 | 540 |
| PN-A05 | 5.4.1 | 95 | 460 |
| PN-A06 | 6.3.10 | 152 | 584 |
| PN-A07 | 7.4.2 | 95 | 343 |
| PN-A08 | 8.4.1 | 95 | 274 |

## Local evidence

### 1.3.1 भूवादयो धातवः
Kāśikā explains inherited terminology and interprets व as auspicious; Bālamanoramā discusses भूप्रभृति and वा-सादृश्य as two senses of आदि. Mahābhāṣya explicitly discusses why the v appears.

Distinguish lexical identity, semantic use and derived technical designation.

https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.3.1.htm (lines 26–27; Bālamanoramā 42)

### 2.3.2 कर्मणि द्वितीया
Kāśikā uses technical case triplets and also reports supplementary accusative environments. Bālamanoramā distinguishes two separate object relations in पक्वमोदनं भुङ्क्ते: the cooking relation is expressed by क्त, the eating relation is not.

Semantic realization must be indexed by event and participant, not merely by nominal.

https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.2.htm (lines 20–23; Bālamanoramā 36–37)

### 3.4.2 क्रियासमभिहारे लोट्, लोटो हिस्वौ, वा च तध्वमोः
Kāśikā treats this as exception to ordinary tense/mood and distinguishes repetition from yaṅ. Mahābhāṣya proposition 5032 invokes योगविभाग. Bālamanoramā explicitly denies transfer of second-person singular status while accepting pada and tiṅ designations.

Selective property inheritance: morphological category can transfer while person and number constraints do not.

https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.4.2.htm (lines 12–13; Bālamanoramā 20–21)

### 4.4.2 तेन दीव्यति खनति जयति जितम्
Kāśikā and Nyāsa distribute तेन across four meanings. Tense and number of example verbs are incidental; instrument relation is intended. Taddhita meaning may foreground the participant rather than the action.

Inflected words inside a rule can exemplify meanings without imposing every feature of their surface form.

https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.4.2.htm (lines 12–13; Nyāsa 22–23)

### 5.4.1 पादशतस्य संख्याऽऽदेर्वीप्सायां वुन् लोपश्च
Kāśikā and Bālamanoramā distinguish explicit deletion here from suffix-conditioned deletion under 6.4.148. The latter would acquire sthānivad behavior obstructing पद् under 6.4.130; the explicit deletion is not conditioned in that way. Mahābhāṣya 5899 questions necessity of pāda/śata restriction based on modaka usage.

Equal rewrites may be grammatically inequivalent because their licensing cause changes downstream visibility.

https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.4.1.htm (lines 12–13; Bālamanoramā 20–21)

### 6.3.10 कारनाम्नि च प्राचां हलादौ
Kāśikā treats this as three restrictions because the naming prescription already supplies general eligibility. Nyāsa defines कार as a levy owed to the king, and notes that naming condition in 6.3.9 is not absolute.

Multiple independent domain restrictions can specialize a previously authorized transformation; retain regional and pragmatic provenance.

https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.10.htm (lines 12–17)

### 7.4.2 नाग्लोपिशास्वृदिताम्
Kāśikā and Nyāsa distinguish pure vowel deletion, already protected by sthānivad in relevant case, from a replacement involving both consonant and vowel where that protection is unavailable. Explicit exception therefore has independent work.

A prohibition can be redundant for one path yet necessary for another path reaching a similar state.

https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.4.2.htm (lines 12–18)

### 8.4.1 रषाभ्यां नो णः समानपदे
Kāśikā records ṛ-varṇa extension and alternative justification through r-like phonetic component. Mahābhāṣya debates whether phoneme components count, and the interruption problem. Bālamanoramā stresses indivisible same-pada scope.

Phoneme trigger, target, constituent boundary and permissible interveners are independent constraints.

https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.4.1.htm (lines 12–13; Bālamanoramā 24–26)

## Integrity and scope
50 typed local dependency observations; 36 new endpoint pairs; 23 new graph pairs. Prior checkpoint JSON incorrectly carried local_dependency_observations=59; its actual CSV contains 47, agreeing with D813 report. Current checkpoint counts recomputed. All 32 pādas remain in coverage ledger. No global supporting corpus count change. Three illustrative mathematical consistency assertions, not derivational tests. Original source restrictions respected by bounded consultation rather than bulk extraction. R1–R4 and implementation suspension retained; not revalidated. Next least-covered-pāda batch: 1.3.2, 2.3.3, 3.4.3, 4.4.3, 5.4.2, 6.3.11, 7.4.3, 8.2.2.


# Pāṇini continuous research — E3-3983-D829

25 December 2026. Predecessor E3-3983-D821, 97 CRC-checked archive members. 8 new detailed records, 829 cumulative; 3,154 remaining; 0 complete audits. Original 3,983 readings unchanged.

## 1.3.2 — उपदेशेऽजनुनासिक इत्

**padaccheda:** उपदेशे । अच् । अनुनासिकः । इत्

**anvaya:** उपदेशे यः अनुनासिकः अच्, स इत्संज्ञकः भवति। [editorial reconstruction]

**inheritance:** None; उपदेशे carries forward to 1.3.3 and following marker rules.

**scope:** Technical instruction (सूत्रपाठ, खिलपाठ etc. per Kāśikā), not ordinary utterance.

**classification:** संज्ञा

**conditions:** Vowel in technical instruction; nasalization attested by traditional transmission, even when orthography omits it.

**operation:** Assign इत् designation to that vowel, not deletion itself.

**traditional_excerpt:** प्रतिज्ञानुनासिक्याः पाणिनीयाः।

**commentary:** Kāśikā distinguishes technical instruction from ordinary usage. Nyāsa explains that oral tradition can preserve nasalization not written in the text; it must be remembered, not guessed. Mahābhāṣya distinguishes direct instruction from designation through properties.

**examples:** एधँ; स्पर्धँ; सुँ (instructional forms); डुपचँष् as cited by Nyāsa

**counterexamples:** RV 5.48.1 अभ्र आँ अपः (ordinary Vedic nasalization, not इत् here); nonnasal vowels; consonants under this particular rule

**formalization:** It_1.3.2(x)=Upadesha(x) AND Ac(x) AND AttestedNasal(x). If nasal status is unrecorded, eligibility unresolved, not false or automatically true.

**computational_principle:** Separate technical-input domain, phonological property and evidence provenance; इत् designation and later deletion are distinct.

**dependencies:** 1.1.8;1.1.71;1.3.3;1.3.9;7.2.16;3.2.74

**exceptions:** Non-upadeśa nasalization excluded; no implication that all nasal sounds are इत्.

**precedence:** Designation logically precedes marker elision; other marker rules separately applicable.

**visibility:** Retain marker identity after 1.3.9; no novel asiddha claim.

**variants:** Original displays align; Padamañjarī quotation omits explicit अच् in one displayed clause; RV nasalization is attested in Saṃhitā, but padapāṭha has आ. Do not treat omission as a new canonical reading.

**evidence_status:** Three electronic original displays directly checked; local traditional commentary examined; no full audit or independent manuscript authentication.

- Sanskrit Documents: उपदेशेऽजनुनासिक इत्, line 165, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html
- GRETIL: upadeśe 'j-anunāsika it, line 279, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm
- repository: उपदेशेऽजनुनासिक इत्, line 3584, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Commentary: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.3.2.htm (Kāśikā line 23; Nyāsa; MBh āhnika 13)
- https://ashtadhyayi.com/bhashya/13: Mahābhāṣya: प्रत्यक्षमाख्यानमुपदेशः
- https://rigveda.sanatana.in/describe/rikMandala/005.048.001: RV 5.48.1 Saṃhitā and padapāṭha checked
- https://www.ashtadhyayi.com/padamanjari/4?scroll=padamanjari-13012: Padamañjarī and cited Vyāḍi paribhāṣā

## 2.3.3 — तृतीया च होश्छन्दसि

**padaccheda:** तृतीया । च । होः । छन्दसि

**anvaya:** छन्दसि जुहोतेः अनभिहिते कर्मणि तृतीया द्वितीया च भवतः। [editorial reconstruction]

**inheritance:** कर्मणि, द्वितीया 2.3.2; अनभिहिते 2.3.1.

**scope:** Vedic use of root हु; case assignment.

**classification:** विधि / विकल्प

**conditions:** Vedic context, hu-root event, unexpressed karman relation; च preserves accusative.

**operation:** Authorize instrumental as an additional case choice for the object; do not relabel the semantic role as karaṇa.

**traditional_excerpt:** चशब्दात् सा च भवति।

**commentary:** Kāśikā retains both cases. Nyāsa considers the supplementary sup-for-sup replacement account and argues that it fails for payas and ājya examples because substitute-as-original behavior could trigger inappropriate neuter inflection. Thus direct case authorization is distinct from replacing an already assigned case.

**examples:** यवाग्वा अग्निहोत्रं जुहोति; यवागूम् अग्निहोत्रं जुहोति; पयसा जुहोति; आज्येन जुहोति

**counterexamples:** Ordinary non-Vedic context: यवागूम् अग्निहोत्रं जुहोति; instrumental on karman not authorized by this rule.

**formalization:** Cases(x,e)={2,3} if Vedic(e) AND Root(e)=hu AND Karman(x,e) AND NotExpressed(x,e); otherwise no added authorization.

**computational_principle:** Case assignment versus case substitution have different derivational consequences; case is not semantic-role identity.

**dependencies:** 2.3.1;2.3.2;1.1.56;7.1.23;7.1.24;1.4.49

**exceptions:** No general instrumental authorization for non-Vedic hu objects; independent instrumental rules unaffected.

**precedence:** Additional authorization rather than exclusive replacement of 2.3.2.

**visibility:** Counterfactual substitute path analyzed by Nyāsa; not audited across all case rules.

**variants:** Originals agree. SD Nyāsa display has अग्नहोत्रं typo; supplementary sup substitution separately recorded.

**evidence_status:** Three electronic original displays directly checked; local traditional commentary examined; no full audit or independent manuscript authentication.

- Sanskrit Documents: तृतीया च होश्छन्दसि, line 497, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html
- GRETIL: tṛtīyā ca hoś chandasi, line 882, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm
- repository: तृतीया च होश्छन्दसि, line 11120, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Commentary: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.3.htm (Kāśikā 14–16; Nyāsa 19–21)
- https://vishvasa.github.io/vedAH_yajuH/taittirIyam/sArasvata-vibhAgaH/saMhitA/sAyaNaH/1/1/02/: Sāyaṇa quotes ritual wording with instrumental; underlying Vedic passage not independently located in this run

## 3.4.3 — समुच्चयेऽन्यतरस्याम्

**padaccheda:** समुच्चये । अन्यतरस्याम्

**anvaya:** अनेकक्रियाणां समुच्चये धातोः लोट् अन्यतरस्यां भवति, पूर्वोक्तौ हिस्वौ आदेशौ च। [editorial reconstruction]

**inheritance:** लोट्, लोटो हिस्वौ, वा च तध्वमोः from 3.4.2; क्रिया selectively inherited, not entire क्रियासमभिहार predicate per Bālamanoramā.

**scope:** धातुसम्बन्धे 3.4.1 and relevant प्रत्यय authority; finite construction.

**classification:** विधि / विकल्प

**conditions:** Coordination of multiple actions, not merely coordination of their participants.

**operation:** Optional special Loṭ with hi/sva; ta/dhvam alternative in their ordinary slots; ordinary tense expressions remain.

**traditional_excerpt:** अनेकक्रियाध्याहारः समुच्चयः।

**commentary:** Kāśikā supplies both special and ordinary forms across persons. Bālamanoramā explicitly isolates क्रिया from the prior compound and excludes mere kāraka coordination. The repository instead inherits the whole क्रियासमभिहारे term and omits explicit Loṭ/hi/sva in its structured an field.

**examples:** छन्दोऽधीष्व, व्याकरणमधीष्व, निरुक्तमधीष्व; ordinary alternative छन्दोऽधीते, व्याकरणमधीते, निरुक्तमधीते

**counterexamples:** Coordination of participants alone (commentary restriction; no newly authenticated complete counterexample).

**formalization:** If CoordinatedActions(E), authorize {ordinary, SpecialLot(E)}; ParticipantCoordination alone is insufficient. The ta/dhvam option is a nested choice.

**computational_principle:** Inherited compound terms may be decomposed selectively; nested optional branches should not be flattened.

**dependencies:** 3.4.1;3.4.2;3.4.4;3.4.5;3.4.78

**exceptions:** Kāraka-only coordination excluded; subsequent anuprayoga prescriptions separate.

**precedence:** Ordinary forms remain alternatives; no blanket Loṭ mandate.

**visibility:** No special visibility rule established locally.

**variants:** GRETIL sayuccaye and SD Kāśikā heading सयुच्चये differ from master समुच्चये; repository an field carries क्रियासमभिहारे rather than isolated क्रिया.

**evidence_status:** Three electronic original displays directly checked; local traditional commentary examined; no full audit or independent manuscript authentication.

- Sanskrit Documents: समुच्चयेऽन्यतरस्याम्, line 1198, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html
- GRETIL: sayuccaye 'nyatarasyām, line 2168, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm
- repository: समुच्चयेऽन्यतरस्याम्, line 27248, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Commentary: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.4.3.htm (Kāśikā 12–13; Bālamanoramā alternative display)
- https://www.ashtadhyayi.com/sutraani/3/4/3?expand=sutra-commentary-nyaas-region&focus=sutra-commentary-nyaas-region: Bālamanoramā selective inheritance and kāraka exclusion
- https://ashtadhyayi.com/padamanjari/13?scroll=padamanjari-34077: Aligned Kāśikā text in Padamañjarī presentation

## 4.4.3 — संस्कृतम्

**padaccheda:** संस्कृतम्

**anvaya:** तेन संस्कृतम् इत्यर्थे तृतीयासमर्थात् प्रातिपदिकात् ठक् प्रत्ययो भवति। [editorial reconstruction]

**inheritance:** तेन 4.4.2; ठक् 4.4.1; nominal, taddhita and समर्थ authority.

**scope:** 4.1.1, 4.1.76, 4.1.82, 4.4.1; semantic domain संस्कृतम्.

**classification:** विधि

**conditions:** Instrumental-compatible base; meaning improvement or preparation of an existing thing.

**operation:** Authorize ठक् in qualified semantic context.

**traditional_excerpt:** सत उत्कर्षाधानं संस्कारः।

**commentary:** Nyāsa explains why the separate sūtra is necessary: 4.4.4 should override ṭhak only within संस्कृतम्, not gaming, digging or winning under 4.4.2. Bālamanoramā distinguishes the locative-based food-preparation prescription elsewhere.

**examples:** दध्ना संस्कृतम् → दाधिकम्; मरीचिभिः → मारीचिकम्; शार्ङ्गवेरिकम्

**counterexamples:** दीव्यति etc. not in the 4.4.4 exception domain; locative food-preparation construction is distinct.

**formalization:** Default(x,m)=Instrument(x,m) AND Prepared(m) -> ṭhak; 4.4.4 special lexical/phonological guard applies only inside Prepared domain.

**computational_principle:** Textual rule segmentation can encode a semantic scope boundary for the next exception.

**dependencies:** 4.4.1;4.4.2;4.4.4;4.1.76;4.1.82

**exceptions:** 4.4.4 confined to संस्कृतम्, not 4.4.2 meanings.

**precedence:** Specific successor overrides local default when eligible.

**visibility:** No specific asiddha relation newly identified.

**variants:** Originals agree; Bālamanoramā display सस्कृतं भक्षाः appears damaged; actual separate food-rule lemma requires verification before adding a numbered edge.

**evidence_status:** Three electronic original displays directly checked; local traditional commentary examined; no full audit or independent manuscript authentication.

- Sanskrit Documents: संस्कृतम्, line 1834, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html
- GRETIL: saṃskṛtam, line 3334, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm
- repository: संस्कृतम्, line 41840, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Commentary: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.4.3.htm (Kāśikā 14; Nyāsa 25; Bālamanoramā 31)

## 5.4.2 — दण्डव्यवसर्गयोश्च

**padaccheda:** दण्डव्यवसर्गयोः । च

**anvaya:** दण्डे व्यवसर्गे वा गम्यमाने संख्यादेः पादशतान्तस्य वुन् प्रत्ययोऽन्तलोपश्च भवतः। [editorial reconstruction]

**inheritance:** पादशतस्य, संख्यादेः, वुन्, लोपः च 5.4.1; not वीप्सा as required guard.

**scope:** Taddhita; numeral-initial stem ending in पाद or शत.

**classification:** विधि / domain extension

**conditions:** Qualified base; penalty or giving sense; distributivity not required.

**operation:** Authorize correlated वुन् and final deletion inherited from 5.4.1.

**traditional_excerpt:** अवीप्सार्थोऽयम् आरम्भः।

**commentary:** Nyāsa restricts दण्ड to punishment rather than stick, and distinguishes simple giving here from distributive giving under 5.4.1. The new domain is an extension, not a prohibition of the earlier branch.

**examples:** द्विपदिकां दण्डितः; द्विपदिकां व्यवसृजति; द्विशतिकां दण्डितः; त्रिशतिकाम्

**counterexamples:** दण्ड in the stick sense (semantic guard fails); a base lacking numeral-initial pāda/śata structure fails this local rule.

**formalization:** Eligible=QualifiedBase AND (Penalty OR Giving). Prior 5.4.1 independently applies if Distributive; overlap does not require twice applying the same correlated transformation.

**computational_principle:** Extension of eligibility can reuse the same coupled operations without inheriting every old condition.

**dependencies:** 5.4.1;4.1.76;6.4.148;6.4.130;7.1.1

**exceptions:** Stick sense excluded; distributive giving remains within preceding rule.

**precedence:** Additional authorization; no automatic duplicate application.

**visibility:** Deletion provenance distinction from 5.4.1 retained; full derivation pending.

**variants:** Originals agree; SD Nyāsa display यष्ट()आदौ damaged; semantic reading यष्टि not silently substituted in witness.

**evidence_status:** Three electronic original displays directly checked; local traditional commentary examined; no full audit or independent manuscript authentication.

- Sanskrit Documents: दण्डव्यवसर्गयोश्च, line 2393, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html
- GRETIL: daṇḍa-vyavasargayoś ca, line 4366, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm
- repository: दण्डव्यवसर्गयोश्च, line 54752, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Commentary: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.4.2.htm (Kāśikā 14; Nyāsa 19)

## 6.3.11 — मध्याद्गुरौ

**padaccheda:** मध्यात् । गुरौ

**anvaya:** मध्यशब्दादुत्तरस्याः सप्तम्याः गुरुशब्दे उत्तरपदे अलुग् भवति। [editorial reconstruction]

**inheritance:** सप्तम्याः 6.3.9; अलुक्, उत्तरपदे 6.3.1; naming/levy/eastern restrictions not required here.

**scope:** Aluk in qualified compound; no general compound authorization inferred beyond traditional योगविभाग discussion.

**classification:** विधि

**conditions:** मध्य left constituent with locative ending; गुरु right member; compound otherwise qualified.

**operation:** Retain locative ending instead of ordinary sup deletion.

**traditional_excerpt:** अन्ताचेति वक्तव्यम्।

**commentary:** Kāśikā records a supplementary अन्त extension, and explains the compound through division of सप्तमी. Nyāsa derives the extension through च inherited from the preceding rule. Bālamanoramā explicitly treats this as not restricted to a name.

**examples:** मध्येगुरुः; अन्तेगुरुः (supplementary only)

**counterexamples:** Other left lexical base or non-guru right constituent (local modeled boundary, not attested counterexample).

**formalization:** CoreRetain=Locative AND Compound AND Left=madhya AND Right=guru; supplementary branch Left=anta separately sourced.

**computational_principle:** Distinguish literal lexical core from traditionally authorized extension; alternative justifications need not alter master text.

**dependencies:** 6.3.1;6.3.9;6.3.10;2.4.71;2.1.40

**exceptions:** अन्त extension separate supplementary proposition; no general unrestricted retention.

**precedence:** Qualified retention blocks ordinary sup deletion.

**visibility:** No additional visibility exception authenticated.

**variants:** SD page URL 6.3.11 has heading/metadata 6.3.10, Kāśikā body 6.3.11; three master witnesses agree. Repository includes हलदन्तात्; locally redundant for madhya.

**evidence_status:** Three electronic original displays directly checked; local traditional commentary examined; no full audit or independent manuscript authentication.

- Sanskrit Documents: मध्याद्गुरौ, line 3008, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html
- GRETIL: madhyād gurau, line 5500, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm
- repository: मध्याद्गुरौ, line 68936, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Commentary: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.11.htm (Kāśikā 12–14; Nyāsa 18–20; Bālamanoramā 25)
- https://ashtadhyayi.com/sutraani/6/3/11: Mahābhāṣya supplementary proposition 6406 गुरावन्ताच्चेति वक्तव्यम्; distinct from original

## 7.4.3 — भ्राजभासभाषदीपजीवमीलपीडामन्यतरस्याम्

**padaccheda:** भ्राज-भास-भाष-दीप-जीव-मील-पीडाम् । अन्यतरस्याम्

**anvaya:** एतेषाम् अङ्गानां णौ चङि उपधायाः ह्रस्वः अन्यतरस्यां भवति। [editorial reconstruction]

**inheritance:** णौ, चङि, उपधायाः, ह्रस्वः 7.4.1; अङ्गस्य 6.4.1.

**scope:** Qualified causative + caṅ aṅga.

**classification:** विधि / विभाषा

**conditions:** One of seven listed roots in causative caṅ environment.

**operation:** Optional shortening of penultimate vowel; associated reduplication consequences follow other rules.

**traditional_excerpt:** भ्राजभासोरृदित्करणम् अपाणिनीयम्।

**commentary:** Kāśikā treats the ṛ-marking of bhrāj/bhās as not accepted by Pāṇini; Nyāsa explicitly distinguishes nonacceptance from authorship and discusses variant root-list placements. Kāśikā reports a separate kāṇādi extension. Nyāsa distinguishes the optional shortened and retained branches and links reduplication outcomes.

**examples:** अबिभ्रजत् / अबभ्राजत्; अदीदिपत् / अदिदीपत्; अजीजिवत् / अजिजीवत्; अपीपिडत् / अपिपीडत्

**counterexamples:** Nonlisted roots: prior 7.4.1/2 remain in force (modeled boundary); kāṇādi supplementary, not original membership.

**formalization:** If listed AND Ni AND Caṅ, branch {ShortenUpadha, KeepUpadha}; root-marker witness disagreement is not resolved by silently deleting markers.

**computational_principle:** Root identity and witness-specific marker claims must be kept independent; branching precedes dependent reduplication.

**dependencies:** 7.4.1;7.4.2;6.4.1;1.1.65;7.4.93;7.4.94

**exceptions:** काण्यादीनां च supplementary extension; root-marker dispute preserved.

**precedence:** Specific optionality qualifies ordinary shortening; ṛdit tension handled by traditional interpretation, not globally settled.

**visibility:** No new visibility exception; dependent reduplication remains provisional.

**variants:** Original witnesses align; SD Nyāsa heading भाव/जव damaged; traditional dispute over ṛdit in भ्राज/भास and additional काण्यादि members is supplementary corpus evidence, not master change.

**evidence_status:** Three electronic original displays directly checked; local traditional commentary examined; no full audit or independent manuscript authentication.

- Sanskrit Documents: भ्राजभासभाषदीपजीवमीलपीडामन्यतरस्याम्, line 3679, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html
- GRETIL: bhrāja-bhāsa-bhāṣa-dīpa-jīva-mīla-pīḍām anyatarasyām, line 6743, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm
- repository: भ्राजभासभाषदीपजीवमीलपीडामन्यतरस्याम्, line 84464, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Commentary: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.4.3.htm (Kāśikā 13; Nyāsa 17–18)

## 8.2.2 — नलोपः सुप्स्वरसंज्ञातुग्विधिषु कृति

**padaccheda:** नलोपः । सुप्-स्वर-संज्ञा-तुग्विधिषु । कृति

**anvaya:** सुब्विधौ स्वरविधौ संज्ञाविधौ कृति तुग्विधौ च नलोपः पूर्वत्र असिद्धः, न अन्यत्र। [editorial reconstruction]

**inheritance:** पूर्वत्रासिद्धम् 8.2.1; पदस्य 8.1.16 per structured repository.

**scope:** Restriction on otherwise applicable earlier-rule invisibility of final n deletion 8.2.7.

**classification:** नियम

**conditions:** Observer in earlier domain and operation category: sup-related (sup as target or following condition in technical sense), accent, designation, or kṛt-triggered tuk.

**operation:** Treat n deletion as unaccomplished only for specified earlier-rule categories; other earlier rules can see deletion.

**traditional_excerpt:** एतेष्वेव नलोपो असिद्धो भवति, न अन्यत्र।

**commentary:** Kāśikā defines scope and states kṛti qualifies tuk alone. Mahābhāṣya confirms sup-target and sup-context readings. Bālamanoramā distinguishes genuine sup-conditioned operations from incidental presence of a case ending and notes later ṣatva is not made blind by this rule. The traditional objection to necessity of tuk mention remains separate.

**examples:** राजभिः (7.1.9 not applied); राजभ्याम्; राजसु; पञ्च ब्राह्मण्यः; वृत्रहभ्याम् (no kṛt tuk)

**counterexamples:** राजाश्वः, राजीयति, राजायते (deletion visible); वृत्रहच्छत्रम् (non-kṛt tuk available); दण्डिषु (later rule not forced blind).

**formalization:** Hidden_nloss(observer)=DefaultHidden_8.2.1 AND (SupVidhi OR AccentVidhi OR SamjnaVidhi OR (TukVidhi AND KrtContext)). Other kinds of deletion not generalized.

**computational_principle:** Visibility is typed by producer effect, observing rule category and applicability of the inherited default, not chronological index alone.

**dependencies:** 8.2.1;8.2.7;8.1.16;7.1.9;7.3.102;7.3.103;6.1.214;6.2.90;4.1.10;6.1.69;6.1.71;6.1.101

**exceptions:** Non-kṛt tuk visible; unrelated operations visible; later observers do not inherit new blanket invisibility; competing traditional tuk account preserved.

**precedence:** Narrowing of the 8.2.1 default, not a fresh unrestricted prohibition.

**visibility:** Typed restriction expressly defines visibility relative to earlier observer.

**variants:** Originals agree; Kāśikā SD display सज्ञा typo; Bālamanoramā explicitly restricts कृति to तुक्, and distinguishes two explanations of दण्डिषु.

**evidence_status:** Three electronic original displays directly checked; local traditional commentary examined; no full audit or independent manuscript authentication.

- Sanskrit Documents: नलोपः सुप्स्वरसंज्ञातुग्विधिषु कृति, line 3863, https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html
- GRETIL: nalopaḥ sup-svara-sañjñā-tug-vidhiṣu kṛti, line 7069, https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm
- repository: नलोपः सुप्स्वरसंज्ञातुग्विधिषु कृति, line 88544, https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt

Commentary: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.2.2.htm (Kāśikā 12–13; Bālamanoramā 27; Mahābhāṣya āhnika 80)
- https://ashtadhyayi.com/bhashya/80?scroll=bhashya-82017: Mahābhāṣya: सुपो विधिः ... सुपि विधिः
- https://ashtadhyayi.com/sutraani/8/2/2?expand=sutra-commentary-padamanjari-region: Additional aligned presentation

## Integrity and scope

50 typed local candidate observations; 38 new directed candidate pairs; 15 new graph pairs. Three illustrative logical assertions, no complete Sanskrit derivations. All 32 pādas retained. Prior checkpoint nested current_batch_evidence was stale (D805 counts); recomputed for this run. No independent manuscript authentication. No new global supporting-corpus counts. R1–R4 unmodified, not independently revalidated. Implementation suspended. Next least-covered-pāda batch: 1.2.2, 2.3.4, 3.4.4, 4.4.4, 5.3.2, 6.3.12, 7.4.4, 8.4.2.


## E3-3983-D845
Eight local deeper records: 1.3.3, 2.3.5, 3.4.5, 4.4.5, 5.4.3, 6.3.13, 7.4.5, 8.2.3. See REPORT_E3-3983-D845.md.

# E3-3983-D861 — 2026-12-25

Continuation of E3-3983-D853; 117 predecessor members CRC verified. 3,983 original strings/IDs unchanged. Eight newly detailed E3 records (no level upgrade), 861 cumulative; 3122 remaining. 62 local dependency observations, 40 new endpoint candidates, 25 new graph pairs.

## 1.3.4 — न विभक्तौ तुस्माः

Kāśikā and Kaumudī protect final dental, s and m in case and verbal endings. Mahābhāṣya discusses the ataddhita qualification and the diagnostic u-marker in 5.3.24; Kāśikā calls this prohibition anitya. Do not mechanically equate every vibhakti-designated affix with protection.

**Model:** If FinalItCandidate(x) ∧ Vibhakti(x) ∧ last∈{t,th,d,dh,n,s,m} ∧ not Exceptional(x), inhibit designation. Separate designation from subsequent deletion.

**Evidence:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.3.4.htm (Kāśikā 25–27; LSK 30–32; Tattvabodhinī 46–48; Mahābhāṣya āhnika 13); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L167; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L283; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L3632

## 2.3.7 — सप्तमीपञ्चम्यौ कारकमध्ये

Nyāsa identifies two agent functions of Devadatta for two events; arrow example allows agent–object, object–source or object–location endpoint analysis. Interval itself is not necessarily source/location. Kāśikā denies ordered pairing because of absent svarita. Mahābhāṣya discusses whether action interval needs explicit mention; it is already covered by kāraka interval.

**Model:** Given distinct role instances r1,r2 and an interval I between them, domain(I)∈{time,distance} ⇒ AllowedCases(I)={5,7}. Same bearer(r1)=bearer(r2) does not imply r1=r2.

**Evidence:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.7.htm (Kāśikā 14–15; Nyāsa 19–20; Mahābhāṣya 2.3.7); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L501; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L890; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L11216

## 3.4.7 — लिङर्थे लेट्

Kāśikā expressly inherits optionality. Nyāsa decomposes नेषत्/तक्षिषत् using tip, i-elision, sip, āṭ and iṭ where appropriate. Vedic example passages not independently located in this run.

**Model:** If Vedic(c) ∧ LiṅMeaning(c), local alternatives=ordinary eligible lakāras ∪ {Leṭ}; realize through separate downstream rules.

**Evidence:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.4.7.htm (Kāśikā 12–14; Nyāsa 18–19); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L1202; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L2176; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L27344

## 4.4.7 — नौद्व्यचष्ठन्

Kāśikā uses बाहुका as feminine evidence against ṣit; distinguishes six prescribing sentences from seven actual ṣ-marked affixes within ṭhak authority. Nyāsa explains need for explicit enumeration because identical sandhi can mask marker identity.

**Model:** E=(Base=Nau ∨ vowelCount(Base)=2) ∧ InstrumentOfCrossing. If E choose ṭhan; technicalMarkers(ṭhan) excludes apparent ṣ. Count prescription and prescribed affix independently.

**Evidence:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.4.7.htm (Kāśikā 12–14; Nyāsa 18–19); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L1838; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L3342; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L41936

## 5.4.4 — अनत्यन्तगतौ क्तात्

Nyāsa distinguishes affected part from whole pot etc.; Bālamanoramā describes partial constituent extent; Tattvabodhinī distinguishes extent of action denoted by kta-base. Next 5.4.5 explicitly inhibits in sāmi-expression.

**Model:** Given relevant parts P(x), affected A(e,x)⊂P(x), kta-ending base and intended incomplete affectedness ⇒ local kan eligibility. Mere incomplete observation is not proof of partial affectedness.

**Evidence:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.4.4.htm (Kāśikā 12–14; Nyāsa 18–19; Bālamanoramā 23–25; Tattvabodhinī 29–30); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L2395; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L4370; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L54800

## 6.3.15 — प्रावृट्शरत्कालदिवां जे

Kāśikā describes as elaboration of preceding rule; Nyāsa identifies 3.2.97, 6.4.143 and 2.2.19 (upapada compound). Bālamanoramā includes naming condition; repository differs.

**Model:** E=left∈L ∧ locative ∧ right=Ja(derived from Jan); branch A adds Naming. If E retain sup. Do not treat two distinct authorizations as two separate retention edits.

**Evidence:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.15.htm (Kāśikā 12–14; Nyāsa 18–20; Bālamanoramā 24–25); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L3012; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L5508; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L69032

## 7.4.7 — उरृत्

Kāśikā and Nyāsa invoke vacanasāmarthya to override even more internal ir/ar/ār operations; t-marker restricts duration even if original is long. Nyāsa distinguishes allowing own form from creating a new ṛ. Dhātupāṭha mṛj variant independently found.

**Model:** For eligible c, allowed={ordinary ir/ar/ār branch as independently applicable, shortṛ branch}; if input shortṛ, shortṛ branch is identity on segment but inhibits competing operations.

**Evidence:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.4.7.htm (Kāśikā 12–14; Nyāsa 18–19; accented Dhātupāṭha 2.61); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L3683; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L6751; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L84560

## 8.4.3 — पूर्वपदात् संज्ञायामगः

Kāśikā presents two schools. Nyāsa explains that compound as a whole and members can each carry pada designation; broader whole-compound view makes rule restrictive, stricter same-pada reading makes it an extension. Separate clause division for g inhibition, not negation of restriction. Bālamanoramā follows previously unavailable cross-member authorization.

**Model:** Let trigger/target spans refer to a constituent tree. A: prior eligible across compound; constrain relevant cross-member targets by Naming ∧ not g. B: prior same-member eligible; add named cross-member targets satisfying not g. Do not equate intermediate authorization sets.

**Evidence:** https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.4.3.htm (Kāśikā 12–13; Nyāsa 22–23; Bālamanoramā 26–27); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L4094; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L7503; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L94016

## Next batches
1.2.4, 2.3.8, 3.1.9, 4.4.8, 5.4.5, 6.3.16, 7.3.9, 8.2.5

## Limitations
- No independent manuscript collation; E3 inherited status not upgraded.
- Nyāsa body for 1.3.4 unavailable in inspected presentation; alternative Mahābhāṣya and Tattvabodhinī consulted.
- 3.4.7 Vedic examples not independently authenticated; inherited optionality discrepancy retained.
- 4.4.7 ṣit enumeration cross-references need reconciliation; 6.3.15 naming inheritance disputed; 7.4.7 and 8.4.3 alternative interpretations not adjudicated.
- Māheśvara, Gaṇapāṭha and Uṇādi not freshly collated; Dhātupāṭha numbering alignment incomplete.
- No complete grammatical or mathematical audit; R1–R4 unchanged, not independently revalidated.

All implementation suspended. Three limited mathematical assertions passed, not Sanskrit derivational tests.


# E3-3983-D869 — same continuous research, 2026-12-25

Resumed from D861; all 122 archive entries CRC valid. 3983 original readings unchanged. Eight new detailed local records, E3 unchanged; 869 cumulative, 3114 remaining; zero complete audits. 54 local dependency observations, 49 new candidate pairs, 29 new graph pairs.


## 1.2.4 — सार्वधातुकमपित्

**padaccheda:** सार्वधातुकम् । अपित्

**anvaya:** अपित् सार्वधातुकं ङिद्वद् भवति। [editorial reconstruction]

**inheritance:** ङित् (1.2.1); not इट् or विभाषा

**scope:** Local atideśa; sārvadhātuka defined at 3.4.113

**classification:** अतिदेश

**conditions:** Affix is sārvadhātuka and lacks p-it, evaluated on the complete eligible affix.

**operation:** Attribute ṅit behavior, not literal insertion.

**traditional_excerpt:** सार्वधातुकं यदपित् तन् ङिद्वद् भवति।

**commentary:** Nyāsa examines prasajya versus paryudāsa for apit. Both readings are defended: p-it of first-person Loṭ belongs to the ending, not its āṭ augment; a merged final piece is not itself the complete sārvadhātuka. Alternative argument invokes priority of aṅga operation over phoneme operation.

**examples:** कुरुतः; कुर्वन्ति; चिनुतः; चिन्वन्ति

**counterexamples:** कर्ता, कर्तुम् (non-sārvadhātuka); करोति, करोषि, करोमि (pit)

**formalization:** Eligible(a)=Sārvadhātuka(a) ∧ ¬Pit(a); assign attributed Ṅit(a). Do not infer property of whole from arbitrary merged part.

**dependencies:** 1.2.1;3.4.113;3.4.114;1.1.5;3.4.92;6.1.82;6.4.130;6.4.98

**exceptions:** Pit excluded; alternative negative constructions analyzed, not collapsed.

**precedence:** Nyāsa cites aṅga operation priority in alternative argument.

**visibility:** No special asiddha override established.

**computational_principle:** Property ownership must survive composition; negation operates on typed objects.

**variants:** Original witnesses agree; SD commentary has सार्वधतुकम् typo.

**evidence_status:** Three electronic original displays inspected, disagreements preserved; bounded traditional commentary; no manuscript authentication or complete audit.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.2.4.htm (Kāśikā 24–25; Nyāsa 35–36); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L93: सार्वधातुकमपित्; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L144: sārvadhātukam apit; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L1880: सार्वधातुकमपित्; 

## 2.3.8 — कर्मप्रवचनीययुक्ते द्वितीया

**padaccheda:** कर्मप्रवचनीययुक्ते । द्वितीया

**anvaya:** कर्मप्रवचनीयेन युक्ते अनभिहिते द्वितीया विभक्तिर्भवति। [editorial reconstruction]

**inheritance:** अनभिहिते (2.3.1, repository authority)

**scope:** 2.3.1; designation domain 1.4.83 onward

**classification:** विधि

**conditions:** Nominal directly associated with qualified karmapravacanīya usage.

**operation:** Authorize accusative.

**traditional_excerpt:** कर्मप्रवचनीयैर् युक्ते द्वितीया

**commentary:** Nyāsa anchors anu in 1.4.83. Bālamanoramā treats japa as identifying sign and cause of subsequent rain, arguing that the special designation supplies accusative despite later general causal instrumental 2.3.23.

**examples:** शाकल्यस्य संहितामनु प्रावर्षत्; आगस्त्यमन्वसिञ्चत् प्रजाः; पर्जन्यो जपमनु प्रावर्षत्

**counterexamples:** धनेन कुलम् (causal instrumental contrast, no qualified anu)

**formalization:** E(x,p)=Karmapravacanīya(p)∧DirectRelation(x,p); special route Case(x)=2, not a claim for every lexical anu.

**dependencies:** 2.3.1;1.4.83;2.3.23;2.3.9;2.3.10

**exceptions:** Later specific prescriptions 2.3.9–11 need separate examination.

**precedence:** Bālamanoramā uses purpose of designation to justify precedence over later 2.3.23.

**visibility:** No special override established.

**computational_principle:** Contextual designation and purpose-sensitive precedence outweigh bare lexical match.

**variants:** Originals align; SD has शाकल्यसय and विभ्क्तिर् transcription defects.

**evidence_status:** Three electronic original displays inspected, disagreements preserved; bounded traditional commentary; no manuscript authentication or complete audit.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.8.htm (Kāśikā 14–16; Nyāsa 20–22; Bālamanoramā 25–26); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L502: कर्मप्रवचनीययुक्ते द्वितीया; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L891: karmapravacanīya-yukte dvitīyā; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L11240: कर्मप्रवचनीययुक्ते द्वितीया; 

## 3.1.9 — काम्यच्च

**padaccheda:** काम्यच् । च

**anvaya:** आत्मनः कर्मणः सुपन्ताद् इच्छायां काम्यच् प्रत्ययोऽपि भवति। [editorial reconstruction]

**inheritance:** कर्मणः, इच्छायाम्, वा (3.1.7); सुपः, आत्मनः, क्यच् (3.1.8)

**scope:** प्रत्ययः, परश्च, आद्युदात्तश्च (3.1.1–3)

**classification:** विधि

**conditions:** Subanta denoting desired object for oneself; optional suffix route.

**operation:** Authorize kāmyac alongside kyac; initial k retained.

**traditional_excerpt:** योगविभाग उत्तरत्र क्यचो ऽनुवृत्त्यर्थः।

**commentary:** Nyāsa explains separate rule prevents both suffixes carrying into 3.1.10. Two explanations for retained k: lack of relevant marker purpose, or analysis with an extra initial c marker protecting k. Because affix follows subanta rather than root, ordinary ārdhadhātuka conditions do not automatically apply.

**examples:** पुत्रकाम्यति; वस्त्रकाम्यति; उपयट्काम्यति

**counterexamples:** Constructed contrast: simile-only 3.1.10 does not inherit kāmyac through 3.1.9.

**formalization:** Eligible(desire) → {kyac,kāmyac, ordinary expression where optional}; carry(3.1.10)={kyac}, not both. Distinguish marker status from literal consonant.

**dependencies:** 3.1.7;3.1.8;3.1.10;1.3.8;3.4.114;7.3.84;3.1.32;6.1.15

**exceptions:** Initial k not treated as ordinary deletable marker in this affix; alternative traditional justifications retained.

**precedence:** Separate prescription limits downstream inheritance; not blanket nearest-rule inheritance.

**visibility:** No special override for prescription itself established.

**computational_principle:** An operation may be eligible locally but excluded from inherited scope; explicit origin type matters.

**variants:** Originals align; extra-c analysis is commentary, not a changed Sūtra.

**evidence_status:** Three electronic original displays inspected, disagreements preserved; bounded traditional commentary; no manuscript authentication or complete audit.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.1.9.htm (Kāśikā 12–14; Nyāsa 24–25); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L669: काम्यच्च; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L1196: kāmyac ca; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L15056: काम्यच्च; 

## 4.4.8 — चरति

**padaccheda:** चरति

**anvaya:** तेनेति तृतीयासमर्थात् गच्छति भक्षयति वा इत्यर्थे ठक् प्रत्ययो भवति। [editorial reconstruction]

**inheritance:** तेन (4.4.2)

**scope:** 4.4.1 ठक्; 4.1.1, 4.1.76, 4.1.82; 3.1.1–3

**classification:** विधि

**conditions:** Instrumental-related base with movement or eating sense of car.

**operation:** Authorize ṭhak, subject to narrower subsequent rules.

**traditional_excerpt:** चरतिर्भक्षणे गतौ च वर्तते।

**commentary:** Kāśikā and Kaumudī distinguish both senses. SD Kāśikā heading परति and example दधिकः conflict with lemma and other display; alternative ashtadhyayi.com Kāśikā reads दाधिकः. Nyāsa body unavailable.

**examples:** दाधिकः; हास्तिकः; शाकटिकः

**counterexamples:** Constructed contrast: unrelated lexical sense or no instrumental relationship does not establish this route.

**formalization:** E=InstrumentalRelation ∧ Sense(car)∈{movement,eating}; output affix Ṭhak unless more specific authorization.

**dependencies:** 4.4.1;4.4.2;4.1.82;4.4.9;4.4.10;6.4.144

**exceptions:** 4.4.9–11 specialize following contexts; no exhaustive exception audit.

**precedence:** Scoped special affixes to be resolved separately.

**visibility:** No special override established.

**computational_principle:** Lexical polysemy must be represented as explicitly qualified semantic alternatives.

**variants:** GRETIL parati and SD commentary heading परति versus SD and repository चरति; दधिकः/दाधिकः example variant.

**evidence_status:** Three electronic original displays inspected, disagreements preserved; bounded traditional commentary; no manuscript authentication or complete audit.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.4.8.htm (Kāśikā 12–14; LSK 18–20; Bālamanoramā 28–29; Nyāsa empty); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L1839: चरति; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L3344: parati; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L41960: चरति; https://ashtadhyayi.com/sutraani/4/4/8; https://sanskritdocuments.org/doc_z_misc_major_works/dhatupatha_index_svara.html?lang=sa

## 5.4.5 — न सामिवचने

**padaccheda:** न । सामिवचने

**anvaya:** सामिपर्याये उपपदे क्तान्तात् कन् प्रत्ययो न भवति। [editorial reconstruction]

**inheritance:** कन् (5.4.3), क्तात् (5.4.4)

**scope:** Taddhita 4.1.76; 3.1.1–3; वा 4.1.82 per repository

**classification:** प्रतिषेध; ज्ञापक interpretation disputed

**conditions:** Half/incomplete sense already expressed by associated word; qualified kta-ending expression.

**operation:** Inhibit kan; scope debated (partial-meaning kan versus independently licensed svārthika kan).

**traditional_excerpt:** वचनग्रहणं पर्यायलाभार्थम् [Bālamanoramā excerpt]

**commentary:** Kāśikā and Nyāsa argue prohibition would be redundant for partial-meaning kan because the meaning is already expressed; infer independent svārthika kan through jñāpaka. Mahābhāṣya proposition 5903 instead explicitly calls prohibition unnecessary; Bālamanoramā reports rejection and alternate account.

**examples:** सामिकृतम्; सामिभुक्तम्; अर्धकृतम्; नेमकृतम्; बहुतरकम् (separate svārthika example)

**counterexamples:** भिन्नकम् (prior partial-affect rule without explicit half expression)

**formalization:** Model A: block eligible svārthika kan when HalfMeaningUpapada; Model B: partial meaning already realized → no semantic need for kan; no independent prohibition required. Preserve both.

**dependencies:** 5.4.3;5.4.4;4.1.76;4.1.82;3.1.1

**exceptions:** Synonyms included; independent self-meaning affix remains interpretively disputed.

**precedence:** Do not represent as simple exception to 5.4.4 only.

**visibility:** No special override established.

**computational_principle:** A redundant restriction can diagnose a latent authorization in one traditional theory and be rejected in another.

**variants:** Originals align; SD वानग्रहणं damaged; alternative commentary वचनग्रहणं; competing traditional interpretations.

**evidence_status:** Three electronic original displays inspected, disagreements preserved; bounded traditional commentary; no manuscript authentication or complete audit.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.4.5.htm (Kāśikā 12–13; Nyāsa 17–18; Bālamanoramā 22–23; Tattvabodhinī 26–27); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L2396: न सामिवचने; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L4372: na sāmivacane; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L54824: न सामिवचने; https://sanskritvidya.com/panini/5/4/5; https://sanskritvidya.com/library/mahabhasya/22

## 6.3.16 — विभाषा वर्षक्षरशरवरात्

**padaccheda:** विभाषा । वर्ष-क्षर-शर-वरात्

**anvaya:** वर्षक्षरशरवरेभ्यः परस्याः सप्तम्याः जे उत्तरपदे विभाषा अलुग् भवति। [editorial reconstruction]

**inheritance:** सप्तम्याः (6.3.9); जे (6.3.15); हलदन्तात् in repository

**scope:** अलुग् उत्तरपदे (6.3.1)

**classification:** विधि / विकल्प

**conditions:** Four explicitly named prior bases with locative ending and following ja.

**operation:** Optional retention or deletion of locative ending.

**traditional_excerpt:** जे उत्तरपदे विभाषा अलुग् भवति।

**commentary:** Kāśikā specifies four bases and four pairs; Bālamanoramā supplies locative inheritance. GRETIL short text is supported by Kāśikā lemma but not by full SD/repository text. No independent manuscript adjudication.

**examples:** वर्षेजः/वर्षजः; क्षरेजः/क्षरजः; शरेजः/शरजः; वरेजः/वरजः

**counterexamples:** Constructed contrast: other right member not covered by this rule.

**formalization:** E=Left∈{varṣa,kṣara,śara,vara}∧LocativeEnding∧Right=ja; branches={Retain,Delete}.

**dependencies:** 6.3.1;6.3.9;6.3.14;6.3.15;2.4.71;6.3.17

**exceptions:** Additional naming condition not settled here; do not generalize from full four-base list.

**precedence:** Specific optional rule against ordinary deletion/retention context.

**visibility:** No special override established.

**computational_principle:** Textual witness can omit a lexical set supplied by commentary; preserve distinct text and reconstructed guard.

**variants:** Major: GRETIL vibhāṣā only; SD/repository full enumeration; SD commentary header 6.3.15, Kāśikā 6.3.16.

**evidence_status:** Three electronic original displays inspected, disagreements preserved; bounded traditional commentary; no manuscript authentication or complete audit.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.16.htm (Kāśikā 12–14; Bālamanoramā 22–24; Nyāsa empty); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L3013: विभाषा वर्षक्षरशरवरात्; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L5510: vibhāṣā; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L69056: विभाषा वर्षक्षरशरवरात्; https://vedicreader.com/v/s/6.3.16

## 7.3.9 — पदान्तस्यान्यतरस्याम्

**padaccheda:** पदान्तस्य । अन्यतरस्याम्

**anvaya:** श्वादेः पदशब्दान्तस्य अङ्गस्य पूर्वोक्तं कार्यम् अन्यतरस्यां न भवति। [editorial reconstruction]

**inheritance:** श्वादेः (7.3.8); न; ऐच् (7.3.3); taddhita domain; repository does not explicitly inherit इञि

**scope:** अङ्गस्य (6.4.1)

**classification:** विकल्प of prior prohibition

**conditions:** Qualified śva-initial stem ending specifically in lexical पद, not arbitrary grammatical word boundary.

**operation:** Optional prior prohibition; permits either ordinary initial vṛddhi or special aiC augmentation where otherwise qualified.

**traditional_excerpt:** पदशब्दान्तस्येत्यर्थः।

**commentary:** Nyāsa identifies optionalization of obligatory prohibition; Bālamanoramā notes prohibition option yields operation option. Commentary derivation uses अण्; do not restrict solely to literal iñ from earlier rule.

**examples:** श्वापदम्; शौवापदम्

**counterexamples:** Constructed contrast: a stem merely at a word boundary but not ending in lexical pada is insufficient.

**formalization:** Let P=prior prohibition and A=alternative operation; qualified context makes P optional, so branch P holds vs P released. Maintain correlated vṛddhi/augmentation choice.

**dependencies:** 7.3.8;7.3.3;7.3.4;7.2.117;7.2.118;6.4.1;6.3.136;4.3.120

**exceptions:** Suffix scope beyond iñ is commentary-qualified; independent example lengthening debates remain.

**precedence:** Optional prohibition, not arbitrary optional transformations.

**visibility:** No special override established.

**computational_principle:** A word used as a lexical suffix condition is not a technical boundary; negation option is correlated with available operations.

**variants:** Originals align; SD Nyāsa example OCR damaged.

**evidence_status:** Three electronic original displays inspected, disagreements preserved; bounded traditional commentary; no manuscript authentication or complete audit.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.3.9.htm (Kāśikā 12–14; Nyāsa 18–20; Bālamanoramā 23–25); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L3564: पदान्तस्यान्यतरस्याम्; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L6524: padāntasya anyatarasyām; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L81728: पदान्तस्यान्यतरस्याम्; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.3.8.htm; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.3.3.htm

## 8.2.5 — एकादेश उदात्तेनोदात्तः

**padaccheda:** एकादेशः । उदात्तेन । उदात्तः

**anvaya:** उदात्तेन सह अनुदात्तस्य एकादेश उदात्तो भवति। [editorial reconstruction]

**inheritance:** अनुदात्तस्य (8.2.4)

**scope:** पूर्वत्रासिद्धम् (8.2.1)

**classification:** विधि, स्वर

**conditions:** Single substitution combining udātta and anudātta vowels in qualified domain.

**operation:** Assign udātta to merged segment rather than svarita; next rule further qualifies.

**traditional_excerpt:** उदात्तेन सहानुदात्तस्य य एकादेशः स उदात्तो भवति। [alternative Kāśikā display]

**commentary:** Nyāsa distinguishes inherited anudātta from general svarita and explains both original vowels in pacanti/yajanti are anudātta because later svarita is asiddha for earlier pararūpa. Mahābhāṣya discusses explicit siddhatva for ekādeśa accent in other observer contexts.

**examples:** अग्नी; वायू; वृक्षैः (Kāśikā); प्लक्षै (damaged display)

**counterexamples:** पचन्ति; यजन्ति (both inputs anudātta in relevant phase)

**formalization:** Merge(a,b) & unordered accents={U,A} → accent(result)=U, subject to 8.2.6. Evaluate input accent as visible to merger, not final display.

**dependencies:** 8.2.1;8.2.4;8.2.6;3.1.4;6.1.98;6.1.85;6.1.94;8.4.66

**exceptions:** 8.2.6 qualified optional svarita; no exhaustive accent audit.

**precedence:** Specific merged-accent rule over competing svarita; subsequent rule refines.

**visibility:** Later svarita hidden to earlier pararūpa per Nyāsa; Mahābhāṣya discusses additional selective visibility.

**computational_principle:** A merged segment requires provenance of both source accents and observer-relative temporal state.

**variants:** GRETIL udātena (single t) and SD Kāśikā उदातेन vs master उदात्तेन; inconsistent वृक्षैः/वृक्षी and प्लक्षै/प्लक्षौ example display; Nyāsa reference 8.4.65 vs master 8.4.66.

**evidence_status:** Three electronic original displays inspected, disagreements preserved; bounded traditional commentary; no manuscript authentication or complete audit.

Sources: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.2.5.htm (Kāśikā 12–14; Nyāsa 18–19); https://sanskritdocuments.org/doc_z_misc_major_works/aShTAdhyAyI.html L3866: एकादेश उदात्तेनोदात्तः; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_pANini-aSTAdhyAyI.htm L7075: ekādeśa udātena+udāttaḥ; https://raw.githubusercontent.com/ashtadhyayi-com/data/master/sutraani/data.txt L88616: एकादेश उदात्तेनोदात्तः; https://sanskritvidya.com/panini/8/2/5; https://sanskritvidya.com/library/mahabhasya/32/2

## Supporting evidence
{
  "scope": "Local supporting evidence; no unique global coverage increase claimed",
  "Mahābhāṣya": [
    {
      "rule": "5.4.5",
      "excerpt": "सामिवचने प्रतिषेधानर्थक्यम् प्रकृत्यभिहितत्वात्",
      "source": "https://sanskritvidya.com/library/mahabhasya/22",
      "status": "Independent local passage read; alternative Kāśikā theory retained"
    },
    {
      "rule": "8.2.5",
      "excerpt": "तस्य सिद्धत्वम् वक्तव्यम्",
      "source": "https://sanskritvidya.com/library/mahabhasya/32/2",
      "status": "Related ekādeśa accent visibility discussion"
    }
  ],
  "Vārttikas": [
    {
      "rule": "5.4.5",
      "number": "5903 in rule-linked display",
      "source": "https://sanskritvidya.com/panini/5/4/5",
      "status": "Separate from original"
    }
  ],
  "Dhātupāṭha": [
    {
      "id": "1.640",
      "text": "चरँ गत्यर्थाः; चरतिर्भक्षणार्थोऽपि (accent omitted here)",
      "source": "https://sanskritdocuments.org/doc_z_misc_major_works/dhatupatha_index_svara.html?lang=sa",
      "status": "HTML accented index examined; alternate glosses retained"
    }
  ],
  "Gaṇapāṭha": "Dvārādi membership of śvan reported by Kāśikā 7.3.8; independent list not freshly authenticated",
  "Māheśvara": "Previous evidence retained; no fresh collation",
  "Uṇādi": "Previous evidence retained"
}

## Blockers
Nyāsa bodies 4.4.8 and 6.3.16 unavailable; 7.3.9 example OCR damaged. GRETIL parati (4.4.8) and short vibhāṣā (6.3.16) unresolved; no independent manuscript collation. R1–R4 not modified or revalidated; no engine code, CRUD, Mahāchakra or benchmarks. Prior supporting counts inherited, not upgraded.

Next: 1.3.5, 2.3.9, 3.4.8, 4.4.9, 5.3.4, 6.3.17, 7.4.8, 8.4.4

## E3-3983-D901
{'checkpoint': 'E3-3983-D901', 'detailed_records': 901, 'remaining_detailed': 3082, 'local_dependency_observations': 57, 'new_dependency_candidates': 57, 'new_graph_pairs': 25}
