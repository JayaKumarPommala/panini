

## Continuation from E3-2994 — E3-2999 (2026-12-13)
- 1.1.72: Suffix-domain expansion is not whole-operand rewrite; distinguish qualifier roles; Eligible = descriptor_match AND (exact OR ends_with) AND permitted_scope; target resolution independent
- 2.4.35: Separate intended context from physically materialized suffix; avoid wrong evaluation order; If IntendedArdha then choose root substitution first; select suffix on substituted root.
- 3.3.100: Rule segmentation changes authorization set; different derivations may converge on same form; Allowed(qualified kṛ)={Śa,Kyap,Ktin} in split reading; not all applied together
- 4.3.101: Separate originator, promulgator and ordinary teacher roles; E=instrumental_relation AND qualified_promulgation; affix determined independently
- 5.3.102: Same surface-related affixes can carry different downstream metadata; Base reading Allowed={Ḍha}; split reading Allowed={Ḍha,Ḍhañ} when E
- 6.3.101: Conjunction of structural and phonological conditions; not merely adjacency; E=Ku AND Tatpurusha AND VowelInitialLatter; supplementary Tri extension separate
- 7.2.99: Bind property to the correct structural entity; E=NumeralIn{3,4} AND InnerFeminine AND Vibhakti; outer gender irrelevant
- 8.4.11: Identical phoneme requires separate structural provenance; explicit num branch not redundant; E=QualifiedTrigger AND (LatterStemFinalN OR WholeCompoundNumN OR CaseN) AND NOT Excluded

## E3-3004
- 1.1.73: j=min{i: vowel(x_i)}; Vṛddha(X)=defined(j) and Vṛddhi(x_j); supplementary domains separate. First qualifying position determines whole-object classification; no need to inspect subsequent vowels once first vowel known
- 2.1.35: Eligible=InstrumentalIngredient(x) ∧ Edible(y) ∧ ∃e(Mix(e) ∧ Instrument(e,x) ∧ Patient(e,y)). Represent an inferred relation without inventing then deleting an intermediate token; shared event alone insufficient without correct roles
- 3.4.96: AllowedLocal= {e,ai} if Leṭ ∧ e ∧ not PreviousDomain else no local authorization. Optional rule is restricted by immediately preceding domain; never propagate option into its mandatory sibling
- 4.4.95: Eligible=Hṛdaya ∧ Genitive ∧ Dear ∧ ConventionalDesignation. Inherited semantic scope can be decisive even where repository inheritance is empty
- 5.4.101: Eligible=FinalKhārī ∧ (Dvigu ∨ (Tatpuruṣa ∧ Ard before Khārī)); local Ṭac option. Preserve alternative inherited routes; do not require incompatible classes simultaneously
- 6.4.99: Eligible=Root∈{tan,pat} ∧ Vedic ∧ VowelInitial ∧ (Kit∨Ngit); local deletion of n−2; block 6.4.120 in cited overlap. A prescribed transformation can entail suppression of a competing path even where a general visibility rule suggests otherwise; distinguish local justification from global precedence
- 7.2.100: Eligible=DerivedNumeral ∧ VowelInitialVibhakti ∧ FinalṚ; local r chosen over overlapping guṇa; else no local authorization. Repeated-looking transformation can be necessary to control conflicts and preserve the earlier stage
- 8.1.12: Eligible=QualityWord ∧ SimilaritySense; authorize duplicate; retain independent जातीय where applicable. A transient metaphor does not establish lexical type; multiple authorized expressions may remain available

159 finite comparisons, 20 differences, two byte-identical executions.

## E3-3009
- 1.1.74: Vṛddha(x) = ordinary_first_vowel_route(x) OR qualified_Tyadādi(x); later reference to earlier condition remains possible. Separate availability of inherited context from local use; independent authorization route
- 2.2.35: If Bahuvrīhi and one qualified locative/qualifier, enforce its preceding position unless separately authorized exception; other constraints unresolved. Specify required local order; resolve ties/exception constraints independently
- 3.1.110: E = KṛtyaScope AND Upadhā(visibleRoot)=short_ṛ AND root not in {kḷp,cṛt}. First identify visibility and exact position, then apply class predicate with exclusions
- 4.1.107: E_yan = Descendant AND Āṅgirasa AND base in {kapi,bodha}; maintain independent Gargādi membership. Restrict one consumer without deleting a shared classification; same prescription can restrict one operand and authorize another
- 5.1.111: E = Anupravacanādi(x) AND Purpose(x,y); separate structural extension uses root provenance plus prior member. Lexical exceptions and structural extensions can overlap; do not treat every suffix-shaped word as eligible
- 6.1.108: E = samprasāraṇa_provenance AND vowel_following AND qualified_internal_context; when authorized F(a,b)=a; Vedic option distinct. Preserve transformation origin and local context; do not re-trigger from a later external neighbor
- 7.2.101: For simple eligible inputs outputs {jarā,jaras}; local conflict graph luk→am→jaras (suppression direction reversed in execution); a blocked rule need not reactivate merely because blocker is itself blocked. Model blocked opportunity and competing rules explicitly; transitive winner selection does not imply reopening all losers
- 8.2.12: If naming and listed lexical route, authorize prescribed output relation; ordinary forms stay on baseline route; alternate base analyses separate. A listed result may encode additional transformations beyond a shared effect; avoid collapsing different derivational origins


## E3-3014
- 1.1.75: FirstVowelInEO AND EasternTerritoryName — A matching value is insufficient without the correct semantic type and geography
- 2.3.35: If NonSubstance AND DistanceSense: {2,3,5}; do not add 6 merely from adjacency — Bind case alternatives to the correct operand; nonconsecutive inheritance is selective
- 3.2.96: Past AND SahaUpapada AND RootIn{Yudh,Kṛñ}; not Object(Saha) — Terminate an inherited condition that cannot apply to the new operand type
- 4.2.96: ResidualScope AND (base,meaning) in ordered 3-pair relation — Use ordered relational matching, not independent membership tests
- 5.2.101: Possession AND base in {प्रज्ञा,श्रद्धा,अर्चा}; वृत्ति branch tagged long-text or supplement — Version-specific operation domains can give similar results without identical textual authority
- 6.2.100: FinalPura AND BeginsWithLexeme(FirstConstituent,{Ariṣṭa,Gauḍa}); accent at its end — Matching the beginning of a component need not restrict transformation to that initial lexeme
- 7.3.101: FinalShortA AND Sārvadhātuka AND YañInitial; replace duration; no additional token — Equal final output is insufficient if intermediate insertion enables additional consumers
- 8.3.12: ExactKān AND TechnicalĀmreḍita; surface equality alone insufficient — Track repetition relation and relation-bound inheritance, not just duplicate strings

## E3-3019
- 1.2.1: E=(GāṅSubstitute OR Kuṭādi) AND NOT(Ñit OR Ṇit); effectiveṅit := nativeṅit OR E. Behavioral transfer is not token insertion; do not erase existing compatible properties
- 2.4.36: E=Ad AND (Lyap OR (Tinitial AND Kit)); It(i)=false. Typed annotations and branch-specific eligibility; apparent redundancy can signal precedence
- 3.3.101: E=Iṣ AND Bhāva AND feminine; E => authorize(Śa), suppress(Yak). A prescribed output may encode positive authorization and negative constraint together
- 4.3.102: E=NamedTeacher AND Prokta AND Vedic; E => chaṇ. Later textual statement may delimit an earlier rule; do not assume all scope flows forward
- 5.3.103: E=Śākhādi AND Resemblance; compare with added Replica restriction separately. Technical marker differences can affect downstream accent although payload resembles another affix
- 6.3.102: E102=Ku AND Tatpuruṣa AND (Ratha OR Vada); joint E101/102=Ku AND Tatpuruṣa AND (VowelInitial OR NamedMember). An exception expands one condition without removing other structural conditions
- 7.2.102: E=InPrefixThroughDvi AND Vibhakti AND NOT(Name OR Subordinate); principal compound can qualify. Range endpoint and contextual role matter; group membership alone insufficient
- 8.4.12: E=Compound AND OneVowelFinalMember AND Trigger AND TargetOrigin AND permittedInterveners; E => {ṇ} not {n,ṇ}. Repeated operator can explicitly terminate a control scope; no duplicate execution implied

E3-3024: typed augment versus entire affix (1.2.2); material/product versus general purpose (2.1.36); explicit scope to prevent overlap (3.4.97); lexical sense by semantic scope (4.4.96); deleted-affix provenance (5.4.102); noncommuting destructive operations (6.4.100); extension with retained predicates (7.3.102); agent-state versus object property (8.1.13). Modern abstractions only.


## E3-3029
- 1.2.3: One predicate, two qualified behavioral branches; preserve other properties — Eligible=root AND iṭ; alternatives={effective ṅit, no transferred ṅit}
- 2.2.36: Ordering constraint is not total sorting; semantic role and morphology independent — Default first if Bahuvrīhi AND niṣṭhā; exception permits reverse without globally cancelling default
- 3.1.111: A surface-equivalent shorter representation may fail to encode a conflict-control property — E=Khan AND Kṛtya; effect=(kyap, final n→ī); surface merge a+ī→e
- 4.1.108: Preserve overlapping membership, restrict only competing operation in qualified context — Allowed(Vatanda,Angirasa)={yañ}; otherwise {yañ,aṇ} in qualified gotra domain
- 5.1.112: Typed structural component differs from mere nonempty prefix — E=Samāpana AND preceding actual pada AND Purpose
- 6.1.109: Preserve exact earlier operand with boundary and duration qualification — E=PadaFinalEng AND following short a AND Saṃhitā; F(e/o,a)=e/o
- 7.2.103: Explicit whole-operand replacement can avoid unintended retained segments — E=Kim AND Vibhakti; substitute ka; preserve qualified akac context
- 8.2.13: Actual attribute presence differs from selected semantic relation — E=Udaka AND Matup AND (intended ocean sense OR Name)

## E3-3034

- 1.2.4: Predicate attaches to typed whole, not a coincident fragment. Model: E=S AND NOT P; effective_ngit=native_ngit OR E
- 2.3.36: Resolve operand roles; optional case inventory is not one globally selected case. Model: E=Unexpressed AND (Locus OR NearFar); output includes case 7
- 3.2.97: A technical marker may encode an otherwise unavailable downstream operation. Model: E=Jan AND Past AND LocativeUpapada
- 4.2.97: Literal membership and technical class are different predicates; preserve variant inventories. Model: E=Residual AND LexicalNadyadi; not TechnicalNadi
- 5.2.102: Local ordered mapping does not imply universal correspondence; repeated declaration can protect an alternative. Model: E=Possession AND (base,affix) in {(tapas,vini),(sahasra,ini)}
- 6.2.101: Suppress one operation without assigning inverse output. Model: Block=PriorAccentEligible AND NamedBase AND FinalPura
- 7.2.104: Match typed initial phoneme, not literal pronunciation-aid sequence. Model: E=Kim AND Vibhakti AND Initial in {t,h}
- 8.3.13: Visibility is consumer-specific; neither raw original symbols nor indiscriminate final state suffices. Model: E=VisibleḌhPair AND qualified internal scope; visibility includes specifically recognized ṣṭutva effect

These are local abstractions; no implementation authorization.


## E3-3039 research additions

- 1.2.5: E=Liṭ AND NOT pit AND NOT clusterFinal; not restricted to single consonant endings. Boolean complement is not a neighboring-class selection; local conflict priority requires evidence.
- 2.4.37: E=Ad AND (Luṅ OR San); operation returns payload ghas and technical ḷ-it effect. Keep operational metadata even when marker absent from final surface.
- 3.3.102: E=Dhātu AND AffixFinal AND FeminineScope; E -> append a. Structural history matters: derived-root status, not arbitrary final substring.
- 4.3.103: E=NamedSeer AND Prokta AND QualifiedText; retain ṇit in inherited affix specification even when current base already vṛddha. Distinguish local no-op from globally unnecessary metadata.
- 5.3.104: E=Dru AND Resemblance AND IntendedBhavya; E -> prescribed dravya. Lexical output does not determine intended semantic predicate; preserve sense.
- 6.3.103: E=Ku AND TṛṇaFinalMember AND IntendedKind; E -> kat. Same lexical pair can require different output depending on semantic relation.
- 7.3.103: E=FinalA AND Plural AND Sup AND JhalInitial; E -> e. Explicit guard is not redundant merely because another rule might handle one overlap.
- 8.4.13: E=Trigger AND IntervenersOK AND NOriginOK AND ContainsVelar(FinalMember); not just StartsVelar. Containment matching differs from initial-position matching; explicitly recalled condition can have bounded lifetime.

Provisional local abstractions only; no implementation or benchmark.

## E3-3044 — provisional
- 1.2.6: Separate explicit exception from proof that it is redundant under another derivational account Model: Kāśikā route: Liṭ AND (Indh OR Bhū); compare ordinary rule and apit-only reading
- 2.1.37: Exact lexical identity not unrestricted semantic equivalence; separately register extension Model: E = ablative AND literalBhaya AND nominalPair; optional compound
- 3.4.98: Bind optionality to correct person and phoneme; alternative wording must preserve scope Model: E=Leṭ AND firstPerson AND s; outputs {retain,delete}
- 4.4.97: Infer missing relation from semantics; preserve pair correspondence and action/measure distinction Model: E=qualifiedGenitive AND namingScope AND pair in {(mata,karaṇa),(jana,jalpa),(hala,karṣa-action)}
- 5.4.103: Conjunction across independent types; alternatives only within ending predicate Model: E=Vedic AND neuter AND Tatpuruṣa AND (anFinal OR asFinal); optionality separate
- 6.4.101: Rule-specific reactivation and conflict resolution; no universal single-pass or restart policy Model: E=(Hu OR JhalFinal) AND Hi AND ConsonantInitial; reactivation policy depends on qualified conflict
- 7.2.105: Equal target output under idealized route does not guarantee equivalent competing effects or prefix retention Model: E=Kim AND At AND Vibhakti; replace whole operand, not suffix-only transformation
- 8.1.14: Distributive relationship maps each item to its own property; not arbitrary all-to-all matching Model: E=distributive AND (ownNature OR ownBelonging); output prescribed form with two effects

## E3-3049
- 1.2.7: NamedRoot AND Ktva => kit; do not infer not-kit for every other root. A declaration protecting an existing property against later suppression is not redundant.
- 2.2.37: Eligible => {N+A,A+N}; nonmember retains ordinary rule. An extensible pattern class may authorize a bounded permutation, not arbitrary sorting.
- 3.1.112: ExactBhṛñ AND NonName => Kyap; prefix exception handled separately. Same surface root is insufficient without lexical identity and semantic role.
- 4.1.109: Vataṇḍa AND Angirasa AND Feminine AND YaÑ => Luk(YaÑ). Delete a qualified operand without erasing unrelated classification.
- 5.1.113: SingleHousePurpose AND Thief => prescribed form; marker effects separately qualified. Preserve effect-level restrictions even where payload generation already works.
- 6.1.110: For v in {e,o}, a in component of {Ṅasi,Ṅas}: F(v,a)=v; all four pairs. Equal-size lists do not imply zipped mapping; shared operand property may authorize all combinations.
- 7.3.104: FinalA AND Os => E; union with plural-jhal route not intersection. Preserve shared transformation but replace branch-specific conditions.
- 8.2.14: GoodKingRelation AND RājanMatup => retain n or alternative derivation; gender not fixed. Same output can have competing derivational explanations; semantic trigger distinct from denoted entity.

## E3-3054 provisional local principles
- 1.2.8: Same declaration can add, protect or leave intact behavior depending on operand
- 2.3.37: A qualified one-time event can serve as reference; frequency and eligibility differ
- 3.2.98: Case relation and semantic class independently constrain eligibility
- 4.2.98: Co-listed operands help disambiguate homonymous lexical types
- 5.2.103: Separate declarations can encode different inheritance lifetimes, not just local output
- 6.2.102: Both operands independently qualified; effect targets first constituent only
- 7.2.106: Precise positional and affix identity guard prevents destructive replacement
- 8.3.14: Ownership is distinct from terminal position; split rules can delimit downstream inheritance
No implementation authorization.

## E3-3059: provisional findings
- 1.2.9: A property that seems output-redundant may change competition among other rules.
- 2.4.38: Do not infer that every textual separation controls inheritance; some divisions are stylistic in the commentary.
- 3.3.103: Ownership of a property and terminal position must bind to correct operands.
- 4.3.104: Direct-edge matching differs from transitive reachability; explicit nodes provide evidence for nontransitive scope.
- 5.3.105: Match intended relationship rather than surface base alone.
- 6.3.104: Shared result may come from distinct structural parses; preserve independently required compound-ending operations.
- 7.3.105: Same vowel does not imply same affix provenance; legacy technical names need explicit mapping.
- 8.4.14: Track origin and relation of prefix to root; physical proximity and surface n are insufficient.
R1–R4 unchanged; all implementation suspended.

## E3-3064
- 1.2.10: E=ik_before_terminal_consonant_run AND san AND jhal_initial — Match a terminal run of a class, not only a single code unit.
- 2.1.38: E=ablative AND listed_member AND attested_limited_domain — A bounded lexical domain is not a general quantitative or event-speed threshold.
- 3.4.99: E=ngit_lakara AND first_person AND final_s; modality=mandatory — A reused operation can change modality and domain without deleting unrelated internal tokens.
- 4.4.98: E=locative AND (expert OR fit); designation restriction held unresolved — Resolve semantic and relation domains before applying a rule-priority comparison.
- 5.4.104: E=tatpurusa AND brahman_final AND region_first AND regional_affiliation — One textual reference may bind multiple independently required semantic roles.
- 6.4.102: E=vedic AND listed_form AND hi AND inherited_marker; suppress competing hi deletion in documented context — A specific replacement may protect the target against an otherwise applicable deletion.
- 7.2.107: E=adas AND nominative_su; target stem final and affix separately; supplementary branch couples au prohibition with u replacement — Identical surface result does not license moving a replacement across operand boundaries; coupled effects need shared branch identity.
- 8.1.15: E=secret_denotation OR listed_usage_context; supplementary E=close_association AND publicly_known — A list can mix denotation and contextual roles; do not collapse them into one semantic type.

# E3-3069
1.2.11: E=B AND J AND ((L AND M) OR (S AND M)); role-specific M; under commentary premise J implies M for L, reduce to B AND J AND (L OR (S AND M)). Same surface qualifier binds differently to distinct operands; eliminate redundant tests only under a proven implication.
2.2.38: E=group_member AND karmadharaya; allowed orders={first,second} if E. A group designation may be encoded by plural; qualified optional ordering is not unrestricted permutation.
3.1.113: For mṛj in domain, allowed={kyap, alternative}; previous kyap-only state is not equivalent. Modality can change without creating a new underlying operation.
4.1.110: E=member AND local_restrictions AND ((NOT gotraDerived AND gotra) OR (gotraDerived AND yuvan AND nonfemale)). Preserve derivational state: a prior classification changes the next valid relation, not merely the next affix.
5.1.114: E=intended_ephemeral_lifetime; not E=(birth_time=destruction_time). A qualitative temporal relationship is not an exact numerical equality or arbitrary threshold.
6.1.111: E=(final=short ṛ) AND affix∈{ṅasi,ṅas} AND short a; F(ṛ,a)=short u, with both source roles retained. A merged result may have two source identities; exact duration constraints prevent overgeneralization.
7.3.106: E=āp_provenance AND vocative_singular; ā→e; then qualified su deletion. Changing the operand can alter which deletion rule is eligible; identical final output alone cannot justify choosing a different dependency.
8.2.15: Candidate=Vedic AND matup AND (i_or_ii_final OR r_final); attested distribution not deterministically resolved. A candidate generator is not a complete decision rule when explicit counterexamples and irregular usage remain.
100 finite comparisons, 14 differences; no grammar audit.

## E3-3074

7.2.108: identity rewrite is not equivalent to absence of rule when a competing rewrite exists. 6.2.103: semantic-class predicates and literal predicates can coexist in one disjunction. 8.3.15: pause is not a phoneme; local visibility is a separate unresolved condition. 5.2.104–105: additive place-conditioned branches do not imply exclusion of aṇ. 3.2.99: whole-expression designation, not component-only classification. All are provisional models.

## E3-3079
- 1.2.13: If qualified, branch set {kit, non-kit}; nasal loss in kit branch subject to downstream rule
- 2.4.39: Attested cases: (ghas,retain medial), (ghas,delete medial), (ad,not applicable); not a complete prediction function
- 3.3.104: E=feminine AND (ṣit OR (root_from_list AND sense_authorized)); target=root
- 4.3.105: E=Prokta AND AncientTeacher AND (Brāhmaṇa OR Kalpa); ancient is contextual input
- 5.3.106: E=Compound AND InnerResemblance AND DistinctOuterResemblance; no universal transitivity
- 6.3.105: E=Ku AND SlightDegree AND compound; select kā over kad in overlap
- 7.3.107: E=Vocative AND (MotherSynonym OR EndsInNadī) AND NOT qualified_exception; distribution incomplete
- 8.4.15: E=QualifiedStemProvenance AND PrefixTrigger AND TargetBelongsToStem AND AllowedInterveners

E3-3084: 8.1.16 scope supplies consumer-specific role (replacement locus versus component relationship); 1.2.14 terminates liṅ but preserves downstream middle condition; 7.2.109 terminates sau. 4.4.99 qualifies previous semantic-domain distinction through specific beneficial-sense exception. See detailed records; hypotheses only.

## E3-3089
5.1.115 typed comparison of two actions; 6.1.112 requires actual yaṇ event, not just lexical membership; 7.3.108 specific shortening can block generic strengthening; 8.2.16 augmentation is not automatically an exception to substitution. 80 synthetic comparisons, 7 differences, not grammatical error count.

## E3-3094
- 1.2.16: E=yam ∧ marriage ∧ sic ∧ middle; E implies kit alternatives {0,1} subject to other rules; Preserve modality by semantic sense, not merely root identity
- 2.3.39: E=relation ∧ listed_lexeme; local case set {6,7} if E; Semantic equivalence does not imply identical lexical eligibility
- 3.2.100: E=jan ∧ anu_prefix ∧ object_upapada ∧ past; Distinguish prefix from upapada and preserve eligibility after qualified deletion
- 4.2.100: K: nonhuman_animate → {aṇ,ṣphak}; inanimate → {aṇ}; B alternative allows ṣphak for inanimate; human/resident → vuñ; A negative lexical qualifier may denote a restricted complementary class, not unrestricted logical NOT; preserve competing interpretations
- 5.2.105: E=listed_base ∧ possession ∧ place; O=prior alternatives ∪ {lup,ilac}; target(lup) differs by commentary; Operation addition and choice of deletion target are distinct; preserve alternatives
- 6.2.104: E=direction_first ∧ student_head ∧ teacher_subordinate; accent(final(first)); Presence of relationship components is insufficient; their semantic roles and hierarchy matter
- 7.2.110: E=idam ∧ su_present ∧ feminine ∧ target_d; male overridden and neuter lacks effective affix; Derive residual eligibility by specific override and deletion prohibition; verify actual operation target
- 8.3.16: Within locative-plural context, eligible iff r has ru provenance; elsewhere 8.3.15 evaluated separately; Directional restriction: constrain source inside domain, not domain for all sources; distinguish technical symbol scope

## E3-3099 local research
1.2.17: Coupled effects; eliminate guard only with independently established reachability invariant
2.4.40: Separate abstract type membership from concrete occurrence; lexical authorization bounded by domain
3.3.105: Preserve distinct derivations even when outputs coincide; exception need not erase general alternative
4.3.106: Composite lexical key is not its constituent; specific rule can override different defaults by type
5.3.107: Same lexical base and affix do not imply same semantic relationship
6.3.106: Conflict resolution is contextual; later rule not automatically dominant
7.3.109: Shared transform with new trigger; register scoped supplementary alternatives
8.4.16: Provenance-aware matching; presence of surface substring is insufficient
No implementation authorization.


## E3-3104
1.2.18: distinguish designation and effects. 3.4.101: ordered correspondence. 6.4.104: instance-relative visibility even with same rule ID. 8.1.17: independent scope boundaries and directional conditions. 30 synthetic comparisons; 8 differences.

E3-3109 1.2.19: eligible = member AND nistha AND actual_it; Do not recompute or assume an optional augmentation: consume the actual selected branch

E3-3109 2.2.2: eligible = neuter_equal_half AND direct_part_whole AND single_whole; A cited surface form does not guarantee semantic gender; distinguish owner from direct whole

E3-3109 3.1.115: eligible = specified_root AND river_referent AND agent; branch-specific extra effect; Shared suffix may conceal different root-specific transformations and semantic roles

E3-3109 4.1.112: eligible = membership AND descendant; outcomes per member are explicit affix sets; Group-level declaration plus member-specific operation compatibility

E3-3109 5.1.116: eligible = resemblance AND (locative OR genitive); Same affix reused while changing relation and dropping earlier action restriction

E3-3109 6.1.113: eligible = left_short_a AND right_short_a AND ru_origin AND non_pluta_left AND non_pluta_right; ru visible specifically to consumer; Explicit dependency may authorize access to otherwise invisible transformation; visibility is not globally switched on

E3-3109 7.3.110: eligible = terminal_short_r AND (ngi OR sarvanamasthana); compare removing duration guard only in assumed reachable domain; Redundancy depends on domain; preserve competing commentary explanations

E3-3109 8.2.17: eligible = Vedic AND n_final AND gha_designation; Technical designation matching rather than literal घ sound

## E3-3114
- 1.2.20: E = mṛṣ AND forbearance AND niṣṭhā AND iṭ. Root identity does not establish semantic sense; Nyāsa treats explicit qualification as evidence of polysemy
- 2.3.2: E = nominal AND object-role AND NOT already-expressed; number determines suffix within group. Separate case designation from role and prior expression; Nyāsa distinguishes countable participant from action
- 3.2.101: A ⊆ candidate domain; authorization on observed tuples; unknown elsewhere. Observed exceptions to individual guards do not prove unrestricted Cartesian combination of exceptions
- 4.2.101: E_yat = listed AND śaiṣika AND NOT (temporal AND indeclinable) locally. Lexical membership does not settle competing semantic and grammatical classifications
- 5.2.106: E = tooth-base AND possession AND raised(teeth). Qualify the possessed operand, not the possessor or whole result
- 6.2.105: E = first-class AND vṛddhi-present AND producer-in-7.3.10-domain. Identical vowel grade can carry different operational provenance; scope label is meaningful
- 7.2.112: E = idam AND NOT k-containing AND nominal-āp-interval; target = id. Inherited type restricts interpretation of homonymous compact interval designation
- 8.3.17: E = ru AND qualified-predecessor AND aś AND saṃhitā; later inherited aś terminates before 8.3.23. A guard can be stated for downstream consumers; moving it changes its lifetime and may narrow an unrelated later rule

## E3-3119 — provisional findings
1.2.21 — Optionality may have a lexical-class domain not stated in the short rule; Mahābhāṣya explicitly excludes gudh.
2.4.41 — Distinguish pronunciation support from operational marker; dependent transformations vary by branch.
3.3.106 — Local functional equivalence need not imply global type identity. Nyāsa uses attested श्रद्धा and 1.4.28 as evidence.
4.3.107 — Same final absence can result from distinct deletions with distinct authorization and affix ownership.
5.3.108 — Group membership must be edition-qualified; shared affix can produce different surface realization.
6.3.107 — Multiple alternatives plus fallback must not be modeled as two independently combinable substitutions.
7.3.111 — Three independent classifications; marker-based matching differs from literal initial-sound matching.
8.4.17 — A finite lexical list can encode root class plus morphological stage; intervening material requires separate qualification.
No implementation authorization.

## E3-3124
48 synthetic comparisons: 40 agreements, 8 differences. Consumer-visible state determines redundancy (6.4.105); local effect and downstream declaration differ (1.2.22); alternative intermediate targets (7.2.113).


## E3-3129
1.2.23: Optional iff set & ktva & n_upadha & th_or_ph; broader 1.2.26 cannot automatically recover excluded branch — A redundant-looking restriction may block another authorization; compare all competing rules.
2.2.3: Eligible gives {part-first, genitive-first, phrase}; outside this guard evaluate other rules — Optionality can preserve another derivational route rather than just toggle one action.
3.1.116: E=specified_root & locus & nakshatra — A named exception requires both semantic role and denotation; synonymous outputs can still be distinct forms.
4.1.113: E=not_vrddha(word) & name(word,referent) & (river or human_woman) & descendant — Separate lexical form property, referent type and naming relation. नदी here ordinary river, not technical nadī.
5.1.117: E=accusative_relation & deserves & action — Inheritance can skip an intervening rule; nearest previous rule alone is insufficient.
6.1.114: E=ru_origin & preceding_short_a & next_in_hash — Retain selected guards while replacing another trigger; provenance matters.
7.3.112: E=nadi_technical & ngit_case_affix; insertion_owner=affix — An inherited predicate may change grammatical relationship and thus operation ownership.
8.2.18: Map r and vocalic ṛ separately when original root kṛp; do not use surface string alone — Component-level equivalence may require whole-character replacement; retain root origin.

## E3-3134
3.2.102 distinguishes prospective designation from circular instance-dependent lookup. 5.2.107 restricts sense even with possession. 6.2.106 requires compound classification and naming domain, then specific accent override. 7.2.114 uses the prescribing authority of the immediate affix. 8.3.18 distinguishes phoneme family from degree of articulatory effort; no quantitative phonetic threshold inferred. These are research hypotheses only; R1–R4 unchanged.


## E3-3139 (2026-12-14)
- 1.2.25: Distinguish attribution from operative condition; do not add a teacher-selection switch without independent evidence. Model: If root∈{tṛṣ,mṛṣ,kṛś} ∧ actual_iṭ ∧ ktvā, both effective kit statuses available locally
- 2.4.42: Distinguish actual surface ending from eligible original structural ending. Model: E=han ∧ ārdhadhātuka ∧ liṅ; replacement carries a-final identity; lopa does not imply all later predicates see a consonant-final original
- 3.3.107: Exceptions operate on specified rule relationships, not indiscriminately on every competing affix. Model: Q=feminine_domain ∧ (ṇi_final ∨ āsa ∨ kryādi_śranth); yuc local override; separately licensed cross-domain ṇyat survives
- 4.3.108: A local declaration may also support wider inference; separate direct rule operation from inferred cross-rule consequences. Model: E=Kalāpin ∧ taught_by; choose aṇ; independent student-affix deletion follows separate authority
- 5.3.109: Optionality has a specified fallback; scope of alternatives must be established from predecessor and commentary. Model: If E: alternatives={ṭhac,ṭhak}; do not infer ∅ as a third alternative
- 6.3.108: Reuse a prior alternative set only with its explicitly revised operand and domain; do not import the previous fallback uncritically. Model: If Vedic ∧ ku ∧ pathi_next: local alternatives={kavam,kā,ku}
- 7.3.113: A restored value may not restore the original authorization. Track origin of qualification, not just current length. Model: E=direct_qualified_āp ∧ ṅit_sup; merely recovering long ā through later lengthening does not suffice
- 8.4.18: Original-form constraints may reject transformed forms and admit newly changed surface forms; never infer original identity from current spelling. Model: E=residual ∧ prefix_trigger ∧ ni ∧ ¬initial_k_or_kh(upadeśa) ∧ ¬final_ṣ(upadeśa)

## E3-3144
- 1.2.26: Optionality can be implemented conceptually as positive reauthorization over an existing negative/default state, not necessarily a negative action. Model: E=ral_end ∧ iu_upadha ∧ consonant_initial ∧ actual_iṭ ∧ san_or_ktva; local choices {kit, nonkit}
- 2.1.42: Some declarations match denotation rather than spelling; exact source-specific meaning decides synonym expansion. Model: E=locative_nominal ∧ crow_denotation ∧ disparagement
- 3.4.103: A single declaration can attach distinct effects to distinct targets; effect ownership cannot be inferred from nearest noun. Model: E=liṅ ∧ parasmaipada_domain; effect vector={augment(yāsuṭ),accent(augment,udātta),ṅit(liṅ)} in Kāśikā account
- 4.4.102: Membership must be witness-qualified; no automatic union across recensions. Model: E=member(w,Kathādi_witness) ∧ tatra_sādhu; if E authorize ṭhak
- 5.4.108: Inherited grammatical relation can change; distinguish end-of-compound qualification from affix identity. Model: E=avyayībhāva ∧ ends_an; add ṭac
- 6.4.106: Distinguish affix provenance, local adjacency, and singleton versus compound operand; preserve independently sourced optionality. Model: E=affix_final_u ∧ ¬cluster_before_u ∧ following_hi; Vedic qualified alternatives {delete,retain}, ordinary {delete}
- 7.2.115: Merging nearby rules with same operation can lose target position and reachable branches. Model: E=vowel_final_aṅga ∧ (ñit∨ṇit); distinguish from penultimate a guard of 7.2.116
- 8.1.19: Do not equate token adjacency, direct semantic dependence and membership in a shared sentence. Model: E=vocative ∧ previous_pada ∧ non_pāda_initial ∧ same_sentence; direct pairwise semantic relation neither necessary nor sufficient in discussed family

## E3-3149
- 1.2.27: If single vowel, duration d∈{1,2,3}, label=ordered_labels[d]; otherwise unresolved/outside local domain. Exact, mutually exclusive classification of individual elements; do not apply aggregate length as element length
- 2.2.4: Output includes ordered pair (prāpta, object) and independently authorized reverse (object, prāpta). Alternative ordering and output feature inheritance are separate
- 3.1.117: R={(vipūya,muñja),(vinīya,kalka),(jitya,hali)}; 3 authorized pairs, not 9. Ordered semantic correspondence; lexical and referent constraints jointly determine operation
- 4.1.114: E=qualified_lineage_or_rishi ∧ descendant; later specific conflict resolved separately. Relational group eligibility can depend on lineage and lexical authority, not just spelling
- 5.1.118: E=Vedic ∧ prādi ∧ qualified verbal meaning with sādhana; output inflectable in examined cases. An omitted expression may leave a semantic role that controls downstream inflection
- 6.1.115: E=Vedic ∧ internal_same_ṛk_pāda ∧ final_e_or_o ∧ following_a ∧ ¬next_v_or_y; if E retain original. Explicit domain boundaries and negative context; an alternate text may change scope of suppression
- 7.3.114: E=pronoun∧āp_ending∧ṅit_sup; effect set {(affix,syāṭ),(stem_āp,shorten)}. Reused inherited condition can play two grammatical roles and own different effects
- 8.2.19: E1=original_prefix_r∧ay∧qualified local adjacency; E2=original_prefix_r∧ay_after_prefix; preserve branch disagreement. Condition attachment changes eligibility; consumer-relative visibility may block newly created match

# E3-3154
- 1.2.28: target restriction depends on prescription mode; genitive attachment is context-specific.
- 2.3.3: direct designation versus substitution may differ in inherited effects.
- 5.2.108: lexicalized meaning limits interchangeability of productive suffixes.
- 6.2.107: lexical operand inheritance must be tested against commentary.
- 7.2.116: output equality is weaker than operation-event equality.
- 8.3.20: modality is branch-specific; retain competing interpretations.

## E3-3159
- 2.4.43: preserving separate declarations preserves subsequent optionality scope.
- 6.3.109: open class does not imply unconstrained generation; learned usage is an independent authorization.
- 5.3.110: contextual appearance can suffice without intrinsic color.
- 7.3.115: local equivalence cannot settle broader gender coverage; preserve competing formulations.
- 8.4.19: segmentation affects proximity conditions; unresolved.

## E3-3164
- 1.2.30: Vowel(x) ∧ LowerWithinRegister(x); Negative-looking label is not necessarily Boolean complement
- 2.2.5: TimeMeasure(t) ∧ Measures(t,x) ∧ Compatible(t,x); Distinguish measurement relation from intrinsic quantity; retain multi-member structure
- 3.4.104: E=QualifiedLiṅ ∧ Blessing; E implies kit not ṅit; distinguish downstream effects; Equal effect on one consumer does not imply interchangeable designations
- 4.4.103: Member(w,G_witness) ∧ SuitableIn(x,w) → ṭhañ; Group membership and semantic relation independently required; expanded metadata requires validation
- 5.4.109: If A∧AnEnd∧FinalNeuter: {ṭac,none}; if A∧AnEnd∧¬FinalNeuter: {ṭac} (local overlap); A property of whole structure cannot replace property of its component
- 6.4.107: E=AffixU∧¬Cluster∧FollowingMV; if E choose keep or delete final u, retaining affix effects; Component deletion differs from whole-object deletion and retention of dependent effects
- 7.2.117: Target = min(vowel_positions); suppress competing target candidates within local domain; Conflict can span distinct positions, not only same memory location
- 8.1.20: Dual∧AllowedCase∧OvertCase∧PriorPada∧Noninitial∧QualifiedSentence → ordered map; Feature persistence is consumer-specific: retained semantic case does not always satisfy overt-marker condition
R1–R4 unchanged; implementation suspended.


## E3-3169
- 1.2.31: Vowel(x) ∧ CombinedAccentProperties(x); Separate property composition from entity composition
- 2.3.41: Select(D,P)={x∈D:P(x)}; reference group case ∈{6,7}; Explicit declaration can elaborate a relation without inventing a new operation
- 3.1.118: Root=grah ∧ Prefix∈{prati,api} ∧ Vedic → kyap; Textual layer and operational domain must be kept separate
- 4.1.115: MotherSense ∧ Prefix∈{Numeral,sam,bhadra} ∧ Descendant → final ṛ→u (+r); aṇ general; Do not repeat already authorized operation; bind new effect to its qualified authority
- 5.1.119: Meaning=BasisOfWordApplication(base) → {tva,tal}; Distinguish word-applicability property from arbitrary associated property
- 6.1.116: Vedic ∧ InternalFoot ∧ eṅ_before_a ∧ Listed → preserve regardless of vy; Exception changes one qualification without erasing inherited scope
- 7.3.116: LocSing ∧ Class∈{nadī,āp,nī} → ām; competing initial augments select qualified winner; Conflict can be defined by common insertion position even across substitution history
- 8.2.20: root∈G ∧ LicensedYaṅ(root,context) → r→l; A broad lexical domain can be narrowed by independently reachable input states

## E3-3174
- 1.2.32: For d in {1,2,3}: U=1/2; A=d−1/2. Fixed absolute subinterval in normalized mātrā units, not fraction of whole.
- 2.4.44: If H∧L∧M then {vadha,han}; if H∧L∧¬M then {vadha} (assuming preceding rule). Optionality changes local branch set, not general substitution authority.
- 3.2.104: Eligible → {atṛn, kta, ktavatu} subject to independent conditions. Affix payload does not exhaust marker effects; preserve independent alternatives.
- 4.2.104: Core local predicate: indeclinable ∧ enumerated ∧ śaiṣika; supplements modeled separately. Broad surface class can require explicit enumeration to avoid overgeneration.
- 5.2.109: Alternatives={va, ini, ṭhan, matup} in qualified local domain. Modality must represent complete authorized branch set.
- 6.2.108: If B∧Last∧Censure∧Context then first-member-final accent unless NañSu conflict. Different target owners can compete; do not treat a metadata list as resolved predicate.
- 7.2.118: Taddhita∧marker∈{ñ,ṇ,k} → vṛddhi(first vowel), subject to exceptions. Extend a trigger set without changing operation or operand scope.
- 8.3.21: P∧U_particle∧Pada → deletion; if direct particle identity alone used, downstream boundary declaration still matters in Bhāṣya account. A locally redundant boundary can be needed by later consumers; retain competing lexical interpretations.
27 finite comparisons, 21 equal, 6 different.

# E3-3179
1.2.33: If distant and addressing then utterance-level ekaśruti — Semantic action and scope override narrow technical homonym
2.1.43: Locative ∧ yat ∧ obligation — Technical class narrowed by usage; semantic extension of debt to obligation
3.3.109: Name ∧ qualified verbal domain → ṇvul — Inheritance selectively retains affix but replaces semantic guard
4.3.110: TaughtBy ∧ ((P,B)∨(S,N)) — Nonconsecutive inheritance, ordered pairing and contextual type extension
5.3.111: Base∈{pratna,pūrva,viśva,ima} ∧ resemblance ∧ Vedic — Finite lexical selector plus domain guard
6.3.110: If eligible then {ahna,ahan}; separately infer licensed part-compound domain — Later declaration can provide evidence of earlier constructibility; distinguish direct operation from jñāpaka
7.3.117: If short-i/u and nadī then ām else competing aut under its own guard — Apparently redundant specialization protects priority against later general rule
8.4.20: If qualified an-root final n then ṇ; compare prohibition with exception — Structural boundary is explicit qualification and exception to general prohibition
Synthetic models hold other conditions fixed. 1.2.33 contrasts narrow singular label and semantic address; 2.1.43 broad class versus yat restriction; 4.3.110 Cartesian vs ordered mapping; 7.3.117 simplified later-aut priority vs local nadī override. Non-short non-nadī outcome abstract; grammatical reachability unverified. Not complete derivations or performance tests.

# E3-3186
1.2.34: Ritual AND NOT (japa OR nyūṅkha OR sāman) — Contextual output transformation with three independent exclusions
2.2.6: Compound(x)=nañ+related nominal; denotation requires contextual analysis — Negation of a designation need not mean unrestricted complement or nonexistence
3.4.105: if origin=liṅ and affix=jha then substitute ran — Selective inheritance across intervening semantic rule
4.4.104: base∈{pathin,atithi,vasati,svapati} AND suitability — Separate exact lexical eligibility from broader productive affix
5.4.110: Avyayibhava AND finalLexeme∈{nadī,paurṇamāsī,āgrahāyaṇī} ⇒ {ṭac,absence} — Distinguish homonymous lexical token from technical class
6.4.108: if kṛ and affixU and next∈{m,v} then deletion only — Replace local modality; retain explicit dependencies and downstream effects
7.3.118: Partition eligible i/u stems by nadī, ghi, residual; residual→au — Residual classification can depend on both earlier and later declarations
7.3.119: ghi→(stem a, affix au); residual→(affix au only) — Preserve primary vs subordinate effect if combining declarations
7.3.120: ghi AND āṅ AND gender≠feminine ⇒ nā — Negative gender guard is not equivalent to masculine-only
8.1.21: if plural and eligible case and context then ordered mapping — One shared operation with separate input identity and number guards

## E3-3190 local mathematical refinement

5.1.120: qualified co-availability is set union of independently permitted outcomes, not default exception replacement. Preserve interval boundary and independent negation. 3.1.119: gender restriction is local to the external branch, not all four branches. 2.3.4: particle identity and semantic dependency both matter; mere proximity is insufficient. 8.2.21: व्यवस्थितविभाषा may be mandatory, prohibited, or optional according to meaning. Two visibility explanations are preserved. 6.1.117: a shared output need not imply a shared lexical route. These are hypotheses, not implementations or full derivations.

# E3-3194
## 1.2.36
V AND NOT S ⇒ {E,T}; alternative school maps mantra→{T}, brāhmaṇa→{E} in cited version

Restatement of modality can terminate associated inherited condition

## 2.4.45
root=इण् AND luṅ ⇒ {gā}; compare erroneous inherited middle/optional guard

A repeated condition can reset its linked scope and modality

## 3.2.105
V AND Past ⇒ Liṭ authorization; compare V AND Past AND Relation

Equal affix declarations can cover different input domains

## 4.2.105
Outcome family size: 2,2,3 by base (surface forms; not count of affix prescriptions)

Alternative cardinality depends on operand identity

## 5.2.110
Sandhi(i,a)=Sandhi(ī,a)=ya; retain both licensed preimages, not arbitrary inverse

Many-to-one normalization does not imply unique original operand

## 6.2.109
B AND N AND LexicalBandhu ⇒ FinalUdātta(first member)

Technical classification and literal word reference can coexist; metalinguistic gender not referent gender

## 7.3.118
D_R=D−(N∪G); preserve i/u declaration for downstream consumers

A locally unnecessary input alternative can carry essential downstream scope

## 8.3.22
QualifiedY AND consonant ⇒ delete; teacher axis no longer differentiates outcome

Convergence across alternative authorities; inheritance heuristics defeasible


# E3-3198
- 1.2.37: S ⇒ ¬E; S ∧ svarita ⇒ udātta. A prohibition and a positive effect can coexist with separate guards.
- 2.1.44: L ∧ Sup ∧ Name(x,y) ⇒ compound; Name(x) alone insufficient. Qualify the relationship/whole rather than component flags.
- 3.3.110: Qualified domain D: A(x)=G(x)∪{iñ,ṇvul}; question≺answer, textual compound order opposite. Declarative order is not temporal order; alternatives are not necessarily binary.
- 4.3.111: R={(Karmanda,Bhikṣu),(Kṛśāśva,Naṭa)}; matched pair ⇒ ini. Ordered correspondence, not Cartesian product.
- 5.3.112: PūgaMeaning(x) ∧ ¬LeaderBased(x) ⇒ ñya in own sense. An exclusion helps disambiguate exact identity versus semantic class; structural guard independent of membership.
- 6.3.111: QualifiedTrigger ∧ firstAṇ(v) ⇒ lengthen(v); not merely Deleted(r). Event provenance and current structural relation are independent; explicit position can expand scope.
- 7.3.119: Ghi ⇒ {au on ending, short-a on stem}; residual ⇒ {au only}. A value constraint can exclude otherwise eligible downstream changes.
- 8.4.21: Qualified pair ⇒ transform both; single-target model would leave second n. Explicit multivalent targeting can preserve local outcome without global change of visibility.

# E3-3202
1.2.38: S ∧ L ∧ svarita ⇒ anudātta; S ∧ ¬L ∧ svarita ⇒ prior udātta — Local exception can require an earlier separately derived attribute
2.2.7: Compare ¬Krt(x) with Quality(x); not equivalent in an abstract four-state domain — Semantic guard and morphological guard can differ in both directions
3.4.106: LiṅEnding(iṭ) ⇒ a; Augment(iṭ) does not trigger rule — Same written token may designate different structural roles; provenance is essential
4.4.105: StripAccent(yat_output)=StripAccent(ya_output); Accent(yat)≠Accent(ya) — Equality of unaccented strings does not establish rule equivalence
5.4.111: Avy(x) ∧ final(x)∈JHAY ⇒ {ṭac, no ṭac} locally — Compact class notation must be distinguished from literal symbols; inherited type converted to terminal qualifier
6.4.109: Kṛ ∧ affixU ∧ nextInitialY ∧ remainingScope ⇒ delete(u) — Extend trigger while retaining exact operand identity and mandatory modality
7.3.120: Visible(mu,num)=false; Visible(mu,nā)=true in cited context; gender∈{M,N} — Consumer-indexed visibility; identical intermediate state need not expose identical information
8.1.22: Singular ∧ case∈{4,6} ⇒ map(yuṣmad:te,asmad:me) — A separate later declaration limits the inferred domain of earlier rule


# E3-3206
- 1.2.39: eligible = after_svarita AND anudatta AND samhita; no universal statement about final treatment. Boundary predicate and relational precedence independent of token adjacency.
- 2.3.5: eligible = measure_domain AND conventional_full_coverage; recurring study on each appropriate day may qualify. Coverage semantics not mere existence or continuous activity at every instant.
- 3.1.120: A(kṛ)=A(vṛṣ)={kyap,ṇyat}; prior defaults distinct. A single optional rule can reconcile distinct initial defaults.
- 4.1.117: A={(vikarṇa,vātsya),(śuṅga,bhāradvāja),(chagala,ātreya)}; not Cartesian product. Relational type matching plus accepted textual branching.
- 5.1.121: block = negative_first AND tatpurusa AND NOT listed_exception AND later_special_affix. A prohibition targets an operation class, not all operations on the operand.
- 6.1.118: eligible = yajus AND following_a AND (listed_four OR (ambā_pair AND specified_sequence)). Quoted surface forms can be the operative units, with positional context.
- 7.4.1: Shorten then copy may differ from copy then shorten; order conditioned by stated conflict. Noncommuting transformations require qualified ordering.
- 8.2.22: eligible = pari AND literal_following in {gha,aṅka}; supplement adds yoga. Literal/technical sense disambiguation and supplementary domain extension.


# E3-3210 local mathematical findings
- 1.2.40: A derived attribute can serve as a later condition; lookahead is directional. Model: A(x)=anudātta(x) AND nextAccent(x) in {udātta,svarita}
- 2.4.46: Semantic sense can gate replacement of the same lexical root. Model: G(x)=iṇ(x) AND ṇic(x) AND NOT bodhana(x)
- 3.2.106: Repeat a type identifier to broaden authorization beyond the immediately preceding producer. Model: Eligible=Vedic AND liṭ; outcomes include {liṭ,kānac}; provenance not restricted to 3.2.105
- 4.2.106: Distinguish string termination from typed constituent position. Model: E=compound AND finalMember∈{tīra,rūpya} AND śeṣa; mapping={tīra:añ,rūpya:ña}
- 5.2.111: Equal visible suffixes do not establish interchangeability of affix identities. Model: E=possession AND ordered_pair(base,affix)
- 6.2.110: Optional operation can have a context-dependent fallback, not one fixed alternative. Model: E=B AND N AND U; if E, include first-final accent; alternative depends on body-part sense
- 7.4.2: A guarantee over atomic substitutions cannot automatically be lifted to composite substitutions. Model: B=caṅ AND ṇic AND (aglopin OR śās OR ṛdit); existing virtual obstruction covers only vowel-only case
- 8.3.23: Select operation target using structural ownership and positional boundary, not token identity alone. Model: E=final_m AND next∈hal; replace last segment only

# E3-3214 local models

- 1.2.41: Ap(x)=Affix(x) AND effective_phonemes(x)=1
- 2.1.45: E=Locative AND ProperPartOfDayOrNight AND Kta
- 3.3.111: A=general alternatives UNION {ṇvuc when eligible}; output comparison retains accent
- 4.3.112: E=InstrumentalRelation AND SameDirection; no Vedic guard
- 5.3.113: E=(VrataMeaning OR HasCphañProvenance) AND NonFeminine
- 6.3.112: E=Root in {sah,vah} AND Vowel in {a,ā} AND QualifiedḌhDeletion
- 7.4.3: For listed roots, local outcomes={shortened,retained}; marker conflicts separately adjudicated
- 8.4.22: E=HanN AND PrecedingShortA AND PrefixTrigger

## E3-3218 (2026-12-15)
- 1.2.42: K(c)=Tatpurusa(c) AND SameReferent(InternalMembers(c)). Qualify relationship ownership; external relations do not establish internal structure
- 2.2.8: E(x,y)=Genitive(x) AND Compatible(x,y) AND NOT ApplicableProhibition(x,y). Later prohibitions can evidence a prior eligible domain; distinguish inferred authorization from execution order
- 3.4.107: E=LiṅRelated(t) AND t∈{t,th}; Write(suṭ)=ending; Write(sīyuṭ)=liṅ-domain. Different targets can avoid direct conflict; disjoint targets alone do not prove global commutativity
- 4.4.106: E=Sabha(x) AND SuitableSense(x) AND Vedic(x). Context-sensitive exception without unnecessarily broadening lexical domain
- 5.4.112: If E then {ṭac, no ṭac}; provenance(teacher) not a guard in Kāśikā model. Distinguish attribution metadata from rule conditions; absence of independent label need not remove inherited modality
- 6.4.110: E=KṛUStem AND (PresentQualifiedSuffix OR ExplicitFormerHiCase); output short u. Explicit historical category can preserve local eligibility after deletion without general resurrection of deleted affixes
- 7.4.4: E ⇒ {Delete(upadhā), Replace(abhyāsa,ī)}; distinct targets. Joint declaration can require two distinct effects; retain deletion-sensitive predecessor information only for qualified consumer
- 8.1.23: E=Accusative AND Singular AND ContextOK; map(yusmad)=tvā; map(asmad)=mā. Ordered correspondence plus inherited guards; avoid Cartesian candidates
All abstractions local, not complete derivations or performance claims. R1–R4 remain frozen.

## E3-3222 (2026-12-15)
- 1.2.43: U(x,c)=NominativeDesignation(x,rule(c)) AND RelevantRelation(x,c). Rule-language case differs from object-language case; classification is relative to a construction
- 2.3.6: E=TimeOrDistance AND CompleteActionAssociation AND ResultAttained. Completion and successful result are independent conditions
- 3.1.121: E=RootYuj AND VehicleRelation; outcome yुग्य vs ordinary योग्य. Equivalent output routes need not cover the same input domain
- 4.1.118: A(Pīlā)= {aṇ,ḍhak}; global decline does not entail fallback. Distinguish optional application from explicit authorization of fallback
- 5.1.122: A(x)=ExistingQualified(x) UNION {imanic} when group and meaning hold. One common extension can preserve heterogeneous base-specific alternatives
- 6.1.119: E=Yajus AND EṅBeforeA AND (LeftAṅga OR RightAṅga). Disjunction of directional conditions is not a single-sided or symmetric blanket condition
- 7.4.5: E=TiṣṭhatiForm AND Ṇic AND Caṅ; replace upadhā with i. Form-sensitive matching and selective termination of inherited effect
- 8.2.23: E=Pada AND VisibleFinalCluster; delete last; priority(Ru,Deletion) differs from priority(Ru,Jas). Precedence is pair-specific; surface adjacency may arise from invisible cross-boundary operation
All models local. R1–R4 and implementation frozen.

## E3-3226
1.2.44 U44(x)=fixed_case(x); usable44(x,r)=U44(x) and r != prepose — Separate designation from the effects licensed through a particular designation route
2.4.47 E47=IN and SAN and not cognition; E48 inherits SAN not causative — Separate declarations can delimit downstream inheritance
3.2.107 Vedic set includes finite liṭ, kānac, kvasu; next rule receives kvasu only — Do not merge declarations when downstream scope differs
4.2.107 E=directional_first and not name and residual_meaning — A semantic class of constituents is not a literal prefix string
5.2.112 E=listed and qualified_possession; supplementary domain separately authorized — Distinguish enumerated base membership from context and attested extensions
6.2.111 H(i)=112<=i<=136; effect only if local guard true — Bound inherited declarations by exact endpoint and local eligibility
7.4.6 A(x)={i,ordinary} for qualified form — Optional substitution retains a distinct ordinary outcome
8.3.24 E24=nasal in {n,m} and not pada_final and jhal — Inherit selected operand but replace trigger and boundary
## E3-3230
- 1.2.45: P=M and not D and not A and not AE; separate nipāta route unresolved. Distinguish semantic whole and constituent, and classification from sufficiency for later effects.
- 2.1.46: E=token_tatra and locative_function and kta_partner. Distinguish actual morpheme from functional equivalence; preserve alternate explanations.
- 3.3.112: E=curse and negative_upapada; mandatory local affix. Conjunctive guard plus explicit termination of optionality.
- 4.3.113: A_new=A_previous union {tasi} if same_direction; separate avyaya classification. Affix authorization and resulting classification are separate; addition preserves earlier alternatives.
- 5.3.114: E=armed and group and region and not BrahminSubclass and not literalRajanya. Heterogeneous matching modes within one exclusion; infer scope from otherwise purposeless marker.
- 6.3.113: if Vedic qualified: suppress O; retain lengthening; otherwise ordinary O route. Override a single effect, not all effects of an earlier transformation chain.
- 7.4.7: choice retain_short_r or ordinary substitution; retained short output may encode suppression. Identity on representation can be nonidentity on authorized operation set.
- 8.4.23: if qualified and next in {v,m}: {n,ṇ}; default earlier mandatory domain remains distinct. Explicit local modality can be evidence about surrounding declaration scope.


## E3-3234 — provisional mathematical distinctions
- 1.2.46: Within the local meaningful aggregate domain, classify compounds but not arbitrary sentences; affix-derived forms have separate routes. The scope of a restriction is not the complement of a single class over all objects.
- 2.2.9: Restore = genitive AND listed partner AND qualified blocked context; supplementary routes separate. A targeted restoration changes eligibility without deleting the general prohibition.
- 3.4.108: If LiṅOrigin AND Jhi, substitute jus; otherwise rule does not authorize. An affix replacement is guarded by origin, not just its visible text; full derivation order remains a separate proof.
- 4.4.107: Eligible = LocativeSupport AND SameTeacherSense AND ResidentMeaning. Repetition of a locative expression can select a precise sense rather than redundantly restating the case.
- 5.4.113: Eligible = Bahuvrihi AND FinalMember∈{sakthi,akṣi} AND Svanga. Retain affix marker effect on accent.. An apparently equivalent suffix cannot be substituted when it changes downstream accent or feminine suffix selection.
- 6.4.111: Delete = EligibleOrigin AND ShortA AND Sarvadhatuka AND K_or_Ng. Deletion must address the exact duration and derivational origin; visibility defaults require exceptions backed by evidence.
- 7.4.8: If inherited guard: Vedic -> {ṛ}; otherwise {ṛ, ordinary authorized result}. A mandatory subdomain is evidence for optionality outside it, under the documented interpretive argument.
- 8.1.24: Block = PriorEligible AND ListedParticle AND DirectRelation. Do not infer edge-local restrictions from mere transitive connectivity; a separate rule may explicitly use an indirect relationship.

## E3-3238
- 1.2.47: E=N∧Stem∧FinalVowel; derived boundary equivalence alone insufficient. Target identity matters even when a merged replacement spans a boundary.
- 2.3.7: E=TimeOrDistance∧BetweenDistinctRoles; A={7,5}. One entity can instantiate two role occurrences; equal list sizes do not imply ordered correspondence.
- 3.1.122: A={(ṇyat,vṛddhi),(ṇyat,no-vṛddhi)}; compare output and consumer equivalence. Preserve derivational identity while selectively changing a property; test future consumers.
- 4.1.119: A={ḍhak,aṇ,iñ} in qualified context. Preserve independently licensed third alternative instead of a binary choice.
- 5.1.123: E=(ColorQuality∨Listed)∧Bhāva; A includes {ṣyañ,imanic,tva,tal}. Different eligibility mechanisms and downstream declaration effects; witness-specific membership.
- 6.1.120: E=Yajus∧e/o∧ShortA∧Anudātta∧Next∈{k,kh,g,gh,ṅ,dh}. Preserve next-next sound and accent simultaneously; phonemic identity alone insufficient.
- 7.4.9: For eligible input: digi on liṭ; suppress duplicate-on-liṭ; retain independently eligible vowel-triggered yaṇ. A restriction on operations sharing one trigger does not disable other independently triggered operations.
- 8.2.24: If cluster∧finalPada∧prevR: Delete iff finalS; otherwise general rules considered separately. A declaration may narrow the authorization set without adding a new transformation.

8.2.24 — Nyāsa (SD line 24) explicitly rejects the reverse restriction “रादेव सस्य”. Evidence: पुमान्, where cluster-final s deletion occurs without preceding r. Thus restricting the deletion after r to s is not equivalent to restricting deletion of s to after r. The finite model already encodes this directional implication; no general deletion authorization inferred beyond the assumed baseline. Historical rule references in commentary require further mapping.

## E3-3242 — local models

- 1.2.48: E=U∧(GoLexeme∨FeminineAffixFinal)∧¬IyasException — One rule uses exact lexical identity and affix-origin identity, not merely feminine gender. [provisional]
- 2.4.48: E=RootIṅ∧San; substitution does not entail deletion of all source properties — Preserve only selected inherited conditions and the source properties required by downstream operations. [provisional]
- 3.2.108: SpecialLiṭ=Qualified∧ChooseKvasu; ordinaryLiṭ=IndependentPerfectGuard — Inferred prerequisites must remain conditional on the branch that provides their evidence. [provisional]
- 4.2.108: E=DirectionFirst∧MadraTerritory∧ResidualMeaning; VṛddhiTarget=First (qualified) — Lexical identity plus intended sense selects both an affix and a downstream target location. [provisional]
- 5.2.113: E=(Danta∨Śikhā)∧Possession∧Name; distinct from place/4.2.89 — Identical lexical base and affix can be licensed through different semantic routes; preserve each route. [provisional]
- 6.2.112: E=Bahu∧EarFinal∧(Color∨IdentificationMark) — Redundant-looking color category is evidence that the adjacent mark category is narrower than its broad dictionary meaning. [provisional]
- 7.4.10: Local base G=ṚFinal∧PreRedupCluster∧Liṭ; if qualified vṛddhi, choose vṛddhi; special कृ branch separate — Read the relevant structural state before reduplication; local priority and supplement may differ by consumer. [provisional]
- 8.3.25: E=Sam∧Rāj∧Kvip; choose m if E else independently applicable baseline — Identity transformation can change authorization; explicit form also supports a subsequent rule. [provisional]

No engine, bit storage, CRUD, Mahāchakra, Java benchmarks or R1–R4 changes.

## E3-3246 — local mathematical models

- 1.2.49: L=TypedTaddhitaLuk∧FeminineAffix∧Subordinate; JointEffectRetained depends on paired authorization — An absence event can condition another deletion without being a visible following operand; distinguish types of deletion and dependent effects. [provisional]
- 2.1.47: E=Locative∧KtaFinal∧Censure; retention is separate — Identical syntactic forms can have different eligibility based on intended pragmatic meaning; compounding and suffix erasure are separable. [provisional]
- 3.3.113: E=RegularAffixRole∨AttestedExtension; unattested extension unresolved, not automatically true — Exceptional extension is not unrestricted Cartesian expansion; distinguish unknown authorization from prohibited. [provisional]
- 4.3.114: A={yat,tasi} if Uras∧SameDirection; else no local addition — Explicit conjunction retains a previously authorized operation while specializing the default. [provisional]
- 5.3.115: E=ExactVṛka∧GroupMeaning; metadata=(ṭ,ṇ) — Same written lexeme can designate distinct semantic entities; technical marker effects remain distinct. [provisional]
- 6.3.114: Local consumer eligible = LocalGuard∧Saṃhitā; in compound contexts saṃhitā may already follow independently — A context declaration can be redundant in one subdomain yet essential in another; do not eliminate it globally. [provisional]
- 7.4.11: if QualifiedLiṭ∧VṛddhiDomain then Vṛddhi else if QualifiedLiṭ then Guṇa; baseline elsewhere — Specific authorization can repair both noneligibility and active prohibition; a separate higher-priority rule still wins. [provisional]
- 8.4.24: E=Antar∧Han∧ShortAPrecedingN∧NonPlace; separate lexical nipātana branch — Semantic role can selectively disable a transformation despite identical lexical components. [provisional]

No bit-storage, CRUD, Mahāchakra integration, Java benchmarking or R1–R4 changes.


## E3-3250 mathematical research
- 1.2.50: Luk ∧ (Goṇī ∨ QualifiedSūcī). A local declaration may be split only within an evidenced domain; exact duration matters.
- 2.2.10: Block = Genitive ∧ Selection. Do not infer permission merely from case identity; separate supplementary restrictions.
- 3.4.109: Jhi ∧ Ṅit ∧ (AfterSic ∨ AfterAbhyasta ∨ AfterQualifiedVid). Preserve disjunctive producers and shared qualification; homonymous roots not interchangeable.
- 4.4.108: Guard ⇒ {yat, Accent(o)=udātta}. A single authorization can specify both output structure and independent attributes.
- 5.4.114: B ∧ FinalAṅguli ∧ WoodImplement ⇒ Ṣac. Distinguish material, structural relation and measurement from literal ending.
- 6.4.112: (Śnā ∨ Abhyasta) ∧ FinalĀ ∧ Sārvadhātuka ∧ KitOrṄit. Classification alone cannot authorize deletion; exact target and independently required marker must survive.
- 7.4.12: Outcomes = {Shortṛ-route, Guṇa-route}; compare entire consumer domain. Equivalence on selected outputs is insufficient to remove a rule; test downstream consumers.
- 8.1.25: Block = Cognition ∧ (Direct ∨ QualifiedIndirect). Relation depth is rule-specific, not a global graph traversal policy.
No engine or benchmarks; R1–R4 unchanged.

## E3-3254 — provisional refinements

- 1.2.51: Transfer only explicitly licensed attributes, not the complete source identity. Model: Project(source,{gender,number}) onto derivative only if Lup; preserve derived denotation.
- 2.3.8: Classify the relational operator before selecting the case; do not rely on surface token alone. Model: Acc = Karmapravacanīya(p,context) ∧ Associated(n,p) ∧ local scope; specific exceptions separate.
- 3.1.123: A listed exception may be a bundle of coordinated changes; preserve form-specific guards. Model: For each form f, require Vedic ∧ LocalGuard(f), then authorize named effect set E_f.
- 4.1.120: Semantic femininity does not establish a technical morphological origin. Model: Ḍhak = FeminineSuffixFinal ∧ Descendant ∧ ¬SpecificException.
- 5.1.124: Open-pattern classification cannot be reduced to closed exact-list membership or unconditional inclusion. Model: E = (QualityWord ∨ ListedMember ∨ EvidencedPatternMember) ∧ (Bhāva ∨ Action).
- 6.1.121: Preserve inherited conditions selectively, including calculated accent; exact word can replace broader trigger. Model: E = Yajus ∧ EṅBefore ∧ Avapathāḥ ∧ InitialA ∧ Anudātta.
- 7.4.13: Identical terminal marker symbols may denote different spans; later exceptions can reveal prior scope. Model: E = FirstAṇVowel ∧ KaAffixFamily ∧ ¬QualifiedException; map to short counterpart.
- 8.2.25: Distinguish phoneme adjacency from morphological affix boundary; retain competing interpretations. Model: Local comparison: common boundary guard; verse-vārttika adds SicOrigin; Bhāṣya interpretation permits broader relevant S. Separate later seṭ and Vedic conditions.
R1–R4 unchanged; implementation gate closed.

## E3-3258
- 1.2.52: Transfer(q)=Lup∧directQualifier∧¬classPredicate∧¬humanLup (local, latter supplementary). — Stop inheritance at the specific semantic boundary, not simply at a token type.
- 2.4.49: Root=इङ्∧Liṭ ⇒ (गाङ्, marker=ङ्); function equivalence ≠ lexical identity. — Distinguish inherited behavior from literal identity; use trigger specificity for sequencing.
- 3.2.110: GeneralPast(x) and no applicable specialized restriction, with separate attested exception. — A general classification and narrower context conditions must remain distinguishable.
- 4.2.109: NorthernVillage∧vowelCount>2∧FinalUdātta∧Śaiṣika ⇒ añ (local). — Retain independent semantic, count and accent guards; do not inherit expired direction qualifier.
- 5.2.114: Output(form)=base-specific effect set; optional analysis variants retained. — Enumerated outputs can share a semantic domain while requiring heterogeneous operations; distinguish illustration from constraint.
- 6.2.113: B∧K∧(Name∨Simile) ⇒ Accent(initial(finalMember),udātta). — Share operation across alternative guards without collapsing semantic routes.
- 7.4.14: Block13=Kap; Shorten48=QualifiedFeminineFinalCompound; kap-containing completed compound fails latter. — Targeted prohibition and independent ineligibility are distinct explanations for absent work.
- 8.3.26: FinalM∧NextH∧NextNextM ⇒ {m,anusvāra}; supplement maps following y/v/l to nasalized matching segment or anusvāra. — Directional multi-symbol guards prevent reverse-pattern overmatching.

## E3-3262
1.2.53 — If known conventional features L, use L; equality to source features is not logically necessary; Avoid recalculating independently established lexical properties; do not erase 1.2.51–52 from corpus
2.1.48 — E=ListedWhole∧Reproach; accent consumer uses group inclusion separately; Locally redundant declaration may supply nonredundant downstream classification
3.3.114 — KtaEligible=Neuter∧Bhava∧(Intransitive∨ObjectNotIntended); lyut is a separate route; Reassert a general operation when a more specific competitor would displace it
4.3.115 — E=InstrumentalRelation∧FirstDiscoveryWithoutInstruction; affix=applicable base rule; Semantic authorization can be independent of operation selection
5.3.116 — E=Collective∧(Dāmanyādi∨Trigartaṣaṣṭha); plural deletion requires separate 2.4.62 guards; Alternative producer sets share operation; later number context controls affix realization
6.3.115 — E=KarṇaFinal∧OwnershipMark∧Saṃhitā∧¬Excluded; Semantic class plus explicit exclusions; keep length and accent independently controlled
7.4.15 — Kap∧Āp → {Short,Long}; Kap∧¬Āp → prior prohibition; Optional exception to a prohibition; independent optional kap selection creates separate branch
8.4.25 — E=Antar∧Ayana∧¬Place; general 8.4.29 route must respect local restriction; A redundant positive prescription can encode a narrower exclusion and terminate inherited scope

## E3-3266
- 1.2.54: If name conventional and relation not evident, proposed generate/delete route not necessary in this argument — Avoid constructing a transient representation only to delete it when independently licensed; preserve exceptions
- 2.2.11: GenitiveRoute AND listedPartner AND NOT specificException => block; adjective route independent — Separate prohibition by derivational route and preserve ordering effects
- 3.4.110: Jus under sic route iff Jhi AND prior guards AND (sic audible OR (sic deleted AND ā-final)) — Separate physical and derivational adjacency; restrict only intended subclass
- 4.4.109: Same semantic relation; branch s-substitution => ya and affix accent, else yat with prior special accent — Keep shared semantic meaning but distinct output accent and affix identity
- 5.4.115: Bahuvrihi AND final=murdhan AND preceding in {dvi,tri} — Small exact lexical set rather than generic numerical test
- 6.4.113: Guard AND consonant-initial AND NOT ghu => ī; otherwise this rule does not authorize ī — Guard the exceptional replacement rather than globally replacing deletion
- 7.4.16: aṅ AND (ṛ-final OR dṛś) => guṇa of relevant ik — Use typed operation to constrain operand, not an untyped literal replacement
- 8.1.26: Local optionality iff prior-word-exists AND predecessor-nominative AND other guards; discourse extensions separate — Represent discourse state and positional conditions independently

## E3-3270
- 1.2.55: H: U implies R. Observed U and not R falsifies H for that usage. — Use a genuine counterexample to reject a necessary dependency; no universal lexical-independence claim
- 2.3.9: K and ((Excess and Baseline) or (Ownership and SelectedRole)) => locative — A directional comparison and a reciprocal ownership relation can share a case operation without sharing argument selection
- 3.1.124: Kṛtya and Root and (RFinal or HalFinal) => ṇyat candidate — Interpret case morphology by the relation it supplies, not its literal tag; union of terminal classes
- 4.1.121: Descendant and FeminineAffixFinal and vowelCount=2 => specific ḍhak candidate — A repeated declaration can matter only in the overlap with a more specific competitor
- 5.1.125: Qualified => {yat, delete(n+a)}; alternate division separately {ṣyañ} — A compound deletion unit may differ from sequential single-character deletions under visibility rules
- 6.1.122: Go and EṅFinal and PadaFinal and ShortA and Saṃhitā => {preserve, ordinary}; register not restrictive — Broaden one context dimension without dropping independent structural conditions
- 7.4.17: AsThrow and Aṅ => Append(th); aṅ producer domains evaluated separately — Represent payload and placement metadata separately; do not mistake pronunciation aid for payload
- 8.2.26: SicS and JhalLeft and JhalRight => delete; earlier consumer reads appropriate prior view — A deletion can be visible to later consumers but invisible to earlier rules; class membership alone not enough
88 synthetic comparisons; 75 agree, 13 differ. No actual derivations executed.

## E3-3274
- 1.2.56: A universal fixed head-selector H is refuted by an attested exocentric or other semantic pattern; usage determines the referent.
- 2.4.50: If root=iṅ and lakāra in {luṅ,lṛṅ}, alternatives={gāṅ,iṅ}; downstream functions depend on chosen branch.
- 3.2.111: For nonempty past time-set T, local guard T∩Today=∅; not T⊄Today. Supplementary guard distinct.
- 4.2.110: EligibleLocal = semantic_guard AND (last_constituent=prastha OR listed OR penultimate=k); explicit listing may alter competition even if another predicate already true.
- 5.2.115: If short-a and possessive, candidates include {ini,ṭhan,matup}; retain qualified attestation predicate for exceptional contexts.
- 6.2.114: E=B∧(Name∨Comparison)∧member∈{kaṇṭha,pṛṣṭha,grīvā,jaṅghā}; target=first syllable of member, not of compound.
- 7.4.18: If root=śvi and aṅ: final i→a; evaluate other rules at their required state, not indiscriminately on new form.
- 8.3.27: When qualified m,h,n sequence, outputs={n,anusvāra} at target; not an unordered membership test.
Synthetic comparisons only.


## E3-3278 — local models (not performance evidence)
- 1.2.57: If independent evidence E establishes a meaning, the particular explanatory prescription need not generate it; not a proof all rules are dispensable. Reuse a justified reason across domains without conflating the domains.
- 2.1.49: E=Coreference ∧ DistinctGround ∧ (EarlierTimeRelation ∨ ListedLexeme). Use heterogeneous matchers within one operation; co-reference is not synonymy.
- 3.3.115: Local alternatives {kta,lyuṭ}; outgoing inherited affix set {lyuṭ}. Separate current alternatives from exported dependencies; rule segmentation may be semantically necessary.
- 4.3.116: E=InstrumentalRelation ∧ Produced ∧ TextualWork. Different provenance relations can have the same object type but different authorization.
- 5.3.117: If collective, output set contains aṇ for group P and añ for group Y independently; ambiguity not decided. Keep group-to-operation association and affix metadata rather than flattening both classes.
- 6.3.116: E=ListedRoot ∧ FinalConstituent ∧ KvipOrigin ∧ Samhita. Share one transformation across root classes but check invisible affix provenance.
- 7.4.19: Given last-vowel index i in stem S, insert p at i+1. Distinguish insertion relative to a typed position from append-to-end.
- 8.4.26: A=Vedic ∧ RBoundary ∧ ActualSeparation; B=Vedic ∧ RBoundary ∧ EligibleSeparation ∧ Samhita (other guards assumed). Do not silently collapse actual event and eligibility for that event.

## E3-3282
- 1.2.58: If class use and unity and no explicit numeral, output number set={singular,plural}; otherwise no local extension — Separate semantic cardinality from grammatical output number; propagate the selected grammatical property to qualifiers
- 2.2.12: Block=genitive AND kta AND meaning in {mati,buddhi,pūjā} — Recognize representative enumeration (upalakṣaṇa) rather than literal-only matching
- 3.4.111: Jus111 = ā_final AND jhi AND native_laṅ AND śākaṭāyana; behavioral similarity alone insufficient — Retain provenance when selecting rules; behavior inheritance is not identity inheritance
- 4.4.110: Default yat if Vedic AND locative AND bhava; add attested alternatives only with evidence — Keep default selection distinct from attestation-backed exceptions; independent scope lifetimes
- 5.4.116: Ap = bahuvrīhi AND (pramāṇī_final OR (feminine_ordinal_final AND principal_ordinal)); supplemental extension separately — Use constituent-to-aggregate relation instead of mere ordinal suffix recognition
- 6.4.114: i = daridrā AND hal AND k_or_ṅ AND sārvadhātuka; supplementary model: choose affix based on post-deletion ā-status only in authorized branch — Evaluate consumers against the required stage; deleting after selection cannot in general reproduce early deletion
- 7.4.20: vac=[v,a,c]; insert after last vowel -> [v,a,u,c]; a+u -> o (separate rule) — Reuse a placement operation with a different payload; separate insertion from fusion
- 8.1.27: G=listed AND (contempt OR repetition); local accent=G AND follows_tiṅ AND scope; downstream consumers use G not listed alone — Bind semantic qualification to classification rather than reconstructing it in every consumer
Executed 115 local countermodels, 103 agreements, 12 differences; deterministic repeat, not linguistic accuracy.

## E3-3286 — provisional local models

- 1.2.59: If asmad and n in {1,2}, allow {n,3+} subject to supplementary qualification; inverse of plural is multivalued. Retain semantic cardinality separately from grammatical number; context disambiguates inverse

- 2.3.10: E = KPV_relation AND ((apa or pari) AND exclusion OR āṅ AND limit). Sense-sensitive dispatch; same lexical token can select different operation

- 3.1.125: E = u_class_final AND necessity_meaning; explicit word not a guard. Separate semantic conditions from their overt representation; independently license compound and accent

- 4.1.122: E = descendant AND vowel_count==2 AND i_final AND NOT iñ_final. Retain technical provenance and exact count after shared phonological match

- 5.1.126: Base E = sakhi AND (bhāva OR karman); extension for dūta/vaṇij separately evidenced. Evidence-layered extensions; absence in one commentary is not universal rejection

- 6.1.123: E = go AND padānta AND vowel_next AND saṃhitā; allowed branches depend on lexical usage; accent determined separately. Noncontiguous scope inheritance and independently constrained optionality; not a global toggle

- 7.4.21: E = root_identity Śīṅ AND sārvadhātuka; special necessity if blocked by kit/ṅit; ordinary route independent. Operation name constrains operand and precise identity; separate eligibility from incremental contribution

- 8.2.27: E = sic_s AND immediately_after_short_aṅga AND next_jhal; short iṭ not aṅga. Match structural ownership of neighboring symbol rather than surface adjacency alone

## E3-3290
1.2.60: Pair AND name AND (nakṣatra OR qualified stellar reference) => {dual,plural} — Separate referent, contextual classification and surface number
2.4.51: iṅ AND next(root)=ṇic AND next(ṇic)∈{san,caṅ} => {gāṅ,retain} — Bind each relation to its proper operand, not a flat set of flags
3.2.112: Past AND nonToday AND recollectionExpression => lṛṭ (subject to next rules) — Separate semantic time from selected encoding; allow semantic synonyms
4.2.111: KaṇvaGroup AND priorGotraAffix AND residualRelation => aṇ — Attach predicate to the correct derivational event, not current semantics
5.2.116: Possession AND group => {matup} ∪ selected additional subgroup affixes — Represent shared candidate operation set with per-subgroup admissibility
6.2.115: Bahuvrīhi AND finalŚṛṅga AND (stage OR name OR comparison) => finalMemberInitialUdātta — Reuse accent operation with explicit semantic and structural guards
7.4.22: RootŚīṅ AND yInitial AND (k OR ṅ marker) => ay substitution — Typed conditions and dependency-sensitive order, not unconditional substitution
8.3.28: If eligible, branch into no insertion or paired augment with owner=precedingPada — Store placement ownership separately from surface sequence

## E3-3294
- 1.2.61: Vedic ∧ pair ∧ named nakṣatra => {singular, dual} — Cardinality and representation are independent
- 2.1.50: (direction OR number) ∧ coreference ∧ conventional_name — Do not infer conventional naming from literal component meaning
- 3.3.116: Lyuṭ remains baseline; obligatory_compound := object ∧ contact ∧ action_agent ∧ bodily ∧ pleasure — Same affix output may carry an additional structural obligation
- 4.3.117: production ∧ conventional_name; not necessarily textual_work — Terminate inherited restriction while preserving relationship
- 5.3.118: listed_root ∧ prior_aṇ ∧ prior_gotra => yañ — A suffix identity is not sufficient without the semantic origin of that suffix
- 6.3.117: name ∧ connected ∧ ((kotara_group ∧ vana) OR (kimshuluka_group ∧ giri)) — Ordered correspondence rather than Cartesian product
- 7.4.23: prefix ∧ ūh ∧ y_initial ∧ marked ∧ aṇ => shorten; export hrasva to 7.4.24 — A typed operation name may be required by a downstream rule even if a literal result seems equivalent
- 8.4.27: Vedic ∧ pronoun_nas ∧ (root_trigger OR literal_uru OR literal_ṣu) => ṇ — A shared symbol may be contextually disambiguated; explicit inheritance boundary matters

## E3-3298
- 1.2.62: vedic ∧ named_pair => {singular, dual}. Preserve referent while permitting multiple encodings.
- 2.2.13: block := genitive ∧ kta ∧ locus_role. Use semantic role of a derivational element, not its suffix alone.
- 3.4.112: if dviṣ ∧ laṅ ∧ jhi: selected authority determines jus vs baseline. Parameterize competing attested rule interpretations rather than collapsing them.
- 4.4.111: vedic ∧ located_in ∧ base∈{pāthas,nadī} => ḍyaṇ. Specific operation override requires exact base and context.
- 5.4.117: bahuvrīhi ∧ final=loman ∧ first∈{antar,bahis} => ap. Match structural compound type and paired constituent before applying shared operation.
- 6.4.115: bhī ∧ consonant ∧ marked ∧ sārvadhātuka => {i,ī}; other rules outside this local model. Nonconsecutive inheritance plus proof obligation before removing apparently redundant guards.
- 7.4.24: if qualified: short(long(i))=i locally; subsequent sandhi can alter surface. Cancellation of inverse transforms requires proving no observer and no different domain.
- 8.1.28: surface := target_tiṅ ∧ predecessor_non_tiṅ ∧ not_pāda_initial; alternative Bhāṣya argument uses same-sentence restriction, not adopted. Guard elimination depends on definition of sentence and principal vs subordinate roles.

## E3-3302
- 1.2.63: if named_pair_of_groups and dvandva and plural: dual; otherwise no change. A mandatory substitution can have a narrow domain and reveal another authorized branch.
- 2.3.11: E(x)=exists y: relation(prati,y) and original_of(y,x). Compose typed semantic relationships, not unrestricted transitive closure.
- 3.1.126: ListedRoot ∧ QualifiedPrefix ∧ Kṛtya => ṇyat. Explicit list plus separately evidenced extension, not arbitrary open matching.
- 4.1.123: E=descendant ∧ group_evidence ∧ subtype_guard. Extensible class requires evidence and member-specific constraints.
- 5.1.127: {kapi,jñāti} × {bhāva,karman} => ḍhak. Do not assume ordered pairing from equal list sizes.
- 6.1.124: Indra context => {avaṅ}; otherwise earlier rule. Check whether mandatory exception is already encoded by qualified optionality.
- 7.4.25: E=vowel_final ∧ y_initial ∧ marked ∧ ¬kṛt ∧ ¬sārvadhātuka. A guard can protect competing operation even if an intermediate state would fail local test.
- 8.2.28: visible_to_coalescence = deletion ∧ specific_exception; general earlier visibility unchanged. Selective visibility exception avoids global rollback of visibility rules.

## E3-3306 (same iteration)
- 1.2.64: Eligible = same_form AND compatible_case_domain AND coordination; result=(one representative, original referents/number) — Compression of form is not deduplication of meanings or referents
- 2.4.52: Replace iff as AND ārdhadhātuka AND NOT auxiliary_exception — A broad rewrite must respect an independently established special role
- 3.2.113: In local nondependent domain: lṛṭ iff recollection AND NOT yad — A prohibition removes one authorization and permits the default route, not all processing
- 4.2.112: Local candidate = ends_iñ AND gotra_origin AND residual; suppress where 4.2.113 applies — Affix identity alone cannot encode the origin needed for a later decision
- 5.2.117: Allowed = baseline ∪ {ilac,ini,ṭhan,matup} iff possessive AND (listed OR (body_part AND enlarged)) — Extensible group condition is not unrestricted membership; union alternatives without forcing all to execute
- 6.2.116: Accent target = first(final constituent) if nañ AND bahuvrīhi AND listed — Shared accent operation does not erase lexical history or constituent boundary
- 7.4.26: Local candidate = vowel_final AND cvi; actual output subject to special rules — Reuse typed lengthening operation with a new context, not all previous guards
- 8.3.29: if qualified and chosen: attach dh to following s; cartva→t; boundary-sensitive later retroflexion differs — Same visible insertion can require opposite ownership compared with 8.3.28
R1–R4 and implementation gate unchanged. No benchmark.

## E3-3310
- 1.2.65: E=gotra AND yuvan AND same_base AND only_suffix_difference — Compress by qualified equivalence, not literal equality or loss of extra distinguishing attributes
- 2.1.51: E=coreference AND ((direction OR numeral) AND (purpose OR following) OR numeral AND aggregate) — Anticipated structural roles can break apparent circular dependency; merging routes requires all downstream effects
- 3.3.117: E=root AND role IN {instrument,locus} — A rule can refer to forms already established in language rather than generate its own definitions
- 4.3.118: E=group_member AND made_by AND name — Multiple inherited qualifications can be factored but retain separate evidence
- 5.3.119: Tag=origin in 5.3.112–118; luk=Tag AND plural AND same_affix_causes_plural AND nonfeminine — Classify by authorizing event, not symbol alone; avoid unconditional deletion
- 6.3.118: E=valac_origin AND eligible_vowel AND NOT excluded; naming guard unresolved — Same string can denote independent lexical member or technical affix; use provenance
- 7.4.27: E=short_r AND ((y AND NOT krit AND NOT sarva) OR cvi); marker not guard — Inheritance is per term, not per whole declaration
- 8.4.28: E=trigger AND nas AND attested_context; not a full executable predicate — Temporal visibility and scope can invalidate simple symbol-based guards
Implementation gate unchanged.

## E3-3314
- 1.2.66: E=qualified_coordination AND permitted_difference; transfer grammatical gender behavior, preserve referent information — Transfer the property at the level required by downstream consumers, not just the visible token
- 2.2.14: Block=genitive AND object AND dual_eligibility_context — A restriction can depend on the circumstances of authorization, not only on the final label
- 3.4.113: Tag=verbal_domain AND (ting OR shit) — Reuse a typed designation, but bind it to the domain of authorization
- 4.4.112: E=listed_base AND Vedic AND there_bhava — Specific exceptions need not generalize to unrelated lexical members
- 5.4.118: E=bahuvrihi AND final_nasika AND name_of_whole AND NOT sthula; effect=(ac,nas) — Bind a guard to the right structural level; retain both effects of a compound operation
- 6.4.116: E=jahati_root AND consonant_initial AND kngit AND sarva; local alternatives {i,ī}; copy order distinguished — Count dependencies, not textual recency alone; export only intended scope to successor
- 7.4.28: E=r_final AND (sha OR yak OR (ling AND y AND NOT krit AND NOT sarva)) — Inherited guards can bind to only one branch; avoid applying an impossible condition to another branch
- 8.1.29: Block=prior_deaccentuation_domain AND lut; accent separate function of deletion state — A prohibition removes one operation, not all consumers of the same operand


## E3-3318 — 2026-12-16

- 1.2.67: Equivalence depends on cause of difference, not merely presence of contrasting gender labels Model: E=coordination AND masculine/feminine AND gender-only difference; same-form branch separately disputed
- 2.3.12: Classify relational role of path, not lexical word identity; explicit default authorization can preserve alternatives against a competing rule Model: E=motion AND bodily AND object AND unexpressed AND NOT traversedPath
- 3.1.127: Lexicalized qualification and provenance constrain apparent general predicates Model: E=ritualFire AND nonPermanent AND sharedQualifiedSource; not nonPermanent alone
- 4.1.124: Restrict an operation by semantic subtype even when a broader class already appears to authorize it Model: E=baseInPair AND KāśyapaDescendant
- 5.1.128: Open structural matching and enumerated matching can share an operation; preserve exception and accent provenance Model: E=(patiEnding OR groupMember) AND (bhāva OR karman) AND NOT(rājanMember AND compound) for local rājan branch; full alternatives separate
- 6.1.125: A repeated condition can refine a relation: identify the actual causal trigger, not any adjacent token; consumer-specific visibility Model: E=(pluta OR pragṛhya) AND followingVowel AND sameTrigger; V(pluta,6.1.125)=true by explicit dependence
- 7.4.29: Ownership and visibility are independently meaningful; identical visible prefix is not enough Model: E=qualifiedAffix AND Rfinal AND (arti OR (cluster AND visible AND owned)); two alternative exclusion arguments not asserted universally equivalent
- 8.2.29: Do not infer valid state from final surface cluster; check structural role and reachability before adding guards Model: E=initialSK AND visibleCluster AND (padaEnd OR followingJhal); supplementary narrower branch separately recorded

Synthetic exhaustive Boolean countermodels only. Some combinations are unreachable (e.g. inconsistent surface/visible cluster, rājan and pati simultaneously); no independent Sanskrit output validation. 1.2.67 same-form गौ branch omitted. 2.3.12 traversed path vs destination simplified; 5.1.128 compound exclusion models rājan branch only, not all lexical alternatives. 7.4.29 conjunction of visibility and ownership is a conservative abstraction, not proof that Nyāsa alternatives are equivalent. 8.2.29 excludes supplementary restriction dispute from predicate. No performance claims.

## E3-3322

- 1.2.68: E=coexpression AND same_case AND ((brother,sister) OR (son,daughter)) — Use explicitly authorized equivalence pairs, not arbitrary cross product or global synonymy
- 2.4.53: F(x)=(vac, original_authorized_behavior) if bru AND ardhadhatuka — Preserve specifically authorized behavioral attributes through substitution; not all original properties
- 3.2.114: LritAllowed = recall AND past AND (expectation OR NOT yad); LangAllowed = recall AND past AND (expectation OR yad) (local branch model) — Optionality must account for prior authorization and prohibition; qualify the speaker, not merely a string
- 4.2.113: BlockAn = two_vowels AND gotra_inj AND (pracya OR bharata) — A separately named overlapping class may signal narrower interpretation elsewhere; do not globally infer class inclusion
- 5.2.118: E=possessive AND a_final AND (go_first OR (eka_first AND same_reference_tatpurusa)) — A mandatory override needs structural and terminal qualifications; prefix matching alone is insufficient
- 6.2.117: E=su AND bahuvrihi AND ends_man_or_as_under_view AND NOT excluded; kap precedence separately — Structural suffix matching can include non-independent material if explicitly authorized; use appropriate historical view
- 7.4.30: E=yang AND r_final AND (arti OR qualified_cluster) — Reuse a transformation in a new branch; distinguish authorization of branch from later transformation
- 8.3.30: E=n_final AND next_s; apparent trigger=visible_augment AND visible_devoicing (necessary only, other ru guards omitted) — A blocked composite dependency can be protected at either stage; explicit double restriction may be explanatory rather than logically required

132 synthetic comparisons; 115 agreements, 17 differences; not grammatical accuracy.
## E3-3326

86 synthetic comparisons; 77 equal, 9 different. Not grammar accuracy or benchmarking. 3.3.118 attestedDomain is an unknown placeholder; 4.3.119 models only accent difference, not full derivation; 7.4.31 tests hypothetical lengthening availability, not proof of nonavailability. 8.4.29 tests exact adjacency binding.

## E3-3330

3.4.114: complement relative to authorization domain; 4.4.113: accent-sensitive equality; 6.4.117: preserve all optional branches; 7.4.32: distinguish classification stages; 8.1.30: direct typed dependency. All are provisional research abstractions, not implementation directives. R1–R4 unchanged and unverified.
# E3-3330: mathematical countermodels

145 synthetic comparisons, 126 agreements, 19 differences. These are not grammar accuracy measurements. Some Boolean assignments may not be reachable. All models are local and deliberately incomplete. 4.4.113 compares equality under spelling projection versus equality including accent (9 ordered pairs); it is not an accent derivation. 2.2.15 compares rival commentarial readings; neither is a universally adjudicated winner. 5.1.129 uses an already-qualified list predicate; no full lexical priority resolution. 6.4.117 models vowel alternatives, not a derivational proof. 7.4.32 compares prior and final state classifications; this is a research hypothesis based on traditional examples. 8.1.30 assumes baseline eligibility, including scope conditions.

- 1.2.70: 3 equal, 1 different
- 2.2.15: 14 equal, 2 different
- 3.4.114: 14 equal, 2 different
- 4.4.113: 7 equal, 2 different
- 5.1.129: 58 equal, 6 different
- 6.4.117: 3 equal, 1 different
- 7.4.32: 14 equal, 2 different
- 8.1.30: 13 equal, 3 different

# E3-3334 mathematical countermodels
80 finite synthetic cases, 67 agreements, 13 differences. Some assignments unreachable. 2.3.13 compares core versus supplementary union, not a proposed rejection of the extension. 7.4.33 tests downstream scope only; 8.2.30 tests visibility only, not complete derivation. No engine implementation or performance claim.


## E3-3338

1.2.72: For qualified pair, default ranking by group order, with separately licensed exceptions; output carries number/gender.

2.4.54: Eligible = Root ∧ Affix ∧ ¬SemanticExclusion, subject to lexical/register exceptions; voice selection independent.

3.2.115: Core = Past ∧ NotToday ∧ ¬Apprehended; supplementary total denial distinguished, not reduced to lack of physical sight.

4.2.114: Eligible = VṛddhaDesignation ∧ ŚaiṣikaMeaning, then qualified override relation.

5.2.119: Eligible = Possessive ∧ ExactNiṣkaNumeralStructure ∧ AuthorizedUsage.

6.2.118: Eligible = Su ∧ Bahuvrīhi ∧ Member(witness, final); effect = initial accent(final).

7.4.34: Relation = {(food,hunger),(water,thirst),(wealth,greed)}; each pair has own effect.

8.3.31: Eligible = WordFinalN ∧ NextŚ; optional insert(t, previous-owner); later eligibility depends on owner and visibility.

## E3-3342
- 1.2.73: E=domestic & animal & adult & group; supplementary guard=multi-hoof. Female retention if qualified.
- 2.1.53: E=coReference & censure & targetsNamingProperty.
- 3.3.119: Effects(x)={घ} union member-specific effects; listed or separately evidenced extension.
- 4.3.120: E=GenitiveRelation & AuthorizedUsage; affix selected by relevant rule.
- 5.4.121: E=Bahuvrihi & prefix in {nañ,dus,su} & terminal in witness-specific set; outputs={withAc,withoutAc}.
- 6.3.120: E=Matup & Name & Member(Śarādi); union with independently qualified 6.3.119 route.
- 7.4.35: Block=Vedic & Kyac & AFinal & !Exception; blocked effects={Lengthen,Ī}.
- 8.4.30: E=PrefixTrigger & NasalInKrt & AuthorizedFromCausative & other phonological conditions. Output relation {n,ṇ}.

## E3-3346
1.3.1 — Semantic typing and lexical membership are distinct necessary conditions; preserve alternative authorization paths. Model: E=listedRoot AND actionSense (local, not all derived roots)
2.2.16 — Remove an invariant guard only within its proven branch; keep it for the branch where it discriminates. Model: Block=Genitive AND (Trc OR (Aka AND Agentive)) on admissible states
3.4.115 — A specific override may replace a label rather than append one; downstream consumers need the correct exclusive label. Model: S=Tiṅ AND NOT Liṭ; A=Liṭ OR ordinary residual (local verbal domain, non-Vedic)
4.4.114 — Do not collapse suffix alternatives by unaccented surface equality. Model: E=Vedic AND Bhava AND Listed; outputs carry accent
5.1.130 — Distinguish prospective operations from completed structures; keep competing operations and both meanings. Model: E=(HāyanaFinal OR (Listed AND NOT (Restricted AND CompoundIntended))) AND (Bhāva OR Karman)
6.4.118 — Do not inherit earlier optionality into a mandatory exception; bind y to start of affix. Model: E=Jahāti AND YInitial AND Sārvadhātuka AND KNgit; mandatory deletion locally
7.4.36 — Share exception dispatch but preserve member-specific replacement semantics. Model: Map defined on four qualified bases, not uniform suffix concatenation
8.1.31 — Discourse history and speaker intent qualify operation; token match alone is insufficient. Model: Block=Baseline AND Naha AND PriorInstruction AND Disregarded AND Reproach

## E3-3350
- 1.3.2: It=Instruction AND Vowel AND (RecordedNasal OR TraditionallyEstablishedNasal)
- 2.3.14: E=PurposeInfinitiveDomain AND ImplicitRoot AND ObjectOfImplicitRoot AND Anabhihita
- 3.1.129: Allowed includes paired conventional form/meaning; Dhāyyā wider attested domain recorded separately
- 4.1.126: Effects={inaṅ} union ({ḍhak} if not already authorized); commentary disagreement about member partition
- 5.2.120: E=Rūpa AND Possessive AND (StruckForm OR PraisedForm)
- 6.1.127: Allowed={shorten+preserve, yaṇ} within eligible domain; exceptional preservation-only relation separate
- 7.4.37: Assuming anti-redundancy and identical local effects, explicit ā supports BlockLengthening(7.4.35)
- 8.2.31: F(c,k)=map(c) if k in {jhal,padaEnd}; neither context alone selects replacement class
Finite tests: 52 comparisons, 47 agreements, 5 differences.

## E3-3354
Fixed-unit finality; seeded dependency instead of circular definition; additive authorization; endpoint-relative predicate; prior-state accent; nested register. 76 finite comparisons, 71 agreements, 5 differences; synthetic only.


## E3-3358 mathematical comparison
38 synthetic comparisons; 7 differences. 1.3.4 compares unrestricted prohibition against scoped exception; 2.1.54 compares reversed ordering; 6.3.121 compares singleton vs expanded exclusions; 8.4.31 restricts to ij penult implies final consonant, compares final vs initial qualification. Models are not grammatical accuracy or runtime benchmarks.


## E3-3362
# Model limitations
Finite synthetic comparisons, not full derivations or performance tests. 1.3.5 omits initiality in comparator; 3.4.116 compares additive designation to override (restrict liṅ to baseline tiṅ); 5.1.132 omits weight and syllable count; 6.4.119 compares blanket dual effects to branch-specific effects (assumes relevant ghu abhyāsa); 8.1.32 omits interrogative function. Unreachable combinations may remain; equality counts are not correctness rates.

1.3.5: It(U,s)=Instruction(U) ∧ StartsAtBoundary(s,U) ∧ s∈{ñi,ṭu,ḍu}
2.2.17: Outputs(Game)={Compound}; Outputs(Livelihood)={Compound}; baseline sets differ
3.4.116: L=Liṅ∧Benediction; S=(T∪Ś)\L; A=(D\(T∪Ś))∪L; combined with 3.4.115 add Liṭ to L
4.4.115: E=Tugra∧Vedic∧Tatrabhava; select ghan instead of yat
5.1.132: E=SemanticDomain∧PenultimatePhonemeY∧Syllables≥3∧HeavyPenultimateSyllable
6.4.119: E=Hi∧(Ghu∨As); effects={E_substitution}∪({DeleteAbhyāsa} if Ghu∧HasAbhyāsa else ∅)
7.4.40: E=RootClass∧TInitial∧Kit; replace qualified vowel with i; yaṅ-luk branch unresolved
8.1.32: Block=Baseline∧SatyaToken∧QuestionFunction∧QualifiedLink

## E3-3366
1.3.6: A marker may have downstream effects even after deletion; distinguish structural owner and position. Model: It=Instruction∧Affix∧Initial∧Ṣ
2.3.15: Independent semantic predicates must both be preserved; do not conflate agent and action. Model: Dative=Purpose∧ActionDenotingDerivative∧ApplicableCaseDomain
3.1.130: Do not choose a shorter derivation if it changes a required output dimension. Model: Outputs=CaseByLexemeAndSacrifice; compare (phonemes,accent) not spelling alone
4.1.127: Resolve reference by meaning and provenance, not immediate previous position. Model: Allowed(Ḍhak)={withInaṅ,withoutInaṅ}; separate Ḍhrak qualification
5.2.121: A new authorization may augment a set of outputs rather than override it. Model: Allowed=Matup∪(Eligible?Vini:∅)∪(Māyā?Ini,Ṭhan:∅), within possessive context
6.1.128: Extend an existing operation through explicit domain changes; do not inherit stale guards. Model: E=PadaFinal∧Ak∧NextṚ; branches={ShortenAndPreserve,OrdinarySandhi}
7.4.41: Represent conditional modality as a domain-indexed relation, not a Boolean optional flag. Model: Allowed(E,d)∈{{apply},{retain},{apply,retain}}; vow branch={apply}
8.2.32: Retain original root properties independent of later augmentation or derived lexical identity. Model: E=RootH∧OriginalDInitial∧(JhalNext∨PadaFinal)


## E3-3370 (provisional models)
1.3.7: Equal primary effects do not imply equal exception scope. Model: It=Instruction∧Affix∧Initial∧Class(Cu∪Ṭu)∧¬Exception
2.1.55: Compare relevant features rather than whole-object identity. Model: E=Comparison∧SharedProperty∧PropertyExpressed∧QualifiedCompoundContext
3.3.121: Separate shared affix selection from later transformations. Model: E=RootFinalConsonant∧Masculine∧InstrumentOrLocus∧NameDomain
4.3.122: Semantic class match differs from literal matching. Model: E=RathaHead∧VehicleMeaning(First)∧QualifiedRelation
5.4.123: Distinguish underlying form from visible result. Model: E=BahuprajāCompound∧VedicRegister
6.3.122: Resolve semantic modality and structural ownership separately. Model: Allowed(d)∈{{lengthen},{retain},{lengthen,retain}}; guard=Prefix∧FollowingGhañ∧Nonhuman
7.4.42: Citation form can delimit derivational domain. Model: E=Dadhāti∧TInitial∧Kit∧¬YaṅLuk
8.3.33: Operation timing changes other rules’ observations. Model: Eligible=MayPrev∧Uñ∧NextVowel; Obs_8.3.23(v_from_8.3.33)=original u
R1–R4 unchanged; implementation suspended.

E3-3374 1.3.8: It=Instruction∧Affix∧InitialClass∧¬Taddhita. Exclude by explicit category, not presumed absence of downstream effect.

E3-3374 2.2.18: E=Linked∧(IndeclinableKu∨Gati∨Prādi)∧¬ExcludedRole. Resolve semantic role before applying a shared lexical-class rule.

E3-3374 3.4.117: Allowed(x)=Classical(x) outside Vedic; subset of {S,A} in qualified Vedic use. A late scope rule can modify the entire classification block, not merely preceding rule.

E3-3374 4.4.116: Keep(Yat) despite competing {Gha,Cha}; not Keep(AllPrevious). Explicitly reauthorize a selected effect where a later override would otherwise displace it.

E3-3374 5.2.122: Allowed=Baseline∪AttestedVini∪SeparatelyQualifiedSupplement; lengthen only where needed. Avoid repeated property modifications; preserve each supplementary rule separately.

E3-3374 6.4.120: E=ShortA∧SingleConsonantsBothSides∧EligibleLiṭ∧¬ChangedInitialBecauseOfLiṭ; effects={e, deleteAbhyāsa}. Provenance and actual change distinguish meaningful substitutions from identity updates; preserve coupled effects.

E3-3374 7.4.43: E=RootJahāti∧Ktvā∧¬Intensive. Identical surface output does not identify the authorizing lexical root.

E3-3374 8.4.32: E=PrefixTrigger∧KrtAuthorizedFromRoot∧InitialIj∧FinalHal∧QualifiedNasal. A retained condition can change structural target when context guarantees another position; rule-relative visibility matters.

## E3-3378
1.3.9: Delete(U)=epsilon if It(U); not prefix(U,len(U)-1) — Delete a designated logical unit rather than one component; preserve separate technical meaning.
2.3.16: DativeCandidate=Linked∧(ListedTrigger∨AdequacySynonym); stronger kāraka may override — Resolve typed semantic relationships and local precedence rather than lexical trigger alone.
3.1.131: Eligible=Altar∧QualifiedRootPrefix; effects indexed by root-prefix pair — A shared lexical exception declaration can authorize heterogeneous effects; each missing effect requires evidence.
4.1.128: BaseEligible=FemaleBase∨SupplementaryMaleBase; FemaleDescendant triggers separate luk — Do not confuse operand classification with output classification; retain disputed historical text.
5.4.124: E=Bahuvrihi∧FinalDharma∧SingleImmediatePriorConstituent — Use structural arity rather than flat token count; same surface may have different parses.
6.1.129: Protect=(Pluta∧¬Upasthita)∨Pragrihya; actual Pluta unchanged by this rule — Suppress a particular causal contribution without erasing underlying property or independent contributions.
7.4.44: Allowed(Vedic)={hi,retain}; Allowed(other)={hi} in local domain — Preserve qualified optionality without extending to all contexts.
8.2.33: Before(druh)={gh}; Before(other listed)={ḍh}; After(all listed)={gh,ḍh} — Equal outcome sets can be produced by different transitions (relax mandatory vs extend available).

## E3-3382
5.1.133: (D∨M)∧(B∨K) rather than diagonal pairing. 1.3.10: semantic cardinality does not alone authorize zip. 6.2.120: explicit lexical accent assignment vs preservation. 8.3.34: producer/consumer domains differ. Synthetic tests: 36; no implementation.

## E3-3386 — local evidence
- 1.3.11: Represent scope as a documented relation, not unconditional nearest-token inheritance. Model: Inherited(r,w) iff independently authorized scope relation; adjacency alone insufficient.
- 2.1.56: Distinguish semantic property from its explicit expression; preserve open class and operand order. Model: Eligible=ComparedAndStandard ∧ QualifiedGroup ∧ ¬PropertyExpressed.
- 3.3.122: Measure incremental coverage against prior rules; keep disputed list versions separate. Model: Eligible=QualifiedLexeme ∧ Domain; membership depends on witness.
- 4.3.123: Factor common affix only, not branch-specific conditions. Model: Eligible=Possession ∧ ((Vehicle ∧ CarriedObject) ∨ Adhvaryu ∨ Parisad).
- 5.2.123: Track downstream effects of technical metadata; distinguish competing scope interpretations. Model: MarkerS ⇒ Pada ⇒ ¬Bha in local context ⇒ ¬BhaDependentDeletion.
- 6.3.123: Terminate obsolete inherited condition; check true affix provenance before eliminating rule. Model: Eligible=Prefix ∧ FinalIk ∧ NextKāśa; do not require Ghañ.
- 7.4.46: Intermediate form choice must preserve all consumers, including conflict rules. Model: Select substitute by complete downstream behavior, not spelling alone.
- 8.4.33: Distinguish explicit modality and inference from rule-block placement. Model: Allowed={n,ṇ} if locally eligible; default separate.
No implementation authorized; R1–R4 unchanged.


## Additional direct Mahābhāṣya examination
- 1.3.11: Mahābhāṣya (line 104): अधिकारः प्रतियोगं तस्यानिर्देशार्थः; अधिकारपरिमाणाज्ञानं तु. Patañjali considers encoding scope by the ordinal of a marker, then raises the case of more rules than available phonemes; प्राग्वचनम् is proposed and interpretive tradition invoked. These are debated proposals, not an established numerical encoding. https://sanskritvidya.com/panini/1/3/11
- 2.1.56: Mahābhāṣya (line 92): सामान्याप्रयोग इति शक्यमवक्तुम् is a proposed omission, relying on lack of semantic compatibility; the explicit prohibition is then taken as a ज्ञापक that a principal member can compound despite an external dependency. Examples राजपुरुषोऽभिरूपः, राजपुरुषो दर्शनीयः. https://sanskritvidya.com/panini/2/1/56

## E3-3390
1.3.12: A_local = Root AND (AnudattaIT OR NgIT); residual P only after other authorizations resolved — Restrict the operation rather than globally restricting the operand.
2.2.19: E=Upapada AND Compatible AND NOT FinitePartner; Early=E AND LicensedEarlyDomain — Do not generate a temporary constituent merely to delete it, but only when all effects remain equivalent.
3.1.132: E=AltarContext AND (ObjectFormation OR ActionFormation); Obs=(segments,accent) — Do not merge derivations unless accent and every relevant output agree.
4.4.117: Allowed={yat,gha,cha,ghan}; Observed(gha)!=Observed(ghan) when accent included — Deduplicate only under an explicitly complete observation relation.
5.4.125: E=Bahuvrihi AND FinalJambha AND Prefix in {su,harita,trna,soma}; Relation=LiteralFood or ToothSimilarity as qualified — Same lexical operands may require distinct semantic relations.
6.4.121: E=Thal AND ItAugment AND ShortA AND SingleConsonantContext AND NoDisqualifyingInitialChange — An explicit specialization can eliminate ambiguity about which predicate is relaxed.
7.4.47: Route A: dā→dt→tt; Route B: dā→tt. Equivalence local, not global. — A compact declaration may serve two typed roles; test alternative parses through consumers.
8.1.33: Block=Baseline AND LinkedAnga AND Agreeable — Identical surface token is insufficient for semantic eligibility.
Synthetic tests compare broad and qualified local predicates, not derivations; reachable states not established.

## E3-3394
- 1.3.13: A_local = finite AND (Bhava OR Karman); nonfinite options unaffected — Apply restriction to the selected affix family, not every operation on the semantic role.
- 2.3.17: Dative = DivadiMan AND ContemptObject AND LexicallyLicensed; original NonAnimate model differs — A coarse semantic category must not replace the actual lexical eligibility relation.
- 3.2.117: Allowed = {Lit} union {Lang if Question AND Near(Event,Speaker)} in baseline domain — Measure the relevant event time, not the time of the query.
- 4.1.129: A(x)={Dhrak if Godha AND Descendant} union {Dhak if Shubhradi AND Descendant} — Combine independently licensed outcomes without assuming lexical specificity erases all group rules.
- 5.1.134: E=(Gotra OR Charana) AND (Bhava OR Karman) AND (Pride OR Disparagement OR AttainmentKnowledge) — Separate contextual filters from the semantic output relation; do not zip equal-sized groups.
- 6.1.130: Before(U)={NonPluta} if U else {Pluta}; After(eligible)={Pluta,NonPluta} — A single optional rule can both restore a formerly blocked branch and relax a formerly mandatory branch.
- 7.4.48: E=ApStem AND BhInitialAffix; local t substitution; separate voicing — Preserve precise suffix qualification and distinguish local substitution from final output.
- 8.2.34: E=RootNah AND H AND (JhalNext OR PadaEnd); intermediate dh is not equivalent to direct d — Choose intermediate state according to subsequent consumers, not merely a terminal form.
Synthetic comparisons only; some cases may not be grammatically reachable. No implementation.

## E3-3398
8.3.35: explicit identity may suppress other eligible effects. 3.3.123: restriction can exclude equivalent producers. 4.2.117: lexical classification and inherited vṛddha jointly qualify. 24 synthetic Boolean comparisons, 20 agreement and 4 differences; not derivation accuracy. 8.3.35 comparison measures alternate eligibility within guard only; combinations need not be linguistically reachable.

## E3-3402
- 1.3.15: Block14 = Reciprocal AND ((InherentMotionOrInjury OR Hasadi) AND NOT QualifiedException); other authorizations separate — Provenance-sensitive semantic predicate; do not turn a local prohibition into global denial.
- 2.2.20: E = Upapada AND Indeclinable AND CurrentAm AND CoPrescribedAffixes={Am} — Check entire authorization set, not just selected option.
- 3.1.133: Authorize(Root)={Nvul,Trc}; GenericTrReference may include Trc and Trn, unlike literal identifier — Separate affix identity from a downstream common reference class.
- 4.4.118: E=(Samudra OR Abhra) AND Vedic AND TatraBhava; order of list not an eligibility condition — Do not infer universal ordering from an ordering heuristic that admits exceptions.
- 5.4.126: E=RightSideWound AND HunterCausation AND QualifiedCompound — Identical physical state does not entail identical cause-dependent eligibility.
- 6.4.122: LocalE=ListedRoot AND QualifiedEnding; exceptions to prior guards are root-specific, not globally removed — Exception dispatch must retain the precise guard relaxed for each member.
- 7.4.50: DeleteS=(Tās OR As) AND NextS; if As and both stem vowels/consonants deleted then AffixIsPada — Recompute structural ownership after deletions; a former suffix can become the entire unit.
- 8.1.34: Block=Baseline AND LinkedHi AND NonOpposition — Same token with distinct intent requires separate qualification.
44 synthetic comparisons, 34 agreements, 10 differences; not full derivations.

## E3-3406
Link direction (1.3.16), semantic time vs morphological form (3.2.118), lexical provenance (6.1.131), and reachable combination (7.4.51). 40 synthetic comparisons, 36 agreements, 4 differences. These test distinctions between editorial predicates, not actual derivations. For 3.2.118 the naive model is explicitly a present-only mapping with no past laṭ authorization.

## E3-3410 — bounded local findings

- 1.3.17: Semantic attachment and authorized intervention must be distinguished from raw string adjacency. Model: E=Viś AND meaningful_Ni_prefix AND (adjacent OR licensed_aṭ)
- 2.3.19: A symmetric semantic association may have asymmetric grammatical ownership. Model: E=Accompaniment AND Secondary; literal saha not necessary
- 3.3.130: Distinguish attested extension from unrestricted generalization; preserve explanatory supplementary layer. Model: E=(Vedic AND AttestedExtraRoot) OR (Ordinary AND ListedFive AND LocalContext)
- 4.2.130: Same outputs can come from different authorization paths; lexical overlap cannot erase domain-specific obligation. Model: A(Kuru,general)={vuñ,aṇ}; A(Yugandhara,general)={vuñ,aṇ}; A(Kuru,human/resident)={vuñ}
- 5.2.130: A rule can be meaningful by reducing allowed results without introducing a new result. Model: A(ordinal,age)={ini}; prior A includes ini and ṭhan; retain other routes outside age
- 6.2.130: Priority must be conditional and typed, not a universal rule-number ordering. Model: E=Tatpuruṣa AND NOT Karmadhāraya AND FinalRajya; if overlap with specified avyaya rule, select earlier accent
- 7.4.52: Protect unambiguous metalinguistic reference; do not carry forward an obsolete operation or guard. Model: E=Stem∈{tās,as} AND TerminalS AND NextE; replace terminal s with h
- 8.2.36: Redundancy proofs depend on the interpretation and coverage of prerequisite rules. Preserve competing models. Model: E=(NamedRoot OR FinalCh OR FinalŚ) AND (NextJhal OR PadaEnd); if prior Ch→Ś route restricted to Kṅit, explicit Ch covers remaining domain

Synthetic comparisons only; no implementation or benchmark.

## E3-3414 — local models
- 1.3.18: E=Kri AND MeaningfulPrefix∈{pari,vi,ava}; baseline ñit route separate. A second authorization may extend a domain without repeating its prior semantic guard.
- 2.3.20: E=PartAffected AND IndicatesConditionOfWhole; PartCondition alone insufficient. Property of a part may characterize the whole, but ownership and direction of predication matter.
- 3.1.134: R={(Nandi,lyu),(Grahi,ṇini),(Pac,ac)}; local guards per member; general ac from supplementary proposition; markers and blocking preserved. An open enumeration may still be necessary to carry metadata and override other rules.
- 4.3.124: E=(Base∈{hala,sīra}) AND TasyaIdam; select ṭhak over aṇ. Override a general operation for a precisely qualified lexical and semantic domain.
- 5.4.127: E=ReciprocalAction AND Bahuvrīhi_2.2.27; add ic; labels_after=labels_before∪{Avyayībhāva,Avyaya} under stated interpretation. A derived classification need not cancel the enabling classification; provenance and coexistence matter.
- 6.3.124: E=IkFinalPrefix AND DāOrigin AND TInitialSubstituteVisibleToThisRule; local visibility exception only. Visibility can be consumer-specific where the traditional rule explicitly depends on a normally invisible effect.
- 7.4.53: E=Root∈{dīdhī,vevī} AND NextVisible∈{y,i,ī}; 2×2 not zip; deleted affix alone insufficient. Reference to actual phonemes is narrower than reference to enduring affix metadata.
- 8.2.37: E=OneVowelRootConstituent AND JhaṣFinal AND BaśTarget AND (NextS OR NextDhv OR PadaEnd); map by articulatory correspondence independent of missing members. Feature-based matching is stable under missing members, and structural scope matters.

Synthetic comparisons only. No implementation or benchmarking.

## E3-3418 local refinements
3.2.119: extend evidence branch while preserving temporal guard. 5.1.136: explicit tva suppresses more competing authorizations than negating cha alone. 7.4.54: multi-symbol replacement must target vowel, not entire stem. 8.2.38: local visibility rationale requires independent scrutiny. 42 synthetic tests, 37 agreements, 5 differences; not grammatical validation.


## E3-3422
- 1.3.20: E=Da AND Ang AND NOT(OpeningLike AND OwnBodyObject); bounded own-body model. Distinguish actor-object ownership from action type; similar operation on another entity need not trigger same restriction.
- 2.3.22: A={Gen} if meditation OR krt; else {Acc,Instr}, restricted baseline. Optionality is conditional and can be overridden by another construction-specific rule.
- 3.3.124: E=AngNi AND Instrument AND Net; output=ānāya. A lexical item in the declaration can be a semantic guard rather than a second generated output.
- 4.1.131: E=FeminineBase AND QualifiedReferent AND Descendant; A={Ḍhrak,Ḍhak}. Resolve authorized nonadjacent inheritance and keep referent features separate from literal string.
- 5.2.125: E=Vac AND Possessive AND Abundant AND Disparaged; competing proper-abundant branch retains gmini. Quantitative feature and qualitative judgment are independent; separate rule formulation can communicate scope.
- 6.1.132: E=BaseIdentity AND SemanticSu AND NOT K AND NOT Nanj AND NextConsonant AND Samhita. Preserve identity through augmentation while independently testing exclusion; affix attachment can be semantic rather than direct.
- 7.4.55: jñapi: delete(v_ṇi) under 6.4.51; replace(v_root,ī) under 7.4.55; not replace both. Resolve conflicts at the target-constituent level, not by a global rule-order choice.
- 8.2.39: E=Jhal AND PadaEnd; stale guard E_old=Jhal AND PadaEnd AND NextJhal; compare local authorization only. Re-declaring one part of a coupled guard can remove another inherited condition; do not treat every repeated word as redundant.
Synthetic rows 96: {'True': 90, 'False': 6}; not grammatical validation.


## E3-3426
- 1.3.21: E=Krīḍ AND ActualPrefix AND (anu OR pari OR āṅ OR (sam AND NOT Kūjana))
- 2.3.23: E=Unexpressed AND OrdinaryCauseIntended AND Capable; ActualResult not necessary
- 3.1.135: E=Root AND (IkUpadhā OR NamedRoot); effect=Ka, retain Kit; not universal output exclusion
- 4.2.118: E=Vṛddha AND VāhīkaVillage AND Uśīnara AND Śaiṣika; allowed={Ṭhañ,Ñiṭh,Cha} locally
- 5.4.128: E=ListedTarget AND QualifiedSense; derive target via ic, not target+ic; retain permitted metadata if deletion
- 6.2.122: E=Dvigu AND FinalMember∈{Kaṃsa,Mantha,Śūrpa,Pāyya,Kāṇḍa}; accent=initial of final member
- 7.4.56: E=Dambh AND San AND StartsS; outputs {i,ī}; iṭ route distinct
- 8.2.40: E=Jhaṣ AND FollowingTOrTh AND NOT RootDhā; not NOT FinalDh
48 finite comparisons, 43 agreements, 5 differences; synthetic only.

## E3-3430
- 1.3.22: E=RootSthā AND Prefix∈{sam,ava,pra,vi}; separate āṅ+undertaking route
- 2.3.24: E=Debt AND Cause AND NOT Agent AND Unexpressed
- 3.2.120: E=Past AND LinkedNanu AND ReplyToQuestion; no NonToday or Indirect guard
- 4.3.125: E=Dvandva AND TasyaIdam AND (Enmity OR Marriage) AND NOT (Enmity AND Devāsurādi)
- 5.2.126: E=Sva AND Possessive AND AuthoritySense; wealth alone insufficient in later interpretation
- 6.3.125: E=Aṣṭan AND Uttarapada AND Name AND Saṃhitā
- 7.4.57: E=RootMuc AND SanSInitial AND Intransitive; optional guṇa; dependent deletion target=whole abhyāsa
- 8.2.41: E=VisibleTarget∈{ṣ,ḍh} AND FollowingS; effect=k; earlier consumer may not see result
72 bounded synthetic comparisons, 68 agreements, 4 differences; not grammatical validation.

## E3-3434
1.3.23: E=RootStha AND (Disclosure OR ConventionalAdjudicatorDesignation)
2.3.25: E_regular=Cause AND Quality AND NonFeminine; E_extended=E_regular OR QualifiedAttestedExtension
3.3.125: A_local(khan)={gha,ghañ}; A_supplementary separately attributed; effect of marker not sole purpose
4.4.120: E=Duta AND GenitiveRelation AND (Share OR Activity) AND VedicContext
5.4.129: E=Bahuvrihi AND PriorMember∈{pra,sam} AND FinalMember=jānu; T=Replace(jānu,jñu)
6.4.124: AllowedEffects={(0,0),(1,1)} within qualified branch; not Cartesian product
7.4.58: DeleteAbhyasa iff ActualSpecialEffect AND QualifiedBlock; not SanLike alone
8.2.42: If VisibleAdjacent(r,t_N): replace t→n; if VisibleAdjacent(d,t_N): replace both d,t→n; do not alter later d


## E3-3438 — Local mathematical research
- 1.3.24: E = root_sthā ∧ linked_ud ∧ ¬upward ∧ intentional_exertion — A negative guard is not sufficient to define a positive semantic category.
- 2.3.26: E = literal_hetu_link ∧ causal_target ∧ unexpressed — Distinguish lexical triggers from semantic equivalence and preserve target relations.
- 3.1.136: E = linked_upasarga ∧ final(root_visible)=ā; select k — Evaluate eligibility on the relevant derivational state, not necessarily instructional spelling.
- 4.1.132: E = base_identity(pitṛṣvasṛ) ∧ descendant; select chaṇ — Preserve semantic relation and technical affix identity separately from surface realization.
- 5.2.127: E = matvartha ∧ (listed_member ∨ qualified_analogical_member); select ac — An open class is not equivalent to its finite enumeration; retain metadata even when surface forms appear similar.
- 6.1.133: If Vedic ∧ quoted_tyad_nom_sg ∧ next_consonant ∧ saṃhitā: deletion or retention according to qualified usage; distribution unknown — Preserve attested nondeterminism and distinguish quoted representation from an operand.
- 7.4.59: E = vowel_in_abhyāsa ∧ qualified_environment; short(v), with supplementary anaci condition separately scoped — A property-targeting operation can imply its operand type; analogy and later supplement restrict scope.
- 8.2.43: E = initial_cluster(root) ∧ final_ā(root) ∧ contains_yaṇ(root) ∧ following_niṣṭhā_t — Evaluate structural properties on the correct constituent, not the concatenated representation.

Synthetic finite comparisons: 56; agreements 50; differences 6. Some states are unreachable; not grammatical accuracy.



## E3-3442 — mathematical refinements

- 1.3.25: Core E = linked(upa,sthā) ∧ instrument(mantra,event); supplement desire is cause(event), not meaning(event). — Keep roles of instrument, cause and lexical action separate.
- 2.3.27: Core A = {genitive,instrumental} for qualified pronoun–hetu pair; supplement has distinct scope. — A local literal trigger and an adjacent semantic extension can coexist without contradiction.
- 3.2.121: A(x) = DefaultPast(x) ∪ {laṭ} when Past ∧ QuestionReply ∧ LinkedParticle∈{na,nu}; otherwise DefaultPast(x). — Optional override must preserve a context-dependent fallback, not a fixed alternative.
- 4.2.119: E = u_class_final ∧ locality ∧ śaiṣika; local contribution {ṭhañ}, not {ṭhañ,ñiṭh}; no Vṛddha predicate. — Explicit repetition can isolate a member of a prior paired declaration; later redeclaration can indicate a scope boundary.
- 5.4.130: If Qualified(ūrdhva,jānu), local outputs {ūrdhva·jānu,ūrdhva·jñu}. — Optionality attaches to a newly qualified branch, not every prior consumer of the same operation.
- 6.2.123: E = Tatpuruṣa ∧ FinalLexeme(śālā) ∧ Neuter; set Accent(initial(final_member))=udātta. — A declaration locally inferable from another principle can still be needed as an explicit downstream qualifier.
- 7.4.60: For token vector a, retain a[i] iff vowel(a[i]) ∨ (i=0 ∧ consonant(a[i])); other rules separate. — Distinguish an absolute initial constituent from the first member of a filtered class; deletion can apply without a retained initial consonant.
- 8.2.44: Core E = member_verified(lvādi,root) ∧ NiṣṭhāT; replace t→n. If disputed membership, keep unknown rather than infer from numeric span. — Group membership is witness-relative; separate analogous effects and conjunctive semantic exceptions.

Synthetic comparisons 64; agreements 56; differences 8. No full derivation validation. R1–R4 unchanged; implementation suspended.


## E3-3446 mathematical research
- 1.3.26: E=linked(upa,sthā) ∧ intransitive(denoted_event) — Evaluate event-level valency, not a static root flag.
- 2.3.28: E=unexpressed ∧ apādāna(entity,event); supplemental E separate — Reference frame is relation-dependent; elided event may establish it.
- 3.3.126: E=role_ok ∧ ((u=dus ∧ difficulty) ∨ (u∈{īṣat,su} ∧ ease)) — Use compatible paired domains; preserve marker needed by later consumer.
- 4.3.126: E=tasya_idam ∧ (gotra ∨ (caraṇa ∧ dharma_or_āmnāya)); effect(vuñ)=suffix+vṛddhi authorization — Local output equivalence on a restricted domain does not prove global equivalence of technical declarations.
- 5.2.128: E=possessive∧a_final∧(dvandva∨disease∨censured)∧living_locus∧¬ordinary_body_part; local affix set={ini} — Shared qualification distributes across categories; restrict an existing authorization set.
- 6.3.126: E=compound_ok ∧ aṣṭan ∧ Vedic; combined with 6.3.125: compound_ok ∧ aṣṭan ∧ (Vedic∨designation) — Extend one domain while preserving common structural conditions and separate supplementary authorization.
- 7.4.61: For qualified initial śar–khay pair: retained consonant set={khay position}, not {initial,khay}; otherwise 7.4.60 local default — Explicit exception can override default even when outputs could coexist.
- 8.2.45: E=O_it(root_instruction) ∧ adjacent_niṣṭhā_t; T(t)=n — Preserve technical identity from individual or group declaration, not visible vowel; distinguish visibility and adjacency.
Models are bounded abstractions, not executable universal grammatical semantics. R1–R4 unchanged; no storage, CRUD, Mahāchakra or Java work.


## E3-3450 local research
- 1.3.27: E=P∧(intransitive∨own_body_object); supplement separate — Use event and ownership relation rather than static lexical/body-part flags.
- 2.3.29: E(x)=qualified_relation(x,trigger)∧reference_role(x); symmetric semantic relation need not imply symmetric case — Preserve role and expression separately; semantic matching where explicitly authorized.
- 3.1.137: A: E=member∧prefix; B: E=member; both restricted by applicable name exception; retain both — A prohibition of upstream authorization differs from suppressing a downstream realization.
- 4.4.121: E=Vedic∧base∈{rakṣas,yātu}∧object_relation∧destruction_capability — Separate capacity from actual event and lexical type count from referent multiplicity.
- 5.4.131: E=bahuvrīhi∧final_ūdhas∧feminine_referent; T=final replacement — Context-distributed optionality is not unrestricted optionality; distinguish append/substitution.
- 6.4.125: Local optional pair Ω={(0,0),(1,1)} for qualifying members; baseline change differs for first vs remaining — Same resulting authorization set may arise by relaxing a mandatory rule or adding an unavailable operation.
- 7.4.62: f={k:c,kh:ch, g:j,gh:jh,ṅ:ñ,h:jh}; |domain|=6, |image|=5 — Feature-based correspondence can be many-to-one; do not force equal cardinality or merge later effects.
- 8.2.46: E=kṣi_identity∧visible_long_vowel∧niṣṭhā_t; T(t)=n — Distinguish metalinguistic citation from actual derived representation; preserve lexical homonyms.
Editorial models only. R1–R4 unchanged; implementation remains suspended.

### E3-3454
- 1.3.28: E=āṅ∧member∧(intransitive∨own_body_object [supplement]). Typed semantic relationships determine eligibility; technical label not automatically intended.
- 2.3.30: E=related∧affix_in_atas_meaning_class; case=6. Semantic equivalence of affix functions may license the same operation despite different surface affixes.
- 3.2.122: E=past∧non_today∧purā∧¬sma; A=A0∪{luṅ,laṭ} if E. Inheritance can resume after an interruption; optional extension preserves applicable fallback.
- 4.1.133: E=base∧apatya∧ḍhak; delete final ṛ; infer ∃ authorized ḍhak route, not unique route. A dependent operation can provide evidence for a prerequisite without determining a unique provenance.
- 5.2.129: E=member∧disease∧possessive; output (base+k)+ini; baseline ini not revoked elsewhere. Affix and augmentation are jointly authorized but distinct targets; preserve host ownership.
- 6.1.134: E=saḥ∧vowel_next∧MeterComplete(after_deletion)∧domain; domain disputed. Eligibility can depend on predicted result rather than only current representation.
- 7.4.63: Block=bhvādi_kuṅ∧yaṅ; Tdefault otherwise. Typed lexical provenance disambiguates homonymous roots and restricts exceptions.
- 8.2.47: E=śyai∧niṣṭhā_t∧¬tactile_quality_present; disease sense not a tactile flag. Negation of a feature can be stronger than a requirement for a different principal feature.
Synthetic tests: {'3.2.122': {'cases': 16, 'agreements': 15, 'differences': 1}, '5.2.129': {'cases': 8, 'agreements': 7, 'differences': 1}, '6.1.134': {'cases': 8, 'agreements': 7, 'differences': 1}, '7.4.63': {'cases': 6, 'agreements': 4, 'differences': 2}, '8.2.47': {'cases': 16, 'agreements': 15, 'differences': 1}}; not grammar accuracy.


## E3-3458 mathematical research

- 1.3.29: E=sam∧intransitive∧qualified_lexeme; supplementary dṛś separate — Lexical provenance and event roles; distinguish rule contribution from already available authorization
- 2.3.31: A_K={acc,gen}; A_B={acc} for qualified link — Rule segmentation and textual order can change authorization sets
- 3.3.127: E=qualified_degree∧role_upapada∧change_of_state∧R(root,role); R_K={(bhū,agent),(kṛ,object)}, R_T potentially all four per commentary; no universal grammar claim — Conjunctive authorization is not simultaneous execution; equal cardinality does not establish ordered correspondence
- 4.2.120: E_pair=U_final∧locality∧śaiṣika∧(¬east∨vṛddha), local pair only — Restriction on subdomain preserves ordinary behavior outside it
- 5.4.132: E=bahuvrīhi∧final_dhanus; replace_terminal(s,an) then other authorized steps — Inherit operation but not every contextual restriction; marker determines target scope
- 6.2.124: E=tatpuruṣa∧neuter∧final_kanthā; accent(first_vowel(final_member))=udātta — Classification from earlier rule can be prerequisite for accent; target constituent boundary preserved
- 7.4.64: BlockCu=kṛṣ∧yaṅ∧Vedic; rīg independently qualified — Block one transformation without blocking unrelated transformations
- 8.2.48: E=añc∧niṣṭhā∧¬apādāna(relevant_action); not absence of any ablative in utterance — Relational guards must bind to the correct event, not globally to surface case forms

Synthetic model comparisons: {'2.3.31': {'cases': 2, 'agreements': 1, 'differences': 1}, '3.3.127': {'cases': 4, 'agreements': 2, 'differences': 2}, '7.4.64': {'cases': 8, 'agreements': 7, 'differences': 1}, '8.2.48': {'cases': 4, 'agreements': 3, 'differences': 1}, '4.2.120': {'cases': 16, 'agreements': 15, 'differences': 1}}; not full grammatical derivations.


## E3-3462

- 1.3.30: E=Hve∧PrefixInFour; contribution can be redundant for AgentBenefit
- 2.3.32: If link: A={2,3,5}; mechanisms K: division, B: inheritance
- 3.1.138: E=ListedDerivedRoot∧¬Upasarga; supplements recorded separately
- 4.3.127: AffixClass×Meaning: 3×3 original candidate pairs; 3×4 with commentary supplement, qualified by relation
- 5.2.131: For mālā: kṣepa→{ini}; otherwise {ini,matup} per commentary, qualified domain
- 6.3.127: E=Citi∧Kap; i→ī
- 7.4.65: Exceptional output relation with typed operation bundles; no uniform rewrite inferred
- 8.2.49: E=Div∧Niṣṭhā∧¬IntentionToWin

Synthetic comparisons: {'1.3.30': [7, 1], '4.3.127': [3, 9], '5.2.131': [1, 1], '6.3.127': [6, 2], '8.2.49': [7, 1]}. Not Sanskrit accuracy tests.

## E3-3466: mathematical distinctions

3.2.123: an ongoing episode can contain pauses; current activity ≠ ongoing episode. Context-dependent persistent states are discussed by Patañjali.

6.4.126: guṇa class membership ≠ provenance via a guṇa-derived constituent or its substitute.

7.4.66 versus 7.4.61: exception does not always cancel default; typed composition/override requires source evidence, not a universal precedence shortcut.

8.2.50: entity occurrence ≠ role-specific locus. Wind as instrument does not block the special substitution.

All are local abstractions, not executable grammar or R1–R4 changes.

## E3-3470

- 1.3.32: E = Kṛñ ∧ Meaning∈Seven; independent ordinary route retained. Semantic event classification can authorize voice independently of benefit to agent.
- 2.3.34: A_local={6,5}, not {6,3}. Repeated selector can refer to non-nearest inherited alternative.
- 3.3.128: E=ĀFinal ∧ QualifiedĪṣadādi; Affix=Yuc. Selective inheritance and affix-specific override.
- 4.1.134: Transfer(PaternalAunt→MaternalAunt,{AuthorizeChaṇ,DeleteFinalIfḌhak}). Reference to a base transfers more than immediate previous operation, preserving each condition.
- 5.2.132: E=Possessive ∧ FinalConstituent∈{Dharma,Śīla,Varṇa}. Distribute shared modifier over every enumerated member.
- 6.1.135: Position(Suṭ)<Position(K); Owner(Suṭ)≠Root in Kāśikā account. Physical adjacency does not establish structural membership or universal visibility.
- 7.4.67: E=Dyut ∨ (CausativeSvāp ∧ AdjacentRedupTrigger), under reduplicate context. A prerequisite must attach to the same immediate derivational edge.
- 8.2.51: VisibleTo(r,k)=False for cited earlier consumers although Final(k)=True. Equal output from different rule locations can differ in earlier visibility.

Finite countermodels: {'3.3.128': {'cases': 4, 'agreements': 3, 'differences': 1}, '4.1.134': {'cases': 4, 'agreements': 2, 'differences': 2}, '5.2.132': {'cases': 6, 'agreements': 4, 'differences': 2}, '7.4.67': {'cases': 6, 'agreements': 5, 'differences': 1}, '8.2.51': {'cases': 4, 'agreements': 3, 'differences': 1}, '6.1.135': {'cases': 4, 'agreements': 3, 'differences': 1}}; not derivational validation.

### Cross-rule corroboration (8.2.51)
The 6.1.206 Kāśikā independently prescribes initial udātta for शुष्क/धृष्ट; Nyāsa explicitly derives the k of शुष्क via 8.2.51, and discusses the invisibility of the consonant transformations. Thus the earlier rule is not treated as an independent, universally equivalent k-substitution. https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.206.htm L14–20.
The 6.3.37 Nyāsa also distinguishes two explanatory standpoints: a narrower supplementary requirement that k belong to a taddhita or vu affix, and an explanation invoking 8.2.51 asiddhatva. The two are not merged into one universal restriction. https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.37.htm L14–19. 7.3.46 independently confirms optional itva under the relevant y/k condition, not an unconditional substitution. https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.3.46.htm L12–17.

## E3-3474

- 1.3.33: Special=Adhi∧Kṛ∧Overcoming. Separate prefix-specific qualification from inherited semantic list
- 2.3.35: A(distance)={2,3,5}; A(related noun) determined separately. Typed operand-specific case authorization; do not impose artificial exclusivity
- 3.1.139: Unprefixed→{Śa,Ṇa}; segmental(F)=segmental(G) does not imply accent(F)=accent(G). Preserve accent effects when considering apparently equivalent derivations
- 4.2.121: E=Vṛddha∧Locality∧(DesertMeaning∨PenultimateY). Use semantic rather than literal matching when literal operand would violate inherited guard
- 5.4.134: E=Bahuvrīhi∧FinalJāyā; ReplaceLast(jāyā,ni). Technical marker determines target; later operations must remain distinct
- 6.2.125: E=Neuter∧Tatpuruṣa∧FinalKanthā∧Group(First); target=First.initial. Repeated selector can change operand scope even when operation name unchanged
- 7.4.68: Qualified target y→i; v→u blocked; other deletions separate. An exception may suppress one effect of a general operation without suppressing every effect
- 8.2.52: Coverage(nipātana)={pakva}; Coverage(rule)={pakva,pakvavān} in cited comparison. Do not remove rule based on one overlapping example; check all consumers and visibility
Synthetic countermodels only; not derivation validation.


## E3-3478 — Local mathematical refinements

- 3.2.124: preserve divergent optionality accounts, not a globally binary rule.
- 5.2.133: Kind(whole derivative) differs from Kind(external noun).
- 6.3.128: a derived phonetic form can signal a structural context; rāṭ and rāḍ qualify in SK.
- 7.4.69: temporary consumer-specific original-like treatment does not revert the actual state.
- 4.3.128: optional exception retains ordinary fallback.
- 2.3.36: distance expression has 2,3,5,7 as accumulated local cases, distinct from its related nominal.

All models editorial, not verified implementations.

## E3-3482 — local mathematical research
- 1.3.35: Vi∧Kṛ∧Intransitive(event); conceptual object ≠ independent argument. Distinguish incorporated semantic content from syntactic valency. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.3.35.htm.
- 2.3.37: Known(e1)∧Indicates(e1,e2)∧Bearer(x,e1)∧Event(e2) ⇒ Case(x)=7. Model a directed event-to-event relation and its participant; simultaneous action is not universally required. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.37.htm.
- 3.3.129: Vedic∧MotionSense(root,event)∧QualifiedUpapada ⇒ Yuc. A register-specific extension inherits semantic constraints even when a repository field omits them. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.3.129.htm.
- 4.4.123: AsuraBase∧Ownership(owner,object)∧RegisterGuard ⇒ Yat. Extract relational conditions from grammatical case marking; ownership differs from mere association. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.4.123.htm.
- 5.4.135: ListedFirst∧FinalGandha∧Bahuvrīhi∧IntegralScent(referent,reading) ⇒ terminal_i. Semantic construal distinguishes integral property from separately owned commodity; equivalent strings do not resolve mechanism. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.4.135.htm.
- 6.4.127: Arvan∧¬NaÑ∧¬TechnicalSu ⇒ ReplaceLast(n,tṛ); retains ugit metadata. Distinguish explicit exclusion from a positive restriction to another member of the same affix class. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.4.127.htm.
- 7.4.70: Liṭ∧InitialAbhyāsaA∧InherentlyShort ⇒ Lengthen. Preserve original duration alongside current duration; terminate inherited kit guard. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.4.70.htm.
- 8.2.54: Mbranch ⇒ m; ¬Mbranch∧SamprasāraṇaRemovesGuard ⇒ t not n. Fallback requires reevaluating its guard on the appropriately visible transformed state. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.2.54.htm.
All models provisional. R1–R4 and implementation gate unchanged.

### Cross-rule and supporting-corpus supplement

6.1.23 — स्त्यः प्रपूर्वस्य: Kāśikā and Nyāsa confirm that both स्त्यै and ष्ट्यै converge on स्त्या, and earlier samprasāraṇa removes the yaṇ guard for 8.2.43. The compound interpretation of प्रपूर्वस्य permits intervening prefix in प्रसंस्तीतः; no automatic inference of optional म् there. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.23.htm (L13,17).

Dhātupāṭha positions 1.990, 6.163, 1.1058, 1.1059 re-examined in unaccented display https://sanskritdocuments.org/doc_z_misc_major_works/dhatupatha.html. The first two have identical wording and different gaṇas; the latter two share a semantic gloss. No unique alignment to Nyāsa 854 established.

## E3-3486

1.3.36: Nī ∧ (Sense∈{lifting,knowing,payment,expenditure} ∨ Result∈{respect,teacherhood} ∨ Cause=wages). Distinguish lexical meaning, resulting event and causal circumstances.

2.3.38: A={7} ∪ ({6} if Indicates(e1,e2) ∧ Disregard(e2,Bearer(e1)) else ∅), assuming base eligibility. Bind qualifying attitudes to the correct event participant.

3.1.140: Eligible=NoPrefix ∧ Member(rootID, editionSpecificInterval[1.965,1.996]); output choices {ṇ,ac} in local example domain. Use source-specific ordered interval identity, not string membership or globally fixed root IDs.

4.1.135: E=QuadrupedDenotation(base)∧Descendant; choose ḍhañ, overriding Default(base)∈{aṇ,ḍhak} as applicable. Semantic class can unify a special operation across heterogeneous defaults.

5.2.134: E=VarṇaBase ∧ Possessive ∧ StudentMeaning(WholeDerivative). Separate input lexical identity from output semantic qualification.

6.1.136: E=LicensedSuṭ∧(Interveners∈{none,aṭ,abhyāsa}); target=root-k; order A→S versus S→A is disputed. Separate authorized gaps from arbitrary gaps; preserve order-dependent placement and alternative explanations.

7.4.71: E=LengthenedAbhyasa∧(ExplicitHalCount+LicensedRPart=2); alternative: explicit ṛ extension. Feature-part recognition can be consumer-specific, not a global tokenizer rule.

8.2.55: Blocked=∃p PrefixOf(p,RelevantAction)∧¬LicensedPrefix(p); T indexed by lexical identity and niṣṭhā type. Preserve action-relative prefix status and earlier-consumer visibility despite deletion.

Models are provisional, no new executable mathematical tests.

## E3-3490

1.3.37: E=Nī ∧ ObjectOf(o,e) ∧ In(o,Agent(e)) ∧ ¬BodyOrPart(o) — A negative semantic type and a role-specific relationship must both survive inheritance.

2.3.39: A(x)=A0(x)∪{7} if ListedLexeme(x) ∧ QualifiedRelation; A0 includes 6 locally — Do not collapse explicitly enumerated near-synonyms to an unrestricted semantic class.

3.2.125: E=Present∧Address; select participial substitute according to voice; this domain may overlap prior license — An explicit declaration can document or delimit an already reachable subdomain; do not mistake overlap for proof of redundancy.

4.2.122: E=Vṛddha∧Locality∧EndsWithConstituent∈{prastha,pura,vaha}; overlap with 4.2.123 only when its conditions hold — Preserve distributed end-constituent constraints and domain difference before removing overlapping declarations.

5.4.136: E=Bahuvrīhi∧GandhaMeansSmallQuantity; prior ListedFirst or IntegralScent not required — Inherit the operation while replacing its semantic guard; separate polysemy from lexical identity.

6.2.126: E=Tatpuruṣa∧ListedFinal∧Disparagement; AccentTarget=Initial(Final) — Identical phonetic final constituent can have different compound accent depending on communicative evaluation.

7.4.72: E=Liṭ∧LengthenedAbhyāsa∧(DvihalaQualified∨RootID=SvādiAśū) in union of 7.4.71–72 — A named lexical extension can remove one inherited guard without dropping others.

8.2.56: For named roots: {N}→{N,I} or {I}→{N,I}; distinguish provenance and semantic branches of vid — Identical optional outcomes can arise from relaxing or adding a license; preserve alternative explanatory models and homonymous root identity.

Editorial models only; no executed mathematical tests.

## E3-3494 — local editorial models

- 1.3.38: Kram∧Sense∈{unobstructed,eagerness,growth} ⇒ Ā. Semantic disjunction with explicit default; do not equate default absence with general prohibition. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.3.38.htm.
- 2.3.40: A=A0∪{6,7} when listed head∧dedication; ordinary A0 independently determined. A typed relation and semantic qualification, not headword alone, determines additional case authorization. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.40.htm.
- 3.3.131: Anear(x)=Aordinary(x) ∪ {a | Near(t)∧GuardPresent_a(x)}; present temporal condition replaced, non-temporal guards retained. Transfer guarded rules, not a flat list of output symbols. Distinguish temporal licensing from sentence-level inference. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.3.131.htm.
- 4.3.129: Listed(x)∧Relation∧(Dharma∨Āmnāya) ⇒ Ñya; Default(x)∈{Vuñ,Aṇ}. Contextual grouping can transfer a restriction without transferring the underlying class identity. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.3.129.htm.
- 5.2.135: Puṣkarādi(x)∧Possessive∧Locality(Derivative) ⇒ Ini; supplementary Artha route may instead use action-noun interpretation. Distinguish result meaning and base meaning; distinguish current possession from desire and semantic intent. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.2.135.htm.
- 6.3.129: ViśvaFirst∧NaraFinal∧Designation ⇒ Lengthen(terminal a). Same component strings can yield different outputs depending on naming vs compositional interpretation. Source: https://sanskritdocuments.org/~sanskrit/learning_tools/ashtadhyayi/vyakhya/6/6.3.129.htm.
- 7.4.73: CommonGuard=Bhū∧Liṭ∧Abhyāsa; Kāśikā model adds Agent; Tattvabodhinī rejects Agent guard.. Do not infer semantic voice restriction from a metalanguage root designation when its conventional function is disputed. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.4.73.htm.
- 8.2.57: ListedRootOrLicensedSubstitute(x)∧Niṣṭhā ⇒ Block(N); independent transforms remain eligible. One negative declaration can suppress output from heterogeneous upstream authorizations and include explicitly justified substitute provenance. Source: https://sanskritdocuments.org/~sanskrit/learning_tools/ashtadhyayi/vyakhya/8/8.2.57.htm.


## E3-3498 (same research iteration)

- 1.3.39: E38 ∧ (unprefixed ∨ prefix∈{upa,parā}); local only. Restrict a subdomain, not the entire previous permission.
- 2.3.41: Member(x,S) ∧ DistinguishingProperty(x,S) ⇒ case(S)∈{6,7}. Separate member selection from case encoding; no assumption of unique argmax.
- 3.1.141: E=(listed_unrestricted(root) ∨ listed_pair(root,prefix)); prior unprefixed/optional guards removed. Track termination of linked guards and exception-to-exception relationships.
- 4.4.124: E=Vedic ∧ AsuraBase ∧ Possession ∧ MāyāMeaning ⇒ Aṇ. An explicit replacement authorization is stronger evidence than inferring a fallback after negation.
- 5.4.137: E=Bahuvrīhi ∧ FinalGandha ∧ Similar(scent(referent),scent(comparator)). Bind comparison to the appropriate property, not the whole entity.
- 6.4.128: A_K={terminal_tṛ,identity}; A_MB=Vedic attested derivations via alternative affixes; global equivalence unproved. Retain competing explanations for the same paradigm; distinguish rule deletion from proof of coverage.
- 7.4.74: E=VedicAttestation ∧ Root(Sūṅ) ∧ Liṭ ⇒ bundle{active,vuk,a_abhyāsa}. Preserve an exceptional multi-effect declaration; separate attestation from derivation.
- 8.2.58: E=VidLābha ∧ Kta ∧ sense∈{bhoga,pratyaya} ⇒ block(N). Use lexical identity and result sense jointly; distinguish retained state from absence of other operations.

Editorial local models; no executable tests or implementation.


## E3-3502 local research

- 1.3.40: G = Āṅ ∧ Kram ∧ Rising ∧ CelestialLuminary (supplemented model). Distinguish base rule from supplementary guard and nonlocal inheritance.
- 2.3.42: If separate comparison groups then case(base)=5; if internal selection then {6,7}; other guards assumed. Distinguish comparison against an external group from internal member selection.
- 3.2.126: G = Present ∧ (Indicates(e1,e2) ∨ Causes(e1,e2)) ∧ Action(e2) ∧ ¬ExplicitIti (Nyāsa local model). Preserve typed directed relation and distinguish implicit relation from explicit coordination.
- 4.1.136: E_combined = Descendant ∧ (QuadrupedMeaning ∨ Member(Gṛṣṭyādi)). Extend coverage to lexical members outside the prior semantic category.
- 5.2.136: A={matup,ini}; naive optional fallback A'={matup,ini,ṭhan}. Optionality requires explicitly scoped fallback alternatives.
- 6.1.137: G=(Kṛ ∧ Prefix∈{sam,pari,upa} ∧ Ornament) ∨ (Kṛ ∧ sam ∧ qualified attested exception). Use textual evidence of exceptional domain; retain competing prefix enumerations.
- 7.4.75: E=RootID∈DP[3.12..3.14] ∧ Ślu; T=Guṇa(Vowel(Abhyāsa)); count=3 inherited by 7.4.76. A redundant-looking parameter may serve a later consumer; technical designation restricts target.
- 8.2.59: E=Bhid∧Kta∧DenotesFragment; Block(N); DerivationalCause ≠ DenotationalCriterion. Distinguish derivational history from the present lexical meaning.

Executed 27 finite local predicate comparisons; 10 differences against deliberately simplified alternatives. Not grammatical accuracy tests. No implementation or benchmark.



## E3-3506 (2026-12-18)

- 1.3.41: E = Vi ∧ Kram ∧ FootPlacement(event). A dictionary gloss does not guarantee the sense of an individual occurrence.
- 2.3.43: E0 = Listed ∧ Praise ∧ ¬Prati; E1 = Listed ∧ Praise ∧ ¬QualifiedPratiClass. Separate original lexical exclusion from supplementary class expansion.
- 3.3.132: A = OrdinaryFuture ∪ Transfer(PastGeneral) ∪ Transfer(Present); conditional on Hope; excludes transfer of PastNonCurrent solely via this rule. Transfer only the authenticated level of abstraction; do not automatically transfer subtype-specific rules.
- 4.2.123: E = Vṛddha ∧ EasternLocality ∧ (PenultimateR ∨ FinalLongĪ). Technical markers can disambiguate parsing even when contextual domain makes the answer inferable.
- 5.4.138: E = Bahuvrīhi ∧ Comparison ∧ FinalPāda ∧ ¬Hastyādi; T = delete final a, with Samāsānta classification. An operation removing material can retain structural classification via the removed constituent.
- 6.2.127: E = Tatpuruṣa ∧ FinalCīra ∧ Comparison; T = Accent(Initial(Final)). Validate commentary identity before assigning text; distinguish lexical accent and compound accent.
- 7.4.76: E = Entry∈DP[3.6..3.8] ∧ Ślu ∧ Abhyāsa; T = i. Transfer cardinality and context, not the prior operation; preserve target constituent.
- 8.2.60: E = Ṛ ∧ Niṣṭhā ∧ DeferredExchange; Role∈{Borrower,Lender} separately. A role-specific expression may indicate a shared relation; do not restrict the relation to one endpoint.

All predicates are editorial local abstractions; do not authorize universal rule order. In particular general atideśa excludes specialized past conditions unless independently established; deletion can be called samāsānta via the original element without assuming all deleted material remains visible.


## E3-3510 — Local mathematical findings

- 1.3.42: E=Kram ∧ Prefix∈{Pra,Upa} ∧ Beginning(event). Contextual equivalence is not global synonymy.

- 2.3.44: A={3,7} if LexicalSense∈{Devoted,Eager} and Relation. A common spelling does not imply the same grammatical lexical sense.

- 3.1.142: E=(RootID∈{DP5.11,DP1.1049}) ∧ ¬Prefix; T=Ṇa. Reintroduce terminated guards only when explicitly established; interpret case functions and lexical identity separately.

- 4.3.130: E=Gotra ∧ TasyaIdam ∧ PupilSense; E⇒Block(Vuñ); ordinary Aṇ separately authorized. Resolve a negation to the correct nonlocal operation and lexical subdomain.

- 5.2.137: E=EndsIn(man or ma) ∧ Possessive ∧ Designation(WholeDerivative). Surface ending, morphologic provenance and composite semantics are distinct attributes.

- 6.3.130: E=First(Viśva) ∧ Final(Mitra) ∧ Denotes(Ṛṣi); T=LengthenFinalA. Evaluate referent class separately from naming or constituent identity.

- 7.4.77: E=Ślu∧Root∈{SpecifiedṚ,Pṛ}; evidence supports OrdinaryŚlu(Ṛ) independently of Vedic guard. An explicit rule can establish the reachability of its prerequisite in a wider domain, if traditional evidence supports that inference.

- 8.2.61: T is finite relation (root,prefix,register)→qualified form; multiple derivation paths for pratūrta. Preserve a relation from multiple derivational origins to an exceptional output, and distinguish attested segmentation from surface sandhi.

The ज्ञापक in 7.4.77 is a commentary-supported inference of prerequisite reachability, not a general axiom.


## E3-3514 — local mathematical findings

- 1.3.43: Local A = {Ā,P} if unprefixed and no independently obligatory Ā; in BM overlap, {Ā}. — Optional authorization does not automatically relax an independently obligatory rule.
- 2.3.45: E=NakṣatraBase∧TemporalDerivative∧Lup(4.2.4)∧Locus; local A={3,7}. — Typed absence plus semantic role, rather than surface spelling, determines alternatives.
- 3.2.127: Sat(a) ⇔ a∈{Śatṛ,Śānac} within this local designation; Authorize(a,c) is separate. — Detach a referenced identifier from the conditions of an earlier operation when the text explicitly requires this.
- 4.4.125: E=SelectedWord(w,m)∧BrickLayingMantra(m,b)∧Brick(b)∧MatupBase; T=Yat + Luk(Matup); next rule changes Yat→Aṇ. — A selector can bind a component of a composite and a deletion target can be inherited separately from the output affix.
- 5.4.139: E=Bahuvrīhi∧Feminine∧ListedWholeFormDomain; T=(DeleteFinalA(Pāda), RequireṄīp). — Enumerate complete typed forms to restrict context; do not reduce the list to lexical stems or one operation.
- 6.4.129: For r∈[6.4.130,6.4.175], E_r=Bha(x)∧G_r(x); Visibility_6.4.22 is a separate relation. — Separate interval-scoped target inheritance from interval-scoped rule-relative visibility.
- 7.4.78: T(x)∈AttestedChoices(root,context); Vedic∧Ślu necessary local guard; not arbitrary {i,identity} for every root. — Represent bahula through qualified attestation, not an unrestricted Boolean toggle.
- 8.2.62: E=KvinAuthorizedForRoot(r)∧PadaFinal(target); actual affix can differ; T=VelarCorrespondent(target), subject to local exceptions. — Authorization provenance differs from actual operation selected; avoid overgeneralizing an inferred relation.

Finite comparison: 28 synthetic combinations, 23 agreements; not accuracy benchmark. Some combinations may be unreachable.

## E3-3518
- 1.3.44: G=Jñā ∧ DenialSense; Kāśikā additionally requires prefixed usage for this sense.
- 2.3.46: Local semantic scope: ExtraSentenceMeaning does not imply ExtraStemMeaning.
- 3.3.133: G=Hope∧QuicknessUpapada; A_local={लृट्}; CancelTransfer alone may leave लुट्.
- 4.1.137: E=Descendant∧((Rājan∧WholeDerivativeJāti)∨Śvaśura).
- 5.2.138: Marker(s)→Pada(base)→eligible nasal treatment; Actual phonetic output differs from instructional marker.
- 6.1.138: G=Kṛ∧Prefix∈P∧(Ornament∨Aggregation), P witness-dependent.
- 7.4.79: E=SanOfRoot∧AbhyāsaOfRoot∧FinalShortA.
- 8.2.63: A_local={velar branch, retroflex branch}; context controls final voicing.
Synthetic comparisons: {'3.3.133': {'agreements': 7, 'differences': 1}, '4.1.137': {'agreements': 7, 'differences': 1}, '7.4.79': {'agreements': 7, 'differences': 1}}

## E3-3522 — editorial local abstractions

- 1.3.45: G=Jñā ∧ ¬Karman; InstrumentPresent is not equivalent to KarmanPresent. — Distinguish semantic role from presence of an argument.
- 2.3.47: G=Addressed(x); Predicated(x) does not imply Addressed(x). — Distinguish addressee identification from predication.
- 3.1.143: A(aquatic)={ṇa}; A(celestial)={ac}; other domains not exhaustively enumerated. — Optionality is a context-indexed set, not a universal Boolean.
- 4.2.124: G=Vṛddha ∧ Locality ∧ (Janapada ∨ QualifiedBoundary); override cha locally. — A redundant-looking operand can resolve a later competing rule.
- 5.4.140: G=Bahuvrīhi ∧ PādaFinal ∧ (NumeralFirst ∨ SuFirst); delete final a. — Extend only the intended guard while preserving the target.
- 6.2.128: G=Tatpuruṣa ∧ MixtureSense ∧ Last∈{palala,sūpa,śāka}; accent initial(last). — Distinguish mixture relation from lexical membership and preserve constituent-level accent.
- 7.4.80: G=San ∧ UFinalAbhyāsa ∧ Next∈{pu,yaṇ,j} ∧ NextVowel∈{a,ā}. Inferred sthānivad scope limited to similar environment. — Inferred prerequisite visibility must retain the qualification that made the inference necessary.
- 8.2.64: G=RootFinalM ∧ PadaFinal; T(m)=n; V_8.2.7(T(s))=V_8.2.7(s) for this substitution. — A later output must not retroactively satisfy an earlier guard where invisibility is prescribed.
No implementation or benchmarks. Full audit pending.

## E3-3526
- 1.3.46: P=Jñā∧Prefix∈{sam,prati}; BM local combined E=(¬Karman∨P)∧¬(P∧Ādhyāna). — A semantic exclusion may need to reach multiple authorizations rather than only the nearest one.
- 2.3.48: Ā(w)=Address(w)∧FirstCaseEnding(w); not Ā(ending) alone. — Classification target (whole expression vs component) must be explicit.
- 3.2.128: G=Root∈{pūṅ,yaj}∧Present∧Agent; GenitiveBlock=Affix∈Range(3.2.124,3.2.135). — Distinguish independent construction from substitution and use typed ordered ranges of affix declarations.
- 4.3.131: G=GroupMember∧TasyaIdam; T=cha; Block(vuñ) alone insufficient if another default competes. — Explicit replacement must be tested for every competing authorization and semantic domain.
- 5.2.139: G=Possessive∧Base∈{tundi,vali,vaṭi}; authorize bha; keep separately sourced other options. — A common special operation can coexist with different baseline and alternative authorizations.
- 6.3.131: G=Mantra∧Matup∧Base∈{soma,aśva,indriya,viśvadevya}; final a→ā. — Preserve register and morphological provenance as independent guards.
- 7.4.81: G=ListedRoot∧San∧UFinalAbhyāsa∧Gap=1∧Yaṇ∧Avarṇa; A={i,retain}. — Represent bounded structural distance and distinguish new permission from optional relaxation.
- 8.2.65: G=RootFinalM∧Next∈{m,v}; T=m→n; PadaFinal not required. — Extend a boundary condition independently of operand type and operation.
All predicates editorial. 32 finite comparisons, not derivational tests. No implementation.

## E3-3530 — Local structural targeting and explicit restoration
2.3.48–49 contrast whole-word and affix-only designation. 6.4.130 restricts substitution to a constituent although eligibility is over a bha-class aṅga. 7.4.82 explicitly includes yaṅ-luk despite 1.1.63; the Bhāṣya raises a local nonblocking principle, not global priority. 3.3.134 explicitly defeats 3.3.133 in overlap. Models are editorial; no executable Sanskrit engine or benchmark.


## E3-3534
E3-3534: 4 new E3, 4 deeper examinations; 51 new candidate pairs; 32 finite model comparisons (28 agreements, 4 differences); full audits 0.
- 1.3.48: Vad ∧ JointUtterance ∧ ConventionalArticulateSpeaker — Conventional lexical class is narrower than a physical property.
- 2.3.50: Genitive(x) locally if ResidualRelation(x,y) ∧ IntendedAsRelation ∧ Dependent(x,y) — Distinguish world relations, intended role, and direction of grammatical encoding.
- 3.1.144: Grah ∧ DenotesHouseAgent → Ka; alternative Gṛhū route separately evaluated — A locative semantic qualification can constrain output meaning, not require an adjacent word.
- 4.1.138: Base=Kṣatra ∧ Descendant ∧ Jāti → LiteralAffix(gha) — Resolve a token by grammatical namespace; designation and literal affix differ.
- 5.2.140: LexicalID∈{AhamPride,Śubham} ∧ Possession → Yus — Disambiguate homographic lexical items before applying affix authorization.
- 6.1.139: Upa ∧ Kṛ ∧ (ImproveOrPreserve ∨ Modified ∨ SupplyUtterance) → SuṭBeforeK — One operation can serve distinct semantic functions, including preservation rather than increase.
- 7.4.83: YaṅOrLuk ∧ QualifiedVowel ∧ ¬KitAugment → Lengthen — Do not infer that an exception erases all general effects; preserve explicit exclusions and debate alternatives.
- 8.2.67: ListedQualifiedForm ∧ Vocative → ExceptionalLength; other outputs independently licensed — A declaration may be redundant for one operation but essential for a distinct missing effect.

Synthetic predicate comparisons only.

## E3-3538 — selective authorization and lexical plurality

4.2.125: InherentPlural is not SurfacePlural; api preserves earlier authorization. 7.4.84: explicit nīk after yaṅ-luk does not restore every yaṅ-dependent operation. 1.3.49: terminate joint-utterance guard, contrary to repository metadata. 3.2.129: independent cānaś is not a lakāra replacement. See local report and synthetic tests. No implementation.

## E3-3542 — class-relative adjacency and typed deletion
A temporal-nearness predicate tests the absence of an intervening event of the same class, not all intervening events (3.3.135). Negating a special authorization preserves temporal guards of defaults. 7.4.85 and 8.2.69 require rule-relative boundary and affix provenance. 4.3.132 has a surface-preserving derivation that must not be erased. These are editorial abstractions only.

## E3-3546
Distinct affix occurrences (4.4.127); selective guard termination (5.4.144); qualified different-basis visibility (6.4.131); lexical restriction and competing routes (3.1.145). Models are editorial; no implementation.
- 1.3.51: Ava ∧ RootID=tudādi-gṝ → Ā
- 2.3.53: Kṛ ∧ Enhancement ∧ Object ∧ ResidualIntention → Case6
- 3.1.145: SkilledAgent ∧ Root∈{nṛt,khan,rañj} → Ṣvun (Kāśikā); alternative set {nṛt,khan}
- 4.4.127: Brick ∧ VayasInMantra ∧ MūrdhanInSameMantra → ReplaceYatWithMatup
- 5.4.144: Bahuvrīhi ∧ Designation ∧ Danta ∧ First∈{Śyāva,Aroka} → {Datṛ,Danta}
- 6.4.131: Bha ∧ EndsIn(Vas∨Kvasu) → v→u; local Visible(131,64)=true
- 7.4.86: ListedRoot ∧ YaṅContext → Nuk; Daṃś ∧ YaṅLuk → NasalDelete (Kāśikā)
- 8.2.70: Vedic ∧ Stem∈{Amnas,Ūdhas,Avas} → {Ru,R}; other sets separately authorized

## E3-3550 — downstream exclusion as evidence of upstream domain
4.1.139–140: BareKula or qualified KulaFinal, not bare only. The negative structural guard in 4.1.140 is evidence for the wider domain in 4.1.139 in Kāśikā/Nyāsa. A compound member is not an arbitrary linear predecessor; bahuc is an affix, not a prior compound word. 2.3.54: abstract agent and residual representation independent. 7.4.87: ca includes both phal lexical identities; 7.4.88 reuses that group. 8.2.71: ubhayathā drawn locally, not propagated onwards. Editorial abstractions only.

## E3-3554 — selective conflict, structural operand and derived classes
3.3.136: expressed spatial boundary is not endpoint participation. 4.2.126: ActualCompoundFinal is not string suffix; Bahuc-prefixed Bahukaccha excluded locally. 6.2.131: qualified group derives from Yat-marked subset of Digādi; source variants unresolved. 7.4.88: para redirects target to root vowel rather than abhyāsa; later lengthening remains asiddha to earlier guṇa. 8.2.72: override edges are rule-pair-specific (ru defeated; cluster deletion and separately prescribed num retained). Evidence and operational precedence edges are not interchangeable. 2.3.55: identical genitive case may carry different compound/accents. All models editorial, not full derivations.

## E3-3558 local mathematical research

- 1.3.54: SamCar ∧ ExpressedInstrumental ∧ SemanticLink. Distinguish semantic role from actual grammatical expression.
- 2.3.56: ListedQualifiedForm ∧ HarmSense ∧ ResidualObject; HanPrefix ∈ {ni,pra,ni+pra,pra+ni}. Prefix order is irrelevant only in this evidenced local set; citation form may constrain morphology.
- 3.1.146: RootID=GaiSpeech ∧ SkilledAgent → Thakan. Semantic typing of derived output resolves homographic input references.
- 4.3.133: SchoolBase ∧ (Dharma ∨ Amnaya) → AddAṇ + DeleteIka. Coupled operations with independent provenance; minimize declarations only after equivalence of outputs and downstream effects.
- 5.4.147: Bahuvrihi ∧ Trikakuda ∧ NamedMountain → TerminalDeletion. Separate referent identity and descriptive properties.
- 6.3.133: R̥c ∧ Samhita ∧ QualifiedMember → Lengthen; for ta require ṄitBranch. Typed pratyāhāra and branch-specific marker guard; preserve textual register.
- 7.4.89: RootID∈CarPhal ∧ TInitialSuffix → U. Inherited conditions can be syntactically present but inoperative in a particular rule; distinguish local scope break from permanent termination.
- 8.2.73: PadaFinalS ∧ TipHistory ∧ Root≠As → D. Affix provenance can remain a guard after surface deletion; diagnostic example words are not required operands.

64 synthetic predicate comparisons; 8 differences. Not derivation validation.

## E3-3562
Outer operation invisibility in 6.4.132 is relative to inner guṇa; not blanket ordering. 7.4.90 distinguishes मूल from supplementary guard. 8.2.74 documents future-consumer motivation for explicit alternatives. See local tests.

## E3-3566
- 1.3.56: Strict=UpaYam ∧ MarriageAcceptance; broad=UpaYam ∧ Acceptance; Distinguish conventional lexical domain from productive extension in literary usage.
- 2.3.58: E=Div ∧ SharedSense ∧ Object; repository model adds Residual; Inheritance must distinguish actual object authorization from residual construal.
- 3.3.137: E=Future ∧ ExpressedTemporalLimit ∧ Nearer ∧ ¬(WholeDayNight ∨ UnitDayNight); Check typed properties of both operands in a partition, not merely the unit.
- 4.1.140: E=Kula ∧ Descendant ∧ ¬CompoundPredecessor; outputs={yat,ḍhakañ,kha}; A negative structural guard does not exclude every linear predecessor.
- 5.4.149: E=Bahuvrīhi ∧ PūrṇaFirst ∧ KākudaFinal; output={delete,retain}; Preserve both branches; a restriction on one lexical member does not alter other members.
- 6.1.141: E=Kir ∧ Prefix∈{Upa,Prati} ∧ HarmContext; A context guard may qualify the consequences of an action, rather than intrinsic lexical sense.
- 7.4.91: Eligible=ṚPenultimate ∧ YaṅLuk; choices={ruk,rik,rīk}; supplement separately; An additive operation can extend an existing set only in a specific historical state.
- 8.2.75: E=PadaFinalRootD ∧ SipHistory; choices={Ru,D}; NextGuard(D)=false; Track which inherited operation terminates at a consumer, independently of other inherited operands.

## E3-3570

- 1.3.57: NewDomain=ListedRoot∧San∧¬PriorLicense; total local authorization is union with prior license (before explicit exclusions) — Different roots can share a final operation but require different derivational pathways; track newly covered domain separately from pre-existing authorization.
- 2.3.59: If qualified div and prefixed: {GEN,ACC}; if qualified div and unprefixed: {GEN}; outside: no claim — Optionality can relax a prior obligatory result without changing lexical sense guards.
- 3.1.147: Local alternatives={Ṇyuṭ,Thakan}; downstream 3.1.148 inherits {Ṇyuṭ}, not union — Rule segmentation is semantically significant: downstream consumers may need one operation but not another.
- 4.2.127: E=(Member∧Country)∨NamedNonCountryExtension∨(Samudra∧BoatOrPerson)∨(Kula∧Sauvira), subject to residual senses — Lexical collection entries may carry individual semantic predicates, not just membership bits.
- 5.4.150: E=Bahuvrīhi∧HṛdayaFinal∧((Su∧Friend)∨(Dus∧Foe)) — Ordered correspondence is a relation of pairs, not Cartesian product of two sets.
- 6.2.132: E=Tatpuruṣa∧MalePredecessor∧PutraFinal∧¬Exception133; target=first syllable of putra — Role-based exceptions apply even to members of broader lexical/semantic class; target accent is constituent-relative.
- 7.4.92: E=YaṅLuk∧ShortṚFinal(Aṅga); alternatives={Ruk,Rik,Rīk} — A seemingly redundant technical qualifier can identify which of multiple candidate structures is being tested.
- 8.2.76: E=Root∧PadaFinal∧End∈{r,v}∧Ik(Penult); next rule adds HalFollowing — A declaration can contain an operand not instantiated locally but needed by downstream consumers.
No implementation authorization.


## E3-3574: local countermodels

- 1.3.58: BlockedLicense = (anu+jñā+san) ∧ source=1.3.57; retain independent license
- 2.3.60: E=DivSharedSense∧Object∧Brahmana∧Unprefixed (new domain)
- 3.2.132: E=Su∧PressingPartOfSacrifice∧PrincipalAgent
- 4.3.134: ResolveAffixes(Modification)=DefaultAṇ plus applicable specific rules, not earlier śaiṣika set by default
- 5.4.151: E=Bahuvrīhi∧Member∧(¬InflectedEntry∨Singular); else optional remainder if qualified
- 6.3.134: E=Mantra∧Saṃhitā∧IkFinal∧ParticleSuñ; lengthen ik
- 7.4.93: E=Light∧CausativeCaṅ∧¬OtherAkDeletion; transfer only selected effects with own guards
- 8.2.77: E=Root∧FinalRV∧IkPenultimate∧FollowingHal

64 synthetic comparisons, 55 agreements, 9 differences. Not empirical derivations; some combinations may not be linguistically reachable.


## E3-3578 — local research additions
- 1.3.59: Block = śru ∧ san ∧ prefix_link(root,prati_or_āṅ); Lexical sequence is insufficient; relation target controls eligibility
- 2.3.61: G = Imperative ∧ EdibleHavis ∧ DeityRecipient ∧ ¬PrasthitaQualifier; Role, operand type and explicit qualification jointly constrain case; preserve supplementary scope
- 3.3.138: E = Future ∧ ExplicitLimit ∧ TemporalPartition ∧ Farther ∧ ¬DayNightRelation; O={lṛṭ,luṭ}; Changing a partition selector need not change other inherited guards
- 4.4.129: O_primary={ña,yat}; O_supp={luk}; preserve source tags; A visible unmodified base may be the outcome of a separate deletion pathway
- 5.4.152: E = Bahuvrīhi ∧ InFinal ∧ FeminineCompound; required kap; Structural suffix membership can include meaningful and nonmeaningful instances
- 6.4.133: E = ListedStem ∧ Bha ∧ ¬Taddhita ∧ CurrentAnFinal; A later declaration can qualify earlier operation; current structure may override historical identity
- 7.4.94: E = LightAbhyāsa ∧ QualifiedCaṅEnvironment ∧ NoDisqualifyingDeletion; Sanvat is not a causal prerequisite; Shared predicates do not imply one operation depends on the other
- 8.2.78: E = Root ∧ VisiblePenultimateRV ∧ FollowingHal ∧ PrecedingIk; A visible consonant pattern can be unavailable to a specific consumer; choose documented exception basis
Editorial abstractions; not implementation or full validation.

## E3-3582 — Prospective guards, constituent targeting, qualified default restoration

- 1.3.60: E = Sad ∧ PlannedŚit. A guard may refer to a future licensed affix without asserting its current existence.

- 2.3.62: E = Vedic ∧ DativeSense ∧ AttestedLicense; reverse direction separate. Model case form and semantic role separately, and preserve text-specific attestations.

- 3.1.148: E = HāLexicalID ∧ AgentType∈{Rice,Time}. Disambiguate multiple lexical identities and distinguish output semantic constraint from co-occurring input.

- 4.1.141: O={añ,khañ,kha} when Mahākula∧Descendant; fallback provenance retained. Explicit option can preserve a default that would not automatically reappear.

- 5.4.153: E = Bahuvrīhi ∧ (Nadī(FinalConstituent) ∨ RFinal(FinalConstituent)). Check operand structure, not the final rendered string or self-invalidating postcondition.

- 6.1.142: Suṭ = ApaKir ∧ Animal ∧ Scratch ∧ Purpose (supplemented); pada separately qualified. Shared context need not license the same set of effects; preserve action, agent, purpose and authorization provenance.

- 7.4.95: E = ListedRoot ∧ CausativeCaṅ (remaining guards pending); output a(short). A substitution can also prohibit a later otherwise authorized transformation of that value.

- 8.2.79: Block = EligibleLength ∧ ((Bha∧RVFinal) ∨ KurShape ∨ ChurShape). A negative guard can match derived operand shape instead of broad lexical identity.

64 finite comparisons, 11 differences; deliberately simplified hypotheses, not accuracy tests.


## E3-3586

- 1.3.61: E = Mṛṅ ∧ (Luṅ ∨ Liṅ ∨ Śit). An apparently redundant positive prescription may restrict an existing authorization.
- 2.3.63: E = Yaj ∧ Instrument ∧ Vedic; distribution is attestation-sensitive. Separate semantic role from case representation and register.
- 3.2.133: E = Arh ∧ Praise. Lexical meaning and evaluative use are independently qualified.
- 4.2.128: E = CommonNagara ∧ (Censure ∨ Skill) ∧ ApplicableTaddhitaSense. Same spelling can belong to common-class and proper-name collections; guard may qualify output meaning.
- 5.4.154: E = Bahuvrīhi ∧ ¬∃r ApplicablePriorSamāsānta(r,x); O={kap, retain}. Compute fallback from the union of applicable domains, not absence of one operation or absence of a token.
- 6.2.133: Block = E132 ∧ SemanticClassMatch(predecessor); match includes synonyms and qualified instances. Semantic classes require scoped expansion, not string matching or unlimited relation closure.
- 7.4.96: E = Root∈{Veṣṭ,Ceṣṭ} ∧ CausativeCaṅ; O={a,ordinary i}. Optional branches can be authorized where a superficially related earlier operation is unavailable.
- 8.2.80: For eligible target t after selected d: T(d,t)=(m,u_len(t)); alternatives for multiple d sites unresolved. A coupled operation can target an internal position rather than default final segment; explicit exclusions reveal domain beyond final position.

Models editorial; synthetic tests not grammatical validation.

## E3-3590 mathematical distinctions

- 1.3.62: E=San ∧ ActiveBaseLicense ∧ PreservedCause. Transfer the reason for eligibility, not the resulting status.
- 2.3.64: E=ExpressedFrequency ∧ TemporalLocus ∧ ResidualIntent. Inheritance can resume after a gap; expression is not inference.
- 3.3.139: E=Future ∧ LiṅContext ∧ ActionNonrealization. Separate failure of an event from failure of its eligibility relation.
- 4.3.135: E=GenitiveLink ∧ (Modification ∨ (ListedClass ∧ Part)). A shared downstream scope can depend on input class.
- 5.4.155: Block=Name ∧ License154. A fallback prohibition need not prohibit the same operation from other licenses.
- 6.3.135: E=FiniteVerb ∧ VowelCount2 ∧ FinalA ∧ QualifiedVerse ∧ Saṃhitā. Separate textual register from corpus identity and count vowels, not glyphs.
- 7.4.97: O={ī,a} if Gaṇ ∧ CausativeCaṅ. An exception can directly license effects whose usual guards fail.
- 8.2.81: E=Adas ∧ EAfterD ∧ PluralMeaning; T(d,e)=(m,ī). Semantic plurality can remain relevant after its affix is no longer independently visible.

64 finite synthetic comparisons; not derivation validation.

## E3-3594
- 1.3.63: E=Ām ∧ KṛAux ∧ BaseMiddle. One declaration can simultaneously authorize and restrict; auxiliary range is distinct from target range.
- 2.3.65: E=Kṛt ∧ (Agent∨Object) ∧ Unexpressed. Re-declaration can terminate inherited context; distinguish generic and specific participant expression.
- 3.1.149: E=ListedRoot ∧ SkillfulAction. A correlated observable (repetition) is not equivalent to the intended semantic qualification.
- 4.4.130: O={yat,kha} if Ojas ∧ Possessive ∧ Day ∧ Vedic. Explicit repetition can disambiguate two candidate antecedents, not merely add verbosity.
- 5.4.156: BlockKap=Bahuvrīhi ∧ ĪyasFinal ∧ AnyKapLicense. Prohibition breadth is determined by active inherited qualification, not by a universal nearest-rule policy.
- 6.4.134: E=Bha ∧ AnConstituent; delete a at index belonging to an. Structural addressing prevents whole-stem over-deletion.
- 7.1.1: T(yu)=ana; T(vu)=aka iff QualifiedAffix ∧ NasalFeature. Typed affix identity and retained instructional feature distinguish identical written tokens.
- 8.2.82: T(v_last)=(duration=3 mātrā, pitch=udātta) iff downstream licensed. Scope declaration can carry several independent attributes and address an internal vowel.

64 synthetic finite comparisons; 11 differences. Not derivation validation.

## E3-3598
- 1.3.64: E0=YujJoin ∧ PraOrUpa ∧ ¬RitualVessel; Ealt=YujJoin ∧ (VowelInitial∨VowelFinal) ∧ ¬RitualVessel. Examples can denote a feature-defined class; alternative extensions are not original text.
- 2.3.66: BlockAgentGen(h)=AgentEligible(h) ∧ ObjectEligible(h) ∧ ¬Exception(h). A collision is scoped to a shared governing operand, not all occurrences in the sentence.
- 3.2.134: Scope(r)=3.2.134≤r≤3.2.177; E=Scope∧(Habit∨Duty∨Skill)∧LocalGuard. Inclusive bounded scope with independent semantic predicates.
- 4.1.142: O={Ḍhak,Kha} if Duṣkula∧Descendant. Inherited optionality is an explicit authorization, not a generic fallback.
- 5.4.157: BlockKap=Bahuvrīhi∧BhrātṛFinal∧Praised. Semantic exception operates on a particular kinship constituent.
- 6.1.143: E=CorianderKind; Gender and Number not guards. Surface inflection of a quoted example need not restrict class eligibility.
- 7.1.2: T(p)=M(p) iff AffixInitial(p)∧QualifiedAffix(p); M ordered five-pair map. A replacement may need to be treated as if present at instruction time for a later attribute.
- 8.2.83: E=ReturnGreeting∧HistoricalDomain∧LinkedNameOrGotra∧FinalPosition. Cross-utterance identity and communicative act constrain prosody; historical social restrictions not generalized.

80 finite comparisons; 16 differences. Not empirical validation.


## E3-3602 — local models
- 1.3.65: E=Kṣṇu ∧ Sam; independent of transitivity — Rule consolidation must preserve domain differences
- 2.3.67: E=Kta ∧ PresentDenotation ∧ Unexpressed; supplementary and residual paths separately evaluated — Contextual time, denoted time and role construal are independent
- 3.3.140: E140=Past ∧ LiṅContext ∧ Nonrealized; E139∨E140 retains both time domains — Extend one guard without dropping the other conditions
- 4.2.129: E0=ForestBase∧Human; Es=ForestBase∧ListedExtension; optional iff Dung in this account — An optional qualification can be distributed selectively among inherited consumers
- 5.4.158: BlockKap=Bahuvrīhi∧ṚFinal∧Vedic — A register-qualified prohibition can override a structural authorization
- 6.2.134: E=Tatpuruṣa∧Member∧GenitivePredecessor∧¬LivingPredecessor — Lexical group, semantic class, relation and accent target must be independently retained
- 7.1.3: E=Jh∧AffixMember; initial position not required — Selective inheritance can operate within a compound declaration; preserve ownership and accent dependencies
- 8.2.84: E=Address∧ExtraEffort∧FinalAddress; T(ṭi)=(3,udātta); remainder ekashruti in Nyāsa account — Functional thresholds may be context-relative; apparently incompatible attributes can coexist on disjoint targets
Finite comparisons: 64; agreements 55. Synthetic, not derivations.


## E3-3606 — local abstractions

- 1.3.66: E=RudhadiBhuj AND NOT Protection — Negated meaning can identify a lexical entry as well as restrict its senses
- 2.3.68: E=LocativeKta AND UnexpressedRole; output per role — Conflict rules must address authorization provenance, not only shared target
- 3.1.150: E=Root AND WishContext; Denotation=Agent — A contextual semantic guard need not become the output meaning
- 4.3.136: E=Group AND (Modification OR (Part AND SourceClass)); result=aṇ — Explicit value can stabilize output against multiple competing defaults
- 5.4.159: Block=Bahuvrihi AND ListedFinal AND BodyPart — Homographic constituent must be typed by relation and meaning
- 6.3.136: E=Particle AND QualifiedVerse AND Samhita; local only — Change operand type without blindly carrying earlier structural constraints
- 7.1.4: For qualified jh: jus if J; else at if Abhyasta; else anta (other exceptions omitted) — Avoid irreversible default rewrites before qualified exception resolution
- 8.2.85: E=QualifiedHaiHeUse; Target=ParticleOccurrence regardless of edge — Explicit target declaration can override positional default without discarding other attributes

All models provisional; no implementation.

## E3-3610
- 1.3.67: E=Causative AND SameAction AND SameParticipant AND ObjectToAgent AND NOT Adhyana — Relational identity across grammatical states, not merely role labels
- 2.3.69: Block=License65 AND InListedGroup AND NOT QualifiedException — A technical abbreviation may refer to a span of rules, not the literal suffix alone
- 3.2.135: E=Root AND Agent AND (Habit OR Duty OR Skill); supplementary=Unprefixed AND RitualOfficiant — Surface-equivalent derivatives may have distinct accent and case consequences
- 4.4.131: E=Initial(Vesa OR Yasas) AND Final(Bhaga) AND Possessive — Two boundary predicates on the same compound, not unordered membership
- 5.4.160: E=ListedCompound AND QualifiedTextileSense; output=PrescribedForm — Lexicalized exception can preserve output while explanations of license provenance differ
- 6.4.135: E=Bha AND Aṇ AND ListedStructure; override=AlLopa — An exception to a compound preservation policy may reinstate one effect, not all
- 7.1.5: E=Middle AND NonAFinalAfterVikarana AND AdjacentJh — An augment may preserve adjacency of the whole while interrupting adjacency of its component
- 8.2.86: Targets={i:Heavy(i) AND NOT R(i)}; choose singleton or none where licensed — Optional alternatives over positions are not independent simultaneous switches


## E3-3613 — mathematical abstractions

- 1.3.68: E = ListedRoot AND Nic AND AgentCausesRelevantAffect — Distinguish direct causal role from mere instrument.
- 2.3.70: Block = (aka AND FutureLicense) OR (in AND (FutureMeaning OR DebtMeaning)) — Asymmetric relation and origin-qualified eligibility, not ordered zip or Cartesian product.
- 3.3.141: E = (142 <= n < 152) AND Past AND LiṅTrigger AND Nonrealized — Explicit open endpoint; compare inclusive 3.2.134.
- 4.1.143: E = SvasṛLexicalBase AND Descendant; O = cha — Keep exception authorization and downstream affix substitution separate.
- 5.1.1: E = PriorToPurchaseMeaning AND LocalGuard; DefaultCha unless applicable overriding authorization — Type a scope endpoint as semantic, affix, base or other category; not merely an integer.
- 6.1.144: E = QualifiedFormation AND IntendedUninterruptedAction — Represent continuity of event sequence, not merely plurality or repeated discrete action.
- 7.1.6: E = Śīṅ AND AtFromJh AND NOT YaṅLuk; T(at) = r+at — Attach augmentation to a derived object, not original operand, and preserve qualified constituent membership.
- 8.2.87: E = OmToken AND InitiatingUse; T(vowel) = Pluta — Distinguish speech-act use from quotation/mention even at same position.

80 finite cases; 65 agreements, 15 differences; not grammatical reachability or benchmarks.


## E3-3616
- 1.3.69: E = listed_root AND causative AND deception; Sense-conditioned rather than dictionary-gloss-only authorization
- 2.3.71: E = kṛtya AND unexpressed_agent AND NOT simultaneous_restriction; Mutually exclusive branch eligibility must not be pooled into a conflict
- 3.2.136: E = listed_configuration AND agent AND (habit OR duty OR skill); A list may contain heterogeneous entry types: root alone or root with compulsory prefix
- 4.2.131: E = region in {Madra,Vṛji} AND śaiṣika; A wording choice can provide indirect evidence for a separate rule; mark jñāpaka edges distinctly
- 5.1.2: NabhaRewrite = nabhi AND gavādi_license; Yat = prior_purchase AND (u_final OR gavādi_member); Identical affix selected by different rules can trigger different coupled transformations
- 6.2.135: E = tatpuruṣa AND nonliving_genitive AND final_member_of_six; A counted cross-rule reference selects constituents, not whole earlier rules
- 7.1.7: E = vid_jñāne AND qualified_at AND NOT yaṅ_luk; choices {ruṭ,none}; Adjacency cannot substitute for lexical and derivational identity
- 8.2.88: E = ye_token AND designated_formula AND actual_ritual_use; Lexical token, formula identity and usage context are separate


## E3-3619 — 2026-12-19

- 1.3.70: E=causative AND (divadi_li OR kryadi_li) AND qualified_sense. Different lexical identities may become equivalent for a specific downstream guard.
- 2.3.72: E=residual AND independent_similarity AND NOT excluded_lexeme; O={3,6} if E. A repeated qualifier can control what a subsequent reference inherits.
- 3.3.142: E=censure AND api_or_jatu; output=LAT; alternate explanation incomplete_action. Morphological tense need not uniquely encode chronological time; retain competing traditional rationales.
- 4.3.137: E=k_penultimate AND (modification OR (part AND qualified_class)). Feature-defined exception can override more than one later competing rule.
- 5.1.3: E=kambala AND designation AND pre_purchase; YAT_license -> accent_eligible. A rule redundant at spelling level may be necessary for downstream prosody.
- 6.3.137: E=qualified_attestation AND NOT already_prescribed (alternative Kāśikā reading); no general unobserved extension. A rule can authorize attested residual cases rather than generate arbitrary forms; negative marker changes guard polarity.
- 7.1.8: E=vedic AND qualified_attestation; O includes RU when licensed; guṇa exclusion local. Bahula may include both omission and extension; it is not a single uniform optional flag.
- 8.2.89: T(x)=prefix_before_last_vowel(x)+praṇava; if qualified ritual use. Replacement extent follows declared target, not replacement length or last codepoint.

96 synthetic comparisons, 85 agreements, 11 differences. Alternative models are editorial, not accuracy measurements.


## E3-3622 (editorial mathematical hypotheses only)

- 1.3.71: E = causative_kṛ ∧ mithyā ∧ repeated; suppress_repetition_doubling if repetition already conveyed by this license. An operation may convey a feature and thereby remove the need for a second exponent.
- 2.3.73: if blessing ∧ listed_meaning ∧ residual: {DAT,GEN}; otherwise no local addition. One conjunction selects an inherited option operator, not an adjacent case operation.
- 3.2.137: E=causative ∧ Vedic ∧ agent ∧ (habit ∨ duty ∨ skill); ay rather than deletion in qualified environment. Register-qualified extension may change root domain without discarding inherited semantics.
- 4.4.132: Local relation = {veśobhaga,yaśobhaga} × {yal,kha}; inheritance to 4.4.133 carries kha not yal. Rule division controls both pairing semantics and downstream inheritance.
- 5.1.4: if exact_havis: {yat}; elif eligible_apupa_or_offering ∧ domain: {yat,default}; else no local license. A lexical label can denote a literal member in one rule and its semantic subclasses in another.
- 6.4.136: E=bha ∧ an_constituent ∧ (ṅi ∨ śī_7.1.19); outcomes={delete_a,retain_a}. An affix label is insufficient without the designation and provenance that make the host eligible.
- 7.1.9: From (a,bhis): A→(a,ais); E→(e,bhis); A eligible also after E by local bhūtapūrva account; E ineligible after A. Compare applicability before and after competing transformations, and qualify historical-state access.
- 8.2.90: E=actual_ritual ∧ yājyā ∧ sentence_index=last ∧ ṭi_vowel; one target per qualified mantra. Hierarchical finality is not token-local finality.

104 comparisons; 87 agreements, 17 differences. No runtime or reachability claim.

# E3-3625 supplement
- 1.3.72: Marked ∧ PrimaryGoalAgent (not AnyBenefit); Separate intended primary beneficiary from incidental reward; distinguish marker identity from derived spelling
- 2.4.1: AgreementNumber = singular if one aggregate; member count does not set agreement; Separate aggregate cardinality from member cardinality and syntactic agreement
- 3.3.143: Outputs = Baseline(time) ∪ {liṅ, laṭ} if Katham ∧ Censure; conditional rules separately; Distinguish preservation of existing alternatives from creation of new ones
- 4.1.144: AffixChoices={vyat,cha}; vyat.t → svarita under 6.1.185 subject to exceptions; Preserve marker-linked accent effect even after marker deletion
- 5.1.5: Benefit(x,y) → dispatch qualified affix licenses; not constant छ; Separate semantic relation declaration from affix-selection policies
- 6.1.145: E=Frequented ∨ (Unfrequented ∧ NegativeFormation) ∨ Measure; unfrequented does not require possible use; Distinguish complement within feasible domain from explicit extension to impossible domain; measure relation independent of denotation
- 7.1.10: Change = licensed Vedic attestation, else baseline rule 7.1.9; not universal two-way choice; Register-specific extension and suppression are independent of free optionality
- 8.2.91: E=RitualUse ∧ (ListedFormula ∨ CommentaryLicensedEquivalent); target initial vowel of formula; Functional equivalence of ritual expressions can extend literal enumeration; separate source layer
Provisional abstractions only; no implementation authorized.


## E3-3628
- 1.3.73: E=Vad ∧ Apa ∧ AgentIntendedResult; Selectively inherit semantic guard but not prior lexical marker qualification
- 2.4.2: E=Dvandva ∧ Collective ∧ ∃c ∀m Member(m,c); Distribute a shared qualifier over classes, not over a union of mixed operands
- 3.2.138: E=Bhū ∧ Vedic ∧ SemanticDomain; supplemental Bhraj separately; Rule division prevents inherited operand leakage; च can mark supplemental authorization
- 4.2.132: E=Place ∧ KPenultimate ∧ ResidualSense; output aṇ; Explicit output can resolve nested competing exceptions; do not infer fallback restoration
- 5.1.6: E=ConventionalBodyPart ∧ BeneficialTo; yat; NabhaRewrite only via GavādiLicense; Conventional semantic class outranks merely etymological resemblance; preserve authorization provenance
- 6.2.136: E=Tatpuruṣa ∧ FinalKuṇḍa ∧ ForestSense; Same lexical surface can have different sense-qualified accent operation
- 7.1.11: Block=IdamOrAdas ∧ ¬KAugmented; ApplyAis=Baseline ∧ ¬Block; Insertion may preserve identity; distinguish local exclusion from global restriction
- 8.2.92: E=Ritual ∧ DesignatedCommand; Targets={first,next qualified vowel}; Explicit adjacent target group can select more than one position; ritual function qualifies lexical formula
Provisional only; no implementation.


## E3-3631
- 1.3.74: E=NicDerived ∧ AgentIntendedResult ∧ DomainInterpretation; compare inclusion/exclusion of Curādi; Derived root class and license provenance remain separate; disputed applicability is explicit
- 2.4.3: E_base=SchoolDvandva ∧ PriorKnowledge; E_supp=E_base ∧ SthaOrI ∧ Adyatani; Epistemic state is a grammatical guard; distinguish original authorization and supplementary restrictions
- 3.3.144: E=KimDerivative ∧ Censure; O={liṅ,lṛṭ}; conditional lṛṅ branch governed by time/nonrealization; Explicit selection of one antecedent excludes another; local option operators can terminate
- 4.3.138: E=ListedBase ∧ Modification; O={aṇ, coupled ṣuk}; Affix and augment form a provenance-qualified compound authorization, not independent toggles
- 5.1.7: E_yat=ListedIdentity ∧ Beneficiary ∧ Expressible_yat; E_cha=DefaultEligible ∧ Expressible_cha; phrase if neither; Semantic expressibility is a precondition for fallback; no total function from meaning to single word
- 6.3.138: E=ReducedAñc ∧ AdjacentQualifiedVowel; in local competition suppress yaṇ if it defeats the specific lengthening; Explicit rule purpose and positional constraint can defeat a default scheduling heuristic
- 7.1.12: Map=[ṭā→ina,ṅasi→āt,ṅas→sya]; alternative n/at pathways separate; compare ordinary vs diagnostic atijaras; Identical ordinary outputs do not prove equivalent rule systems; choose distinguishing cases
- 8.2.93: E=Hi ∧ AnswerToQuestion; Choices={ordinary,pluta} if E; Speech-act link to prior question is an eligibility condition, not token adjacency alone
96 synthetic comparisons; 83 agreements; 13 differences. No implementation.


## E3-3634

- 1.3.75: Yam ∧ PrefixListed ∧ AgentResult ∧ ¬Grantha. Overlap of domains can extend transitive coverage without erasing earlier licenses
- 2.4.4: Dvandva ∧ YajurvedicRiteMembers ∧ NonNeuterMembers. A predicate on constituents must not be applied to the aggregate output
- 3.2.139: E=ListedRoot ∧ Agent ∧ (Habit ∨ Duty ∨ Skill); effect vector depends on marker interpretation. Marker equivalence is operation-relative, not globally interchangeable
- 4.4.133: Vedic ∧ Ancestors ∧ MadeBy; O={ina,ya,kha} for ina reading. Textual variants can alter affix identity and downstream inflection
- 5.1.8: Beneficial ∧ (AjaMasc ∨ AjaFem ∨ Avi). Lexical recognition can extend to gender-qualified stem while preserving gender semantics
- 6.4.137: Block=Bha ∧ An ∧ Cluster ∧ FinalVOrM. Structural suffix-of-cluster qualification cannot be replaced by membership or last-character test
- 7.1.13: ShortAFinal ∧ DativeSingularAffix. Homographic technical references need grammatical type resolution; general adjacency heuristic can be non-universal
- 8.2.94: Rebuttal ∧ SubsequentChallenge ∧ QualifiedFinalTarget. Discourse sequence and explicit optionality endpoint matter

All models provisional.


# E3-3637

8 records; 3 E1→E3 and 5 deeper; 47 new candidate edges; 92 abstract comparisons (79 agreements). 3637 E3; 346 E1; zero complete audits. R1–R4 and implementation freeze retained; independent re-audit not done.

- 1.3.76: Jna ∧ ¬Prefix ∧ AgentResult. Negative prefix guard does not eliminate independent authorizations.
- 2.4.5: Dvandva ∧ StudyBased ∧ CloseStudy. Proximity must be typed by its cause, not merely a shared category.
- 3.3.145: (Disbelief ∨ Intolerance) ∧ (Kim ∨ NonKim) ⇒ {Liṅ,Lṛṭ}. Nonstandard ordering can serve as evidence against zipped correspondence.
- 4.1.145: K: B ∧ Enemy; MB direct: B ∧ Enemy ∧ Descendant; analogical use separate. Equivalent surface strings can have disputed direct/figurative authorization provenance.
- 5.1.9: Beneficiary ∧ (Atman ∨ (Visvajana ∧ Karmadharaya) ∨ (FinalBhoga ∧ BodySense)). Scope of a qualifier is not automatically distributed across a list.
- 6.1.146: AngPada ∧ SubsistencePlace ⇒ Suṭ. Same segmental input can require different transformations by semantic relation.
- 7.1.14: Afinal ∧ Sarvanama ∧ DativeNge. Compare scope and eligibility destruction independently of persistence-based priority.
- 8.2.95: Rebuke ∧ RepeatedVocative ⇒ exactly one pluta target under supplementary account. Exclusive target selection distinguishes exactly-one from independent per-target optionality.


## E3-3640 local refinements
- 1.3.77: Distinguish semantic information source from semantic value; resolve ordinary vs technical term by context Model: E = FiveRuleDomain AND AgentResult AND AccompanyingWordSignalsResult
- 2.4.6: Type membership does not imply type-level reference; preserve discourse referent and constituent count Model: E = Dvandva AND NonlivingSubstanceKind AND GenericIntent AND ConstituentCount>2 (last condition Nyāsa)
- 3.2.140: Preserve instructional marker separately from its surface deletion; root qualification is not affix qualification Model: E = ListedRoot AND HabitualDomain; AddKnu; marker(k) preserved for downstream guards
- 4.2.133: A declaration may be redundant locally but essential to downstream membership inheritance Model: E133 = Listed AND PlaceSense; E134 = Listed AND PersonOrResident; membership can be useful even if E133 adds no new outcome
- 5.1.10: Optionality applies to specific operand, not entire ordered relation; distinguish original and supplementary domains Model: Original R={(sarva,ṇa),(puruṣa,ḍhañ)}; Supplement sarva alternatives; disputed puruṣa-beneficiary guard
- 6.2.137: Accent preservation is an identity operation over stored lexical property, distinct from recomputing accent; meaning-based target selection Model: E = Tatpurusha AND FinalDenotesBhagala; AccentOut = LexicalAccent(final)
- 7.1.15: Unusual ordering is not universally a signal to suppress ordered mapping; require local commentary Model: E = AFinal AND Pronoun; R={(ṅasi,smāt),(ṅi,smin)}
- 8.2.96: An unfinished semantic obligation is a state property, not merely adjacency; indirect evidence must retain provenance Model: E = AngaParticle AND FiniteVerb AND AwaitsFurtherMeaning AND Rebuke


# E3-3643

1.3.78: PureAgent AND NOT PriorQualifiedAtmanepada (local default, not global final result). Complement over qualified states, not a fixed root list

2.4.7: DifferentGender AND (AllRiver OR AllEligibleRegionCity) AND NOT AnyVillage. Typed complement plus existential exclusion; distinguish technical from ordinary category

3.3.146: (Disbelief OR Intolerance) AND (JointKimKila OR Astyartha) -> {LRT}. Composite expression as indivisible eligibility unit; suppress dependent rule when trigger is absent

4.3.139: UFinal AND (Modification OR (Part AND QualifiedClass)). Preserve independent rule guards even when outcomes overlap

5.1.11: ListedBase AND Beneficiary; MarkerEffects={accent; vṛddhi if applicable; downstream gender-change block if applicable}. Redundant surface effect may retain independent downstream grammatical significance

6.3.139: If eligible lengthening, output long; in competing branch disable defeated shortening; alternative domain excludes shortening ab initio. Conflict resolution may require history, not just current surface state

7.1.16: InFirstNine AND PronounInSense AND AFinal AND TargetCase -> optional ordered substitute. Bounded ordered enumeration plus provenance and semantic guard

8.2.97: DirectFormDeliberation OR MeaningDeliberation -> qualified pluta target. Semantic relation can qualify an utterance indirectly

Synthetic results only; competing models are editorial.

# E3-3646
- 1.3.79: Residual competing A authorization vs local defeat, when all four flags true.
- 2.4.8: Kind-only vs collective-intent guard.
- 3.2.141: Simplified unwanted u-dependent operation vs pronunciation-only interpretation; not a complete Bhāṣya model.
- 4.1.146: Membership from either witness tested independently.
- 5.1.12: Material-only vs material plus specific intent.
- 6.4.138: Rejected generic vowel-final target vs reduced añc target; synthetic flags not necessarily reachable.
- 7.1.17: Local-only length relevance vs later-neuter consumer also relevant.
- 8.2.98: All deliberated utterances vs only first in ordinary speech.
76 synthetic cases; 66 agree.


## E3-3649

- 1.3.80: Kṣip ∧ prefix∈{abhi,prati,ati} ∧ pureAgent → P — Root identity and prefix and genuine-agent condition are independent predicates
- 2.4.9: if Dvandva ∧ permanentEnmity: {singular}; else if qualified animal/bird optional domain: {singular,ordinary} — A lexical particle can delimit the output set without universal reversal of rule order
- 3.3.147: (Disbelief∨Intolerance) ∧ (Jātu∨Yad∨qualified supplementary Yadā/Yadi) → liṅ; separate lṛṅ rule for nonrealization — Exception targets a particular alternative, not the whole inherited authorization set
- 4.2.134: Kacchādi(x) ∧ JātādiRelation ∧ (Human(y)∨InHuman(y,h)) → vuñ — Typed relation to a person differs from residence in a place
- 5.1.13: ((Chadis∨Bali)∧Material∧Intended)∨(Upadhi∧OwnSense) → ḍhañ — Shared affix does not imply shared semantic relation; a lexical branch may override the inherited condition
- 6.1.147: ĀCarYat ∧ WonderOf(qualifiedPropertyOrEvent) → suṭ; not merely Impermanent(entity) — Qualify the semantic referent (property/event), not automatically its bearer
- 7.1.18: ĀpFinal ∧ Target∈{au,auṭ} → śī — A technical designation may group two distinct affixes without collapsing their identities or propagating its spelling as metadata
- 8.2.99: Bhāṣā ∧ (Assent∨Assertion∨ListeningOrientation) → Pluta(Ti(sentence)) — A semantic qualifier can select multiple discourse acts; the target is a sentence boundary, not every word
Synthetic tests only.


## E3-3652

- 1.3.81: Vah ∧ Pra ∧ Agent. Prefix-qualified exception to an otherwise licensed ending
- 2.4.10: Dvandva ∧ HistoricalCategory ∧ HistoricalQualification. A qualifier limits a category; documentary model only
- 3.2.142: Eligible = SemanticDomain AND member(prefixed-root, lexical-entry); entry set varies by listed item. A list of surface forms is not a uniform lexical selector; distinguish one-entry and multi-entry matching
- 4.3.140: E = InitialAnudatta(qualified base at relevant stage) ∧ semantic relation; stage is unresolved globally. Property query must specify grammatical object and stage, not just final string
- 5.1.14: Overlap(5.1.14,5.1.15) ⇒ earlier 5.1.14 locally. Conflict precedence may be local and earlier-rule favoring
- 6.2.138: E = Shiti ∧ Bahuvrihi ∧ AlwaysAtMostTwoVowels(final) ∧ NotBhasad; preserve original accent. A condition on invariant lexical/derivational properties is not equivalent to a snapshot test
- 7.1.19: Neuter ∧ Dual ⇒ śī; deletion blocked on relevant branch, explanation disputed. Same outcome can have competing textual licensing mechanisms
- 8.2.100: QuestionFinal OR Praised ⇒ local low-accent pluta; separate nonterminal branch. Length and accent are separate properties, and target scope is rule-specific

Provisional local models; no implementation authorization.


## E3-3655 — local research only
- 1.3.82: Homographic roots and alternative segmentation require independent guards. E=Pari ∧ Agent ∧ (DivādiMṛṣ ∨ CurādiMṛṣWithoutṆic); alternate vāh split separate.
- 2.4.11: Form-specific exceptions must not be generalized to all equivalent realizations. E=ListedRealization ∧ Dvandva; not merely SameConstituents.
- 3.3.148: Separate declarations with same local result can preserve different downstream scope. E=(YacCa ∨ Yatra) ∧ (Disbelief ∨ Intolerance); subsequent context inherits only lexical pair; lṛṅ guard independent.
- 4.4.134: Case morphology is evidence of the semantic role and must not be erased before rule interpretation. E=Vedic ∧ ApBase ∧ InstrumentalRelation ∧ Prepared.
- 5.1.15: Genitive versus ablative ambiguity changes operand direction. E=LeatherMaterial ∧ ProductBase ∧ IntendedFor ∧ ¬FootwearException.
- 6.4.139: Exception overrides operation while inheriting target identity and scope. E=Ud ∧ ReducedAñc ∧ Bha ∧ ATarget; output ī if E.
- 7.1.20: Identically spelled affixes require distinct technical identities. E=Neuter ∧ SupAffix ∧ (Jas ∨ Shas).
- 8.2.101: Trigger, semantic interpretation, and operation target are separate. E=CitActuallyUsed ∧ ComparisonSense; target=SentenceṬi; effect=(Anudātta,Pluta).


## E3-3658 provisional models
- 1.3.83: E=Ram ∧ Agent ∧ Prefix∈{vi,āṅ,pari} — Specific prefix guard overrides marker-based default, not all prefixes.
- 2.4.12: E=QualifiedClassOrExactPair ∧ DistinctDenotation ∧ (¬RestrictedClass ∨ PluralReferents) ; permanent enmity separate mandatory domain — Count denoted individuals, not tokens; partition subclass and preserve specific exclusions.
- 3.2.143: E=Vi ∧ RootIdentity∈{kaṣ,lasa,kattha,srambh} ∧ HabitualDomain — Qualified lexical trigger independent of affix and semantic domain; distinguish लस from लष.
- 4.1.147: E=GotraFemale ∧ Descendant ∧ Censure; outputs {ṇa,ṭhak}; marker effects modeled separately — Contextual censure is independent of lexical ancestry; marker necessity must be tested across distinct bases.
- 5.1.16: E=Suitability ∧ IntendedSense ∧ (Genitive ∨ Locative); not material+purpose mandatory — Repeated operand declaration establishes distributive relation rather than conjunction.
- 6.1.148: DirectE=AvapūrvaKṝ ∧ ExcrementSense; separate associated-place extension, not identical predicate — Distinguish direct lexical authorization from metonymic extension.
- 7.1.21: E=Aṣṭan ∧ ĀRealized ∧ JasOrŚas ∧ ¬IndependentCompoundLuk — Exception must identify which deletion it overrides; transformed operand can be evidence of optionality.
- 8.2.102: Target=Ṭi(QuotedUpperExpression); (Duration=3, Accent=Anudātta) — Override one prosodic dimension without deleting duration; quoted expression is target.

## E3-3661
- 1.3.84: If Upa ∧ Ram ∧ Agent: P mandatory if transitive, {P,A} if intransitive (local model) — Separate identical rules when downstream scope differs; semantic causation need not have overt morphology.
- 2.4.13: E=Dvandva ∧ IncompatibleMeanings ∧ NonSubstance — Distinguish mutually exclusive meanings from merely contrasting ones, and referent type from location.
- 3.3.149: E=Censure ∧ (Yacca ∨ Yatra); Lṛṅ pathway under 3.3.139–140 not erased — Replace semantic guard without resetting inherited operands or independent conditional pathway.
- 4.2.135: E₁=Salva ∧ Jatadi ∧ HumanOrInHuman ∧ ¬FootSoldier; E₂ under 4.2.136=Salva ∧ Jatadi ∧ (Cow ∨ Gruel) — Restriction of one lexical member does not erase unrelated positive authorizations.
- 5.1.17: E=Parikha ∧ Suitability ∧ (Genitive ∨ Locative); scope ends here under commentary — Explicit scope closure is independent of later numbered boundary; competing affix declarations constrain inheritance.
- 6.2.139: E=Tatpurusa ∧ (Gati ∨ Karaka ∨ Upapada) ∧ Krdanta; output=OriginalAccent(final); later ām accent separately evaluated — Typed relation and final-member type jointly guard preservation; later assignment may supersede local preservation.
- 7.1.22: E=JasOrSas ∧ (SatBase ∨ (SatFinal ∧ PrimaryNumeralSense)) — Final-member matching alone insufficient; semantic prominence controls extension.
- 8.2.103: E=RepeatedVocative ∧ FourSenses; output={unchanged repetition, first-target svarita pluta} — Optionality may be inherited across intervening rules; operation optionality distinct from repetition.
92 abstract comparisons; 83 agreement.


## E3-3664

1.3.85 — Optionality changes an existing mandatory authorization rather than introducing unrestricted optionality. Model: P if transitive; {P,A} if intransitive, assuming other qualifications

2.4.14 — Ordering authorization and number authorization are independent; repeated enumeration can serve distinct properties. Model: If Listed then suppress collective singular; preserve independent order permission

3.2.144 — A conjunction particle can extend the operand list without replacing inherited semantic scope; distinguish लष् from लस्. Model: E = Laṣ ∧ (Apa ∨ Vi) ∧ QualifiedSense

4.3.141 — One optionality operator has different effects depending on prior eligibility: relax mandatory vs add a new alternative. Model: If G ∧ semantic qualification: añ permitted and non-añ branch permitted regardless of prior añ eligibility; exact fallback affix unresolved

5.1.18 — A bounded authority is not erased by temporary shadowing. Model: Default = InRange ∧ no specific governing affix; shadow locally, restore within bounded scope

6.4.140 — Retain lexical provenance of a surface-final phoneme; preserve competing explanations for extensions. Model: Core E = Bha ∧ EndsInĀRoot; extended E = core ∨ separately justified nonroot yoga-vibhāga cases

7.1.23 — Distinguish direct dependence from mediated interference when classifying nitya; not universal later-rule priority. Model: Intrinsic persistence of L under T tested without third rule X; actual outcome still conditioned by X

8.2.104 — Expectation is a separate contextual predicate, not guaranteed by imperative or blessing semantics. Model: E = Finite ∧ Expectation ∧ (Conduct ∨ Blessing ∨ Command)
# Pāṇini textual research — E3-3667

2026-12-20. Same continuous iteration, predecessor E3-3664. All reconstructions and mathematical abstractions are editorial; E3 is initial commentary examination, not scholarly audit.
- 1.3.86: Explicit enumeration fills gaps left by semantic rules, not merely duplicates them. Model: E = ListedRoot ∧ Causative ∧ Agent; independent pathways 87/88 are not prerequisites
- 2.4.15: Negation of a constraint is not negation of the operation; external quantification changes admissibility. Model: Remove mandatory collective constraint if externally quantified; ordinary compound remains subject to independent conditions
- 3.3.150: New semantic branch shares triggers and operation without requiring previous censure. Model: E=Wonder ∧ (Yacca∨Yatra); lṛṅ condition independently evaluated
- 4.4.135: Different textual readings may converge semantically without licensing silent replacement. Model: E=Vedic ∧ SahasraBase ∧ Instrumental ∧ Similarity
- 5.1.19: Boundary inclusion and type-based exclusion are independent; count is not a dimensional measurement. Model: Default ṭhak if in inclusive interval and not excluded; otherwise retain applicable outer authority, subject to specific rules
- 6.1.149: Lexical exception depends on typed part-of relation, not just prefix and root. Model: E=ApaKir ∧ ChariotPart; insert suṭ in locally prescribed form
- 7.1.24: A rewrite must preserve the distinction between its input condition and downstream authority to destroy that condition; traditional scope dispute retained. Model: E=Neuter ∧ AFinal ∧ (Su∨Am); substitution am, not bare m
- 8.2.105: Quantifier scope over word targets and mutually exclusive accent alternatives must be modeled separately. Model: If question: final accent ∈ {Svarita,Anudatta}; other words Svarita; narration Svarita; duration=3


# E3-3670
- 1.3.87: E = Causative ∧ Agent ∧ (Swallow ∨ Shake) ∧ ¬AdException — Lexical exceptions can cut across a semantic class; overlapping coverage is not cumulative prerequisite.
- 2.4.16: E = NearSpecifiedCardinality ∧ Dvandva; alternatives {(collective,avyayībhāva),(plural,bahuvrīhi)} in cited examples — Optional outcomes can impose correlated choices in another constituent.
- 3.2.145: E = Pra ∧ RootInSix ∧ HabitualDomain ∧ ¬CoveringVas — Root homography cannot replace class/meaning identity.
- 4.1.148: E = Vṛddha ∧ SauvīraGotra ∧ Descendant ∧ Censure ∧ UsageLicensed; not unrestricted Boolean optionality — बहुलम् can qualify distribution across rules; retain lexical usage evidence rather than invent probability.
- 5.1.20: E = Niṣkādi ∧ ¬Compound ∧ Ārhīya; inference about earlier तदन्त scope kept separate — An explicit exclusion may be metalinguistic evidence about earlier default scope.
- 6.2.140: E = ListedCompound; (a,b) → (a,b) preserving two local accent domains — One operation can preserve multiple properties on separate constituents; simultaneous is grammatical, not CPU concurrency.
- 7.1.25: E = Neuter ∧ SuAm ∧ (EndsḌatara ∨ EndsḌatama ∨ ListedThree); later Vedic exception separately evaluated — A five-member declaration can mix suffix-qualified classes and exact lexical identities.
- 8.2.106: For components (a,b), preserve a; choose b′=3−a in three-mātrā interpretation, or b′=3 for equal-division four-mātrā interpretation; retain alternatives. — Same operation can have distinct numeric targets under documented textual interpretations; duration arithmetic exact in half-mātrā units.

## E3-3673 — provisional local abstractions
- 1.3.88: E = HetumatNiC ∧ ¬PriorHetumatNiC ∧ IntransitiveBase ∧ SentientBaseAgent — Evaluate base-stage predicates; distinguish lexical affix from causative history.
- 2.4.17: DvandvaCollective → {N}; DviguCollective → gender set conditioned by feminine exceptions — Number and gender are distinct properties; anaphora can address nonadjacent categories.
- 3.3.151: E = Wonder ∧ ¬(Yacca ∨ Yatra ∨ Yadi) — Complement must be relative to the inherited operand set rather than the semantic domain.
- 4.2.136: E = Sālva ∧ Jātādi ∧ (Cow ∨ Gruel) — Independent positive branches do not inherit human-only restriction from neighboring rule.
- 5.1.21: E = Śata ∧ Uncompounded ∧ Ārhīya ∧ ¬SameHundredReferent — Compare referent identity not merely numeric equality.
- 6.1.150: Bird → {viṣkira,vikira}; Nonbird: Bhāṣya does not prohibit vikira, Kāśikā long reading restricts it — Preserve alternative textual interpretations of option scope.
- 7.1.26: Block = (Itara ∧ Vedic) ∨ Ekatara (supplementary pathway) — A local register restriction and general lexical prohibition can coexist.
- 8.2.107: E = Ec ∧ ¬Pragrhya ∧ Final ∧ LicensedContext; output (a_pluta, i/u_udatta) — Subcomponent-specific duration and accent; special pluta transformation distinct from ordinary pluta.


## E3-3676
- 1.3.89: Block = Listed ∧ Causative ∧ AgentBenefit ∧ Prior87or88 — A local prohibition targets a specific authorization rather than all occurrences of an output.
- 2.4.18: E = Avyayibhava; Gender = N — Gender assignment is distinct from meaning dominance and indeclinability.
- 3.2.146: E = ListedIdentity ∧ HabitualDomain; accent(वुञ्, असूय) ≠ accent(ण्वुल्, असूय) — Equal output spelling does not establish identical affix identity; apparent redundancy can signal restricted general fallback.
- 4.3.142: E = Shami ∧ (Modification ∨ Part); Affix = Ṭlañ — A marker can encode downstream feminine formation independently of visible suffix.
- 5.1.22: E = Numeral ∧ Arhiya ∧ ¬MeaningfulExcludedEnding — Match meaningful grammatical components rather than raw suffix strings.
- 6.2.141: E = DeityOperands ∧ Dvandva; A(out) = mapped union A(left), A(right) — Preserved property sets can contain multiple elements; do not collapse them to one property per member.
- 7.1.27: E = PronounPair ∧ GenitiveSingular; ReplaceAll(ṅas,a) — Replacement extent and operation provenance matter independently of surface string.
- 8.2.108: E = SpecialIU ∧ FollowingVowel ∧ Samhita; map I→Y,U→V — Visibility is consumer-specific; a locally visible substitution need not be globally visible to earlier rules.
92 synthetic comparisons, 79 agreements; not derivational tests.


## E3-3679

- 1.3.90: Kyaṣ ∧ Agent → {P,A}; optional A + residual P differs in derivational provenance from optional P — Same permitted outputs can have distinct derivational explanations.
- 2.4.19: Scope=Tatpurusha ∧ ¬Nañ ∧ ¬Karmadharaya; Apply=Scope ∧ downstream authorization — An authority predicate is not itself sufficient for all governed operations.
- 3.3.152: E=(Uta ∨ Api) ∧ Affirmative; if nonrealization ∧ eligible temporal domain, separate lṛṅ route — Semantic equivalence of alternative triggers differs from joint co-occurrence.
- 4.4.136: E=Vedic ∧ Sahasra ∧ Possession; union with 4.4.135 similarity branch — Reference to an affix may denote its semantic role, not its literal morphology.
- 5.1.23: E=VatFinal ∧ KanEligible; outcomes {Kan, i+Kan} — Optional augmentation differs from optional base operation. Inherited case role can be rebound.
- 6.4.141: Core=Mantra ∧ Ātman ∧ InstrumentalSg; Extended=Mantra ∧ Ātman ∧ AttestedOtherEnding — Technical affix label and surface prefix differ; observed extension does not authorize unrestricted generalization.
- 7.1.28: E=Pronoun ∧ (Ṅe ∨ Case∈{Nom,Acc}); case-number classes not token order — Enumerated category ranks and individual token ranks are not interchangeable.
- 8.3.1: Core=Vedic ∧ VocSg ∧ MatVas; Supplementary=Van or specified lexical optional routes; indeclinable bho separate — A surface-identical expression can have an independent lexical route rather than broaden the original rule.

88 comparisons, 9 differences; synthetic only.


# E3-3682
- 1.3.91: Group ∧ Luṅ ∧ Agent → {P,A}; branch-conditioned aṅ/sic — Plural designation plus lexical-group boundary; optionality has downstream consequences.
- 2.4.20: T ∧ KanthāFinal ∧ Name ∧ Uśīnara → Neuter — Lexical suffix, naming and geographic semantics are separate guards.
- 3.2.147: (Devi ∨ Kruś) ∧ Prefix ∧ HabitualDomain → Vuñ — Prefix is independent of verbal identity and semantic domain.
- 4.1.149: Phiñ ∧ Sauvīra ∧ Censure ∧ Descendant ∧ UsageLicensed → {Cha,Ṭhak} — Technical affix identity and regional semantic context must be preserved.
- 5.1.24: Base∈{20,30} ∧ Ārhīya → (Name?Kan:Ḍvun) — A proposed interpretive rule split restores an otherwise missing default branch.
- 6.1.151: Short ∧ CandraFinal ∧ Compound ∧ Mantra → InsertSuṭ — Structural adjacency and token adjacency differ; attachment follows grammatical case.
- 7.1.29: Pronoun ∧ Śas → NSubstitution; Gender-independent — Same visible output may hide an inadequate derivation across other contexts.
- 8.3.2: RuLicensed ∧ PredecessorOfOriginalTarget → {Nasalized,NonNasalized}; 8.3.3 may force branch — Co-prescribed operations can refer to the original operand rather than to an unrealized output.
96 synthetic comparisons, 10 different; unconstrained Boolean tuples may be grammatically unreachable.


# Pāṇini continuous research — E3-3685

2026-12-20. Same iteration; predecessor E3-3682. Eight local examinations; three E1→E3, five deeper. E3 is not complete audit. Reconstructed anvaya and mathematical abstraction editorial.

- 1.3.92: Vrtadi5 ∧ (Sya ∨ San) ∧ Agent → {P,A}; iṭ restriction separately qualifies four. — Subset cardinality for one rule need not equal subset cardinality for a downstream operation.
- 2.4.21: Tatpurusa ∧ EndingInSet ∧ IntendsPrimacy → Neuter — Distinguish actual world-state from the meaning the speaker intends to express.
- 3.3.153: WishDisclosure ∧ ¬Kaccit → Liṅ — A semantic condition can override ordinary tense selection while a lexical exclusion survives.
- 4.2.137: Place ∧ Compound ∧ GartaFinal → Cha — Structural membership cannot be inferred from terminal character sequence.
- 5.1.25: KaṃsaMeasure ∧ Ārhīya → Ṭiṭhan; supplementary routes separate — Lexical sense decides applicability and marker roles remain distinct.
- 6.2.142: D ∧ U ∧ ¬X → block; D ∧ (¬U ∨ X) → retain under 6.2.141 locally — Qualifier attachment partitions domains and prevents spurious optionality.
- 7.1.30: Bhyam + AntyaLopa + Finalized OR Abhyam + (AntyaLopa + Pararupa OR TiLopa) → intended local form — Alternative derivational models may converge, but intermediate conditions must be kept correlated.
- 8.3.3: Ru ∧ PrevĀ ∧ NextAṭ → required nasalization — Specific mandatory branch overrides optional default; class membership is not literal marker matching.

88 synthetic comparisons; 10 differences.


# E3-3688 — provisional mathematical notes
- 1.3.93: Klp ∧ Agent ∧ (Lut ∨ Sya ∨ San) → {P,A}. Extension with explicit preservation of a prior domain.
- 2.4.22: Scope ∧ ChayaFinal ∧ FirstReferentAbundant → N mandatory. Attach a predicate to the correct constituent.
- 3.2.148: (Motion ∨ Sound) ∧ Intransitive ∧ AgentDomain → Yuc. Intransitivity may depend on semantic incorporation, not absence of semantic participants. Distinguish alternative derivations.
- 4.3.143: Bhasa ∧ (Modification ∨ Part) ∧ ¬(Food ∨ Covering) → MayaT optional; retain specialized candidate. Specific exception need not extinguish an expressly renewed alternative.
- 5.1.26: SurpaMeasure ∧ Arhiya → {Añ,Ṭhañ}. Type of measure identifies the default pathway that optional exception modifies.
- 6.4.142: Bha ∧ Viṃśati ∧ Ḍit → delete(ti). Replacement/deletion extent is a separately qualified operand; retain marker identity and visibility scope.
- 7.1.31: Pronoun ∧ Bhyas ∧ Ablative → At; otherwise previous rule evaluated. Case metadata disambiguates homographic affix operands.
- 8.3.4: Ru ∧ PrecedingSegment ∧ ¬Nasalized → InsertAnusvara. Complement of a realized property triggers a different operation; distinguish insertion from substitution.


# E3-3691

- 1.4.1: Inside scoped conflicting class, |selected|≤1 (conditional on exception policy); outside, compatible labels may coexist. Not a proof of global exclusivity. — Local exclusivity versus globally composable designations; eligibility set distinct from selected set.
- 2.4.23: E = Tatpuruṣa ∧ SabhāFinal ∧ (KingSynonym ∨ ConventionalAmanuṣya). — Conventional lexical sense ≠ literal complement; matching a synonym class differs from exact token match.
- 3.3.154: E = CapacityJudgment ∧ SufficientMeaning ∧ Understood ∧ ¬OvertAlam. — Implicit semantic evidence and explicit lexical realization are distinct; absence alone does not license a rule.
- 4.4.137: E=Vedic ∧ Soma ∧ Deserves; select technical Ya with its accent rather than Yat. — Same visible suffix can have different technical identity and prosodic output.
- 5.1.27: E = Ārhīya ∧ ListedBase; aṇ; default(x) = Ṭhañ or Ṭhak according to measure/numeral qualification. — Lexical type determines the overridden default; one exception can override more than one baseline.
- 6.1.152: E=KaśRoot ∧ PrefixOf(Prati,Kaś) ∧ PacādiAc. — Operand relation identity and derivational provenance distinguish matching strings.
- 7.1.32: E=Pronoun ∧ Ablative ∧ Singular ∧ Ṅas; output At. — Inherited case identity survives a change in number and suffix identity.
- 8.3.5: E=SamFinalM ∧ Suṭ; separate alternatives R(m)=ru vs R(m)=s; test downstream constraints per reading. — Identical local results can conceal distinct future eligibility; preserve alternative operation readings.

88 synthetic tests; 75 agreements, 13 differences; not derivation or reachability validation.


## E3-3694
- 1.4.2: Tie-break on text order iff conflict ∧ equal-strength ∧ independently applicable domains ∧ visible. Unequal-strength comparison requires independent authority.
- 2.4.24: E = qualifyingTatpurusa ∧ SabhaFinal ∧ collectiveSense
- 3.2.149: E = AnudattaIt ∧ consonantInitial ∧ intransitive ∧ inheritedDomain
- 4.1.150: Local relation Base×Affix has four supported pairs rather than two ordinal pairs
- 5.1.28: E=(AdhyardhaInitial ∨ Dvigu) ∧ Arhiya ∧ ¬ResultDesignation ∧ ¬PriorTaddhitaLukDvigu
- 6.2.143: Apply = withinScope ∧ subsequentGuard; target = final accent-bearing position of final constituent
- 7.1.33: Target includes licensed future augmentation; replace and suppress that specific prospective augmentation
- 8.3.6: E=PumResidual ∧ Khay(next) ∧ Am(nextNext) with consuming-rule visibility
Synthetic comparisons: 88; differing 17.


# E3-3697 — provisional research only
- 1.4.3: E=LongIU ∧ OwnFeminine; supplementary prior-gender branch separately qualified — Gender of another operand cannot qualify this operand; preserve lexical gender provenance.
- 2.4.25: E=T ∧ ¬Nañ ∧ ¬Karmadhāraya ∧ End∈{senā,surā,chāyā,śālā,niśā} — Option over a typed property, not over every matching string.
- 3.3.155: E=Inherited154 ∧ GoverningCapabilityVerb ∧ ¬Yat; if E then {liṅ, ordinary qualified alternative} — A restriction on optionality is not a prohibition of the underlying operation.
- 4.2.138: E=LicensedGahadi ∧ Śaiṣika ∧ (¬PlaceRequired ∨ Place); supplementary branches separately typed — Open class and explicit list are distinct; applicability of inherited predicates can be operand-dependent.
- 5.1.29: E=Qualified ∧ End; outcomes {Luk, Retain}; Prati ⇒ Retain ∧ qualified Ṭiṭhan — Optional operations can impose downstream correlated eligibility.
- 6.4.143: E=Ḍit ∧ (Bha ∨ IndependentlyLicensedNonBha); delete suffix from last vowel to end — An explicit technical marker can justify a local extension beyond inherited scope; not a blanket scope cancellation.
- 7.1.34: Local partial order A≺C≺S≺D, where A=autva,C=coalescence,S=original-form treatment,D=reduplication; test permutations — Conflict resolution can impose a local sequence even when all operations initially qualify; preserve original form for specific consumers.
- 8.3.7: E=FinalN ∧ Chav(next) ∧ Am(next2) ∧ Saṃhitā ∧ ¬Praśān — Ordered class matching plus lexical identity exception; same sound sequence is not sufficient.

Synthetic comparisons: 112, agreement 74, differences 38. No implementation.

# E3-3700 — bounded continuation, 2026-12-20

Same continuous textual research. E3 means local commentary examination, not full audit. Anvaya and mathematical predicates are editorial reconstructions.
- 1.4.4: Block=PriorNadi ∧ OperativeIyangUvang ∧ ¬LexicalStri — Distinguish potential operation from operative operation after exceptions.
- 2.4.26: Gender(c)=Gender(last(c)) if Qualified(c) and not Exception(c) — Order-sensitive property inheritance, distinct from semantic head.
- 3.2.150: E=Listed ∧ HabitualAgent; compare E∧Intransitive; local coexistence not universal — Explicit lexical prescription can widen a prior domain and signal a constraint on default coexistence.
- 4.3.144: Qualified ∧ (Vṛddha∨Śarādi) ⇒ O={Mayaṭ}; one-vowel branch separate — Mandatory specialization narrows an existing alternative set, not the semantic domain indiscriminately.
- 5.1.30: E=Dvigu∧NiṣkaFinal∧(Two∨Three); supplementary Bahu separately — Inheritance can terminate selectively; redundant wording may signal an extension.
- 6.1.153: E=NamedSeer∧(Praskanva∨Hariscandra); prior mantra route independent — Referent identity and lexical realization matter more than string segmentation.
- 7.1.35: E=Blessing∧TuHi; O={retain,wholeTatang}; NgaMarker blocks inherited pit locally — Replacement extent, marker effect, inherited identity and consumer-specific identity are distinct.
- 8.3.8: O={ru,n} if PriorEligible∧Ṛc; otherwise prior rule remains — Register-specific optionality is a local override, not a universal sandhi change.


# E3-3703

- 1.4.5: E=OwnFem ∧ LongIU ∧ IyangUvang ∧ GenPluralAm ∧ ¬Stri — Typed affix and temporal dependency prevent circular qualification.
- 2.4.27: Gender=FirstGender if HorseMareDvandva ∧ ¬Collective — A rule shown in one inflection can apply across the paradigm.
- 3.3.156: E=Future ∧ (Cause ∨ Effect); O={liṅ,lṛṭ} if E ∧ ¬Nonrealization — Causal relation alone is insufficient; time and realization status qualify mood.
- 4.4.138: E=Vedic ∧ Soma ∧ Relation∈MayaMeanings ∧ CaseMatches(Relation) — Semantic operation reference selects relation-specific argument roles.
- 5.1.31: E=Arhiya ∧ Dvigu ∧ Bista ∧ (TwoOrThree ∨ LicensedBahu) — An explicit connector can both preserve a condition and delimit later inheritance.
- 6.2.144: E=Compound ∧ Affix∈Eight ∧ Relation∈{Gati,Karaka,Upapada}; accent=FinalSyllable(FinalMember) — Affix identity and syntactic role jointly select a prosodic target, even for surface-identical prefixes.
- 7.1.36: E=VidKnowledge ∧ AdjacentShatr; O={vasu} or {vasu,shatr} according to tradition — Lexical identity, immediate adjacency and marker identity are separate; rival interpretations retained.
- 8.3.9: E=Rc ∧ Long ∧ FinalN ∧ NextAt ∧ (SamePāda ∨ LicensedSimilarity) — Metrical segmentation is separate from word segmentation; exceptions need explicit evidence.

256 synthetic tests; 23 differences.


# E3-3706

- 1.4.6: E=OwnFem ∧ Ṅit ∧ ¬Strī ∧ (ShortIU ∨ QualifiedLongIU); Inherited term can change grammatical case and narrow a new operand through homorganicity.

- 2.4.28: E=Vedic ∧ ListedCompound; Gender=FirstMemberGender; Displayed inflection is not necessarily a limit on the property-transfer domain.

- 3.2.151: E=HabitualDomain ∧ (AngerSense ∨ AdornmentSense) ∧ ¬SpecificDisplacement; Semantic class matching, not exact root spelling; independently established exceptions remain.

- 4.1.151: E=Kurvādi ∧ Descendant ∧ MemberQualification; Transfer=KāṇvādiProperties minus Accent; Property transfer can explicitly exclude one attribute; identical form and accent do not establish identical derivation.

- 5.1.32: E=ViṃśatikaFinal ∧ (AdhyardhaInitial ∨ Dvigu) ∧ Arhiya; KhaRetained=true; A specific operation can imply retention because deleting it would eliminate the prescribed distinction.

- 6.4.144: Base=NFinal ∧ Bha ∧ Taddhita; Delete=(Base ∧ ¬Preservation) ∨ LicensedRestoration; Nested exceptions and semantic restrictions require explicit local relationships, not a universal deletion rule.

- 7.1.37: E=Compound ∧ Ktva ∧ PriorIndeclinable ∧ ¬Nañ ∧ ¬LexicalException; A negative compound can denote a constrained complement, not all nonmatching elements; local precedence can override a heuristic.

- 8.3.10: E=LexicalNṝn ∧ NextPhonemeP; optionality is separate interpretive flag; Distinguish metalinguistic pronunciation aid from actual matching pattern; terminate inherited context when incompatible.

152 abstract comparisons; 23 differences; no reachability or full derivation proof.


## Final source recovery and persistence

Nyāsa alternate body recovered: पर्युदासः (constrained complement), and निर्धारणसप्तमी selects a compound ending in ktvā, not an arbitrary medial constituent. The latter is a separate interpretive route; not merged into the original text. Source: https://www.ashtadhyayi.com/nyaas/26

Mahābhāṣya 6611 and Māheśvara positions 1–9 recorded in supporting JSON. Library folder creation and checkpoint upload returned AccessDeny; local archives are the fallback. The earlier primary-page Nyāsa blocker is resolved locally by the alternate display, not by manuscript authentication.


# E3-3709

- 1.4.7: G(x)=ShortIU(x) AND NOT Nadi(x) AND NOT ExactSakhi(x); evaluate x itself, not all descendants — Scoped lexical exclusion is not upward-closed under composition
- 2.4.29: M(x)=CompoundType(x) AND CompletedEnding(x) AND ListedEnding(x); preserve conflicting supplement separately — Match completed structural transformation, not raw suffix spelling
- 3.3.157: E=DesireVerb AND CommunicatedWish AND DifferentAgents; outputs {liṅ,loṭ}; outside this domain not decided — Explicit repetition can terminate a modifier while preserving the operation; speech-act guard
- 4.2.139: E=EasternPlace AND KaṭaInitial AND Śaiṣika; Kaṭha spelling remains witness issue — Conjoin lexical-structural, geographical and semantic conditions; not a speaker-dialect flag
- 5.1.33: Original=Arhiya AND Khari AND Num; Supplement=Arhiya AND ((Khari AND Bare) OR (Kakini AND (Num OR Bare))) — Distinguish marker-length inference from original lexical domain and supplementary authorization
- 6.1.154: Pair={(Bamboo,maskara),(Ascetic,maskarin)}; separately licensed instrument extension; possession not necessary/sufficient — Ordered pairing, conventional reference and derivational explanation are distinct; lexical identity not reducible to possession
- 7.1.38: Qualified compound: Vedic alternatives {ktvā,lyap}; Vedic noncompound: attested lyap additionally authorized; not unrestricted production — Relax input-domain restrictions separately from expanding output alternatives
- 8.3.11: E=LeftSvatavan AND RightPayu AND Samhita; mandatory branch {ru}, optional branch {ru,n}; retain disagreement — Exact two-sided lexical guard; intermediate substitution, recitation and rendering distinct


# E3-3712 local supplement
- 1.4.8: G=BaseGhi AND (NOT Pati OR Compound) — Directional restriction; necessary condition is not converse implication
- 2.4.30: E=Tatpurusha AND Apatha AND SamasantaRealized — Gender selection depends on realized structural branch
- 3.2.152: Block=YucEligible AND RootEndsY — Resolve metalinguistic segmentation before interpreting operator polarity
- 4.3.145: E=GoBase AND DungMeaning; do not require VikaraOrAvayava — Inherited operation can be reauthorized in a distinct semantic relation
- 5.1.34: E=Arhiya AND (AdhyardhaInitial OR Dvigu) AND ListedMeasure; BlockBodyPad=MeasureSense — Semantic type disambiguates downstream operation despite homography
- 6.2.145: E=Compound AND KtaFinal AND (Su OR Comparison) AND QualifiedRelation — Prosodic assignment depends on affix identity and structural relationship
- 7.1.39: E=Vedic AND SupOperand AND AttestedPair(input,operation); cardinality 11 in original enumeration — Separate operation inventory from attested input-output mapping
- 8.3.12: E=FirstKan AND GrammaticalAmredita; SurfaceEquality insufficient — Repetition provenance differs from string equality
Synthetic comparisons 88, agreements 73, differences 15. Not a global derivation proof.

## E3-3715 local provisional findings
- 1.4.9: Extension=Vedic ∧ Pati ∧ GenitivePartner. Relational qualification is not a feature on the target itself.
- 2.4.31: GenderSet(lexeme,sense) ⊆ {M,N}. A feature set can depend on sense rather than spelling alone.
- 3.3.158: E=DesireGovernor ∧ Agent(governor)=Agent(dependent) ∧ Expressible. Identity constraint on argument roles, not merely two verbs occurring together.
- 4.4.139: E=Vedic ∧ Madhu ∧ MayaSense; output=यत्. Explicit termination of inherited affix identity; operation is not surface suffix spelling.
- 5.1.35: O={yat,ṭhañ→luk}; add aṇ for two/three under separate proposition. Optional derivations are correlated sequences rather than independent deletions.
- 6.4.145: For ahan: DeleteTi iff suffix∈{ṭa,kha} within qualified domain; other bases unaffected. Directional restriction over an operand–operation pair, not global exclusivity.
- 7.1.40: E=Vedic ∧ Origin(MipReplacement); replace whole, not final sound. Derivational type and explicit replacement extent are independent of phonetic identity.
- 8.3.13: E=VisibleAdjacentDhDh ∧ NonFinalQualified; deletion of first. Visibility can be consumer-specific; a blanket asiddha relation may erase rule scope.
74 synthetic comparisons; 59 equal, 15 different. No implementation.

## E3-3718 — 1.4.10
LaghuCandidate(x) = Hrasva(x); selection remains subject to 1.4.1–2 and 1.4.11–12.
Distinguish a measured duration designation from a contextual grammatical designation.

## E3-3718 — 2.4.32
E=Idam ∧ Case≥3 ∧ PriorMention ∧ SameReferent; output=WholeReplace(Aś)+Anudātta(inflected word).
Textual order is not coreference; substitution extent and prosodic scope are independent.

## E3-3718 — 3.2.153
Block=YucEligible ∧ ListedRoot ∧ LocalDomain; permit independently supported alternative derivations, not blanket override.
Explicit prohibition is distinct from specialization; coexistence is a relation between affixes and contexts, not a universal flag.

## E3-3718 — 4.1.152
E=Descendant ∧ (EndsWithSenā ∨ ExactLakṣaṇa ∨ DenotesCraftsman); precedence separately evaluated.
One enumerated rule can combine suffix matching, exact lexical identity and semantic-class membership.

## E3-3718 — 5.1.36
If Śāṇa ∧ Number∈{2,3} ∧ Arhiya then paths={Aṇ,Yat,Ṭhañ→Luk}.
Alternative outputs preserve affix provenance; editorial inclusion does not authenticate authorship.

## E3-3718 — 6.1.155
E=SpecifiedBase ∧ TownReferent; authorize lexical form, not productive formation for every town.
Etymology is not referent identity; competing parses may constrain the same lexical prescription.

## E3-3718 — 7.1.41
E=Vedic ∧ AtmanepadaT; admissible choice guided by attestation, not free optionality everywhere.
Segment identity includes affix provenance; Vedic alternation includes retention as well as deletion.

## E3-3718 — 8.3.14
E=PadaMember(first) ∧ R(first,ordinary_or_ru) ∧ NextR; not necessarily PadaFinal.
A governing scope can identify constituent ownership without fixing terminal position; preserve both technical identities.


# E3-3721 — Same continuous Pāṇini textual research

Date: 2026-12-20. Predecessor E3-3718 verified: 26/26 mounted files byte-identical to archive, CRC clean. Eight local records; three E1→E3, five E3 re-examinations. No complete scholarly audits.

### 1.4.11
GuruByRule=Short∧NextCluster

### 2.4.33
E=Etad∧Coreference∧(Tral∨Tasil); E⇒LowBase∧LowSuffix

### 3.3.159
NormalSameAgentOptions={tumun,liṅ}; nonrealization assessed separately

### 4.2.140
E=Rajan∧ChaLicensed; E⇒FinalN→K

### 5.1.37
E=Price∧(Singular∨RecoverableQuantity)

### 6.2.146
E=Name∧Kta∧QualifiedRelation∧¬(ListedException∨(Samhita∧¬CowName)); ListedException excludes the qualified Samhita entry itself

### 7.1.42
E=Vedic∧DhvamAffix; E⇒Dhvat candidate

### 8.3.15
E=PadaFinalR∧Visible∧(NextKhar∨Pause)

## Verified batch arithmetic

- 59 new unique directed candidate pairs (not audited). Graph: 24980 numeric edge occurrences, 20718 distinct endpoint pairs.
- 128 synthetic comparisons, 118 equal, 10 different. Not derivation accuracy or implementation benchmarks.
- Three bounded primary witness records collated; no manuscript provenance established.
- Full audit and R1–R4 review pending. Implementation suspended.
- Library persistence separately attempted; see checkpoint status.


## E3-3724
- 1.4.12: Guru=Long∨(Short∧Cluster); Selective inheritance: conjunction does not attach to long-vowel rule.
- 2.4.34: E=(Idam∨Etad)∧CaseAllowed∧Coreference∧RenewedPredication; Noncontiguous inheritance and semantic predication count, not just referent recurrence.
- 3.2.154: E=ListedRoot∧HabitualDomain; coexisting options require independent licenses; Affix selection and downstream stem changes are distinct; specialized affixes do not automatically remove all alternatives.
- 4.3.146: E=Piṣṭa∧Modification; options={mayaṭ} in documented domain; Accent-conditioned general eligibility can be overridden by lexical specialization.
- 5.1.38: E=GenitiveBase∧(AssociationSign∨PortentSign); Evidence of indication is not evidence of physical causality; semantic type controls affix selection.
- 6.4.146: E=Bha∧FinalU∧Taddhita∧¬DocumentedException; A named operation can carry traditional defeasibility; technical terms in conditions and results play different roles.
- 7.1.43: Licensed specific Vedic input→attested output; m deletion; no observed v→y; Cross-check commentary operation against primary output; preserve conflicting gloss separately.
- 8.3.16: Visarga=GeneralEligible∧(¬LocPluralSu∨RuOrigin); Restriction uses derivational provenance, not phonetic equality; no converse restriction.
70 comparisons, 60 agreements, 10 differences; synthetic only.


## E3-3727 — local provisional refinements

- 1.4.13: Aṅga(b,p,s)=PrescribedFrom(p,b)∧StartsAt(s,b)∧EndsBefore(s,p)∧Present(p). A designation is relational and span-bounded, not intrinsic to a string.
- 2.4.35: Intend(Ārdha) → SubstituteRoot → SelectEligibleSuffix. A category-level intention may precede selection of a concrete operation operand.
- 3.3.160: Options = {laṭ,liṅ} if WishRoot∧Present; otherwise local rule adds nothing. Optional operation on the governor itself differs from conditional operation on a dependent root.
- 4.4.140: E=Vedic∧Vasu∧(Collective∨MayaMeaning); SelfMeaning separate license. Disjunction of semantic relations is not conjunction; separately authorize identity-like semantic extensions.
- 5.1.39: E=SignRelation∧(Go∨TwoVowels)∧¬(Number∨Measure∨Ashvadi). Heterogeneous semantic, structural and lexical exclusions each need their own predicate.
- 6.1.156: Output=Kāraskara if TreeReferent else Kārakara in local contrast; authorization may be via rule or gaṇa. Corpus segmentation and grammatical authorization are distinct; an alternate rule inventory may preserve local output.
- 7.1.44: E=Vedic∧Loṭ∧SecondPersonPlural∧Ta∧AttestedQualification. Technical identity of suffix and register jointly constrain substitution.
- 8.3.17: E=RuOrigin∧QualifiedPrevious∧NextAsh∧Samhita; 8.3.23 uses Hal, not inherited Ash. Position of a shared qualifier controls both its consumers and termination; rule layout can encode downstream scope.

No implementation authorization.

- E3-3730 1.4.14: Pada(x)=EndsInTechnicalSup(x) OR EndsInTechnicalTing(x) — Explicit terminal matching here does not establish automatic terminal extension for other designation rules.

- E3-3730 2.4.36: J=Ad AND (Lyap OR (Tinitial AND Kit AND Ardhadhatuka)) AND NOT AnnaNipatana — Priority can be operation-specific; a seemingly redundant branch reveals an exception to a general ordering principle.

- E3-3730 3.2.155: E=RootInFive AND AgentCharacteristic; FeminineMarkerEffect=E AND Feminine — A single lexical override may displace different defaults depending on the input; an affix marker has downstream consequences independent of the output string.

- E3-3730 4.1.153: Options={ṇya,iñ} normally; for Takshan with ShivaAdi: {ṇya,aṇ} — Precedence can apply to a particular candidate while leaving a competing alternative intact.

- E3-3730 5.1.40: E=Putra AND QualifiedNimitta; O={cha,yat} — A specialized addition expands available alternatives without dropping the earlier semantic scope.

- E3-3730 6.2.147: E_open=QualifiedKta AND PatternMember; E_strict=E_open AND ListedContext — Store exemplar contexts separately from mandatory constraints; preserve competing models for productive pattern classes.

- E3-3730 7.1.45: E=Vedic AND TaImperative2Plural; PmarkedVariant⇒reassess inherited ṅ effects — Technical properties of substitute affect subsequent operations; do not copy all properties of original suffix.

- E3-3730 8.3.18: E=FinalVY AND PreviousQualified AND NextAsh; ReducedEffort≠Deletion — Phoneme identity, articulatory realization and deletion are different state dimensions.


# E3-3733

- 1.4.15: Local Kya ⇒ Pada iff NFinal, not global Pada iff NFinal — Scope a restriction to its triggering context; restrict designation rather than every downstream operation.
- 2.4.37: E=Ad AND (Lung OR San); Aṅ authorization conditional on marker and aorist context — A substitution carries technical metadata not present in its eventual phonetic string.
- 3.3.161: E=SpeechAct in six-member class; semantic qualifier attaches to affix role, not lexical root — Represent speech-act force separately from propositional content and semantic argument roles.
- 4.2.141: E=Vrddha AND Place AND (EndsAka OR EndsIka OR PenultimateKh) — Structural matching and semantic referent qualification are independent; proposed broadening remains separate.
- 5.1.41: R={(Sarvabhumi,An),(Prthivi,Any)}; R is not Cartesian product — Ordered parallel enumerations specify a mapping, not arbitrary combinations.
- 6.4.147: Delete=Bha AND FinalU AND DhinitialTaddhita AND NOT Kadrū — Preserve lexical exception independently of structural matching and affix source; polysemy matters.
- 7.1.46: AppendI=Vedic AND MasIdentity AND SurvivingFinalS — Augment ownership can be explicitly positional rather than indicated by a technical marker; preserve both lineage and realized shape.
- 8.3.19: E=FinalYV AND PriorAvarṇa AND NextAś; states={ordinary,reduced,deleted} in overlapping local domains — Three correlated phonetic outcomes, not binary deletion or mandatory sequential stages.


# E3-3736

- 1.4.16: Sit(a) ⇒ Pada(b,a) and ¬Bha(b,a) in conflict domain. An earlier exception changes downstream eligibility without directly performing those operations
- 2.4.38: Local E = Ad ∧ (Ghañ ∨ Ap); separate supplementary Ac path. Textual rule segmentation need not imply semantic separation; supplementary extension separately tracked
- 3.2.156: E = Ju ∧ PrefixPra ∧ CharacteristicAgent; preserve n of in. Instructional sound can prevent a different sound becoming a technical marker
- 4.3.147: E = Piṣṭa ∧ Modification ∧ Name; local result kan instead of mayaṭ. Identical prescription text can differ through inherited semantic domain
- 5.1.42: E = BaseInPair ∧ Lordship; same mapping as 5.1.41, not Nimitta ∧ Lordship. Repetition resets one inherited semantic argument while retaining the operation mapping
- 6.1.157: Local paired map {(tat,kara,thief),(bṛhat,pati,deity)} → suṭ + t deletion; separate pra+tump+cow → suṭ; other licensed patterns open. Open lexical pattern is not unrestricted productivity; specific semantic guards remain attached to each subrule
- 7.1.47: E = Vedic ∧ Ktvā; final augmentation y. Rule placement may deliberately terminate a condition; citation of form and citation of entire phrase distinguished
- 8.3.20: Main set {Deleted, Reduced}; alternate {Deleted}, within o+y+aś domain. Mandatory operation may remove one branch without suppressing all alternate realizations


## E3-3739 — 2026-12-21

- 1.4.17: LocalPada=InRange ∧ ¬Sarvanāmasthāna; total designation may follow independent rule. Local failure is not a global prohibition. Source: https://sanskritvidya.com/panini/1/4/17
- 2.4.39: Bāhulaka relation maps contexts to application/nonapplication and associated local effects; no blanket Cartesian product. Diverse application is not merely a binary optional flag. Source: https://sanskritvidya.com/panini/2/4/39
- 3.3.162: LocalSet={liṅ,loṭ}; export-to-3.3.163={loṭ}. Local alternatives and exported inheritance are different sets. Source: https://sanskritdocuments.org/~sanskrit/learning_tools/ashtadhyayi/vyakhya/3/3.3.162.htm
- 4.4.141: E=Vedic ∧ Nakṣatra; semantic gloss Svārtha; naming qualifier unresolved. Terminate semantic inheritance without terminating register. Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.4.141.htm
- 5.1.43: LocalMap={(sarvabhūmi,aṇ),(pṛthivī,añ)}; downstream semantics=KnownIn. Separate mappings from exported semantic conditions. Source: https://sanskritvidya.com/panini/5/1/43
- 6.2.148: Given base eligibility B, restriction result = B ∧ [¬Kāraka ∨ (Blessing ↔ DattaOrŚruta)]. One statement can impose two directional constraints, not merely one conjunctive guard. Source: https://ashtadhyayi.com/sutraani/6/2/148?expand=sutra-commentary-padamanjari-region
- 7.1.48: Authorized exceptional set includes iṣṭvīnam,pītvīnam; extension constrained by evidence. Alternative metalinguistic signals can license same exceptional formation. Source: https://sanskritvidya.com/panini/7/1/48
- 8.3.21: Mandatory=QualifiedYV ∧ ParticleUñ; derived u retains earlier alternative where licensed. Surface vowel match cannot substitute for lexical identity and word boundary. Source: https://sanskritvidya.com/panini/8/3/21

62 synthetic comparisons, 13 differences; not full derivation proofs.

E3-3742 | 1.4.18 | Bha=Range∧¬S∧(Y∨V); effect= Bha∧Aṅga∧local guard | Designation alone does not authorize all downstream effects

E3-3742 | 2.4.40 | Ad∧Liṭ ⇒ {Ad,Ghasḷ}; category guard ≠ following-affix guard | A category and its concrete member may have different temporal interpretations

E3-3742 | 3.2.157 | E=CharacteristicAgent ∧ QualifiedRootPrefixSense | Root spelling alone is not a stable lexical key

E3-3742 | 4.1.154 | E=Descendant∧Listed∧(¬Kauravya∨KṣatriyaOrigin); yAdd=E∧Vṛṣ | Membership depends on derivational origin, and affix authorization can couple a stem change

E3-3742 | 5.1.44 | E=KnownIn∧(Loka∨Sarvaloka); suppress Ṭhak only in this domain | Explicit affix selection prevents a default; stem transformation independently licensed

E3-3742 | 6.4.148 | E=Bha∧FinalAI∧(NextĪ∨Taddhita)∧¬AuṅŚī; delete rather than merge | Same surface string does not imply equivalent derivational history or future eligibility

E3-3742 | 7.1.49 | E=Vedic∧Ktvā∧QualifiedPattern | Pattern exemplar differs from a closed list and from universal productivity

E3-3742 | 8.3.22 | E=QualifiedY∧Consonant; S={Deleted} in overlap; y creation requires separately qualified context | Consensus collapses local alternatives; visibility distinguishes otherwise similar deletion rules

## E3-3745
E3-3745: 3 E1→E3, 5 deeper local examinations, 40 new directed dependency candidates, 64 synthetic comparisons (10 differences); complete audits 0.

- 1.4.19: Bha=(FinalT∨FinalS)∧PossessiveAffix — Semantic affix class rather than literal affix identity
- 2.4.41: E=Veñ∧Liṭ; outputs include original and Vay replacement histories — Substitute identity does not equal independent root identity
- 3.3.163: Options(D)=GeneralQualifiedOptions outside D; locally add {Kṛtya,Loṭ} subject to their individual guards — Local coauthorization does not globally restrict an affix class
- 4.2.142: E=Place∧Vṛddha∧FinalConstituent∈{Kanthā,Palada,Nagara,Grāma,Hrada} — Three independent guards: semantic, phonological and constituent identity
- 5.1.45: E=Genitive∧SeedQuantityRelation; Affix=F(MeasureClass) — Same case marking can encode different semantic roles
- 6.1.158: Given selected j, assign A[i]=anudātta for i≠j within local domain; selection relation not fixed globally — Per-word accent constraint and candidate conflict resolution are separate
- 7.1.50: E=Vedic∧AvarṇaFinal∧Jas; local defeated(Śī) remains false for this conflict — Conflict history can constrain subsequent re-eligibility
- 8.3.23: E=PadaFinalM∧NextConsonant — Boundary qualification is independent of adjacency


## E3-3748

E3-3748: 3 E1→E3, 5 deeper local examinations, 36 new directed dependency candidates, 104 synthetic comparisons (9 differences); complete audits 0.
- 1.4.20: For documented ऋक्वत्: K permitted AND J suppressed; do not infer globally simultaneous designations. Validity prescription can license a combination of otherwise competing classification effects
- 2.4.42: E=Han ∧ Liṅ ∧ Ārdhadhātuka; after deletion preserve relevant vowel-final status for 7.2.3. Instructional notation and deleted segment history affect later operations
- 3.2.158: E=CharacteristicAgent ∧ (ListedOperand ∨ SupplementaryŚīṅ); original and supplementary domains kept separate. A seemingly redundant instruction can support inferential authorization; supplementary coverage distinct from literal enumeration
- 4.3.148: For qualified vrīhi modification: Puroḍāśa ? {Mayaṭ} : {Aṇ} (local contrast). A lexical group default may have a product-specific exception while remaining valid elsewhere
- 5.1.46: E=Pātra ∧ MeasureSense ∧ SowingRelation; separate marker effects. Which default an exception overrides provides evidence for operand semantics
- 6.2.149: E=Compound ∧ Kta ∧ ActorState ∧ Kāraka; Result may also arise independently under Bhāva rule. Broad semantic operation class plus independent alternative authorization
- 7.1.51: E=Kyac ∧ ((AśvaOrVṛṣa ∧ MatingDesire) ∨ (KṣīraOrLavaṇa ∧ Craving)); later commentary guard, not literal sūtra alone. Lexical operands require different sense-specific guards; inherited register may terminate without operation termination
- 8.3.24: E=(N∨M) ∧ ¬PadaFinal ∧ NextJhal. Inherit operand and replace previous contextual condition independently
Synthetic inputs may be unreachable; no Sanskrit derivation or implementation test.


# E3-3751 — 2026-12-21

Same continuous iteration; predecessor E3-3748, 26 entries checked. Eight local examinations, no complete scholarly audits. Anvaya, models and dependency classifications are editorial reconstructions.
- 1.4.21: PluralByRule = CountApplicable ∧ RoleReferentCount>2; independent numberless affix authorization is not ruled out — Count the selected semantic referent rather than its parts or magnitude; restrict a mapping only on its defined domain
- 2.4.43: OptionBy44 = Han ∧ Luṅ ∧ Ātmanepada; not (Luṅ ∨ Liṅ) — Separate the scope of current authorization from scope of next-rule optionality; inspect instruction-time properties independently
- 3.3.164: E = AfterMuhūrta ∧ (Direction ∨ Permission ∨ Occasion); local options = {Liṅ, Loṭ, Kṛtya}; newly licensed Liṅ specifically in Occasion per later commentary — Distinguish new authorization from preservation of existing alternatives and redundancy on a subdomain
- 4.4.142: E = Vedic ∧ (Base=Sarva ∨ Base=Deva) ∧ Svārtha; NamingRequired is disputed — A compound-like enumeration in instruction can refer distributively to independent bases; distinguish literal list from combined lexical operand
- 5.1.47: E=∃r∈{interest,revenue,profit,duty,gratuity}: Paid(q,r,c); role_of(c,r) is relation-specific — Distributive predicate application and semantic role type are independent; syntactic locative need not encode one physical relation
- 6.4.149: E=YOriginInListed ∧ Penultimate(VisibleState) ∧ BhaCurrent ∧ ContextAllowed; for the local two deletion events: Visible(a-loss_aṇ)=true, Visible(a-loss_ī)=false relative to y deletion. Supplementary domain guards not yet globally resolved. — Visibility is a relation between operation events and their conditioning supports, not merely between rule IDs; inherited component ancestry and current operand boundary both matter
- 7.1.52: E=Pronoun ∧ AvarṇaFinal ∧ AffixID=GenPluralĀm; target=Ām, not pronoun; locative qualifier retained for 7.1.53 — When multiple relational markers coexist, resolve operation target independently of downstream condition inheritance; affix homographs need distinct identities
- 8.3.25: If E=Sam∧Rāj∧Kvip then choose identity replacement m and block competing anusvāra; an explicit identity replacement is not an absent instruction — Identity transformations can carry exclusion and inheritance effects despite unchanged surface value


## E3-3754 — December 21, 2026

- 1.4.22: Distinguish cardinality of categories from cardinality of their instances. (N(1)=singular; N(2)=dual; number of category types {1,2}=2, not 1+2=3.)
- 2.4.44: A local rule changes mandatory replacement into optional replacement without changing the earlier domain globally. (Eligible han+luṅ: {vadha,han} if Ātmanepada, otherwise {vadha} under prior rule; Liṅ outside this relaxation.)
- 3.2.159: A compressed metalinguistic element can denote a terminal affix class and alter a syntactic relation downstream. (Eligible = RootInQualifiedSet ∧ CharacteristicAgent; for ru-derived form, object-genitive blocked by u-final criterion of 2.3.69.)
- 4.1.155: Distinguish surface base named in a prescription from the underlying eligible base; a transformation can be coupled to affix selection. (E=OriginalBase∈{Kosala,Karmāra} ∧ Descendant; phiñ and base adjustment are coupled; derived gotra route has separate qualification.)
- 5.1.48: Semantic membership persists through qualified transformations; do not replace it with terminal-affix matching. (E=PaymentRelation ∧ (OrdinalMeaning ∨ QualifiedArdha); no requirement of final ordinal affix only.)
- 6.1.159: A transformed lexical representation can distinguish homographic root classes; feature containment differs from terminal matching. (E=Ghañ ∧ (BhavādiKṛṣ ∨ RootContainsĀ); select last vowel; otherwise independently applicable accent rules.)
- 7.1.53: Nipātana can coexist with a general rule; subordinate constituent qualification is independently scoped. (E=QualifiedTri ∧ Ām; compound subordinate status alone not exclusion under later commentary; Vedic alternate separately.)
- 8.3.26: Ordered multi-symbol context and its direction matter; preserve supplementary branch separately. (Original: finalM∧NextH∧NextNextM → {m,anusvāra}; supplement maps following y,v,l to nasalized same sound as alternative.)

112 synthetic comparisons; 19 differences, not Sanskrit error rates.


## E3-3757 — local abstract models
- 1.4.23: K(x,a)=IntendedParticipant(x,a); role-specific guard R_i independent of K; K does not entail Agent. — Avoid circular role definitions: participant predicate precedes narrower role classification.
- 2.4.45: If Iṇ and luṅ, {gā}; if Ik and luṅ, {gā} under supplementary authorization. — Explicit restatement can reset correlated inherited guards.
- 3.3.165: Given prior options {liṅ,loṭ,kṛtya}, if sma AND domain AND after_muhūrta then {loṭ}; otherwise leave prior authorization unchanged by this rule. — A contextual particle can selectively collapse a previously authorized operation set.
- 4.2.143: For mountain base and residual relation, direct affix {छ}; with nonhuman meaning 4.2.144 offers {छ,अण्}; secondary अण् on derived पर्वतीय is a distinct proposed pathway. — An exception at one derivational level need not preclude an operation on a subsequently derived base.
- 5.1.49: E=BhāgaMeasure AND Payment; Allowed={yat,ṭhan}. No conversion to modern money. — Unit semantics determines operation and the competing default.
- 6.2.150: E=KārakaPredecessor AND AnAffixFinal AND (ActionSense OR ObjectSense); local final accent if E, otherwise no new accent by this rule. — Technical affix identity does not determine semantic role; accent depends on both.
- 7.1.54: E=(shortFinal OR Nadī OR ĀpFinal) AND GenPluralĀm; augment affix onset only. — Identical affix text can have distinct technical identities; placement and eligibility are separate.
- 8.3.27: if FinalM AND next=H AND next2=N: {N,Anusvāra}; otherwise no new authorization by 8.3.27. — Ordered lookahead and preservation of the nonapplication alternative are distinct from ordinary assimilation.
96 comparisons; 16 differences, synthetic not grammatical error rates.


## E3-3760

- 1.4.24: E=Kāraka AND IntendedSeparationLimit; physicalStationary is not necessary. — Reference-role stability is not physical immobility.
- 2.4.46: E=Iṇ AND Ṇi AND NOT Cognition; separate ik extension. — Semantic guard is not a surface-root guard; separate root equivalence can extend scope.
- 3.2.160: E=Root∈{sṛ,independent ghas,ad} AND HabitualAgent; kit blocks qualified guṇa. — Independent lexical origin and substitute origin are different; affix markers govern downstream operations.
- 4.3.149: E=(Tila OR Yava) AND (Modification OR QualifiedPart) AND NOT Name; mayaṭ when E. — Naming status changes affix selection; a later suffix does not identify the earlier rule.
- 5.1.50: E=Group AND Action∈{harati,vahati,āvahati} AND (ExplicitBhāraCompound OR LoadSense). — Two alternative accepted interpretations can authorize different surface bases; retain provenance.
- 6.4.150: E=Bha AND TaddhitaOwnedY AND PrecedingConsonant AND PenultimateInRelevantView AND FeminineĪ; alternate view retains intervening a by rule necessity. — An inherited token can change grammatical role from context to target; visibility governs which positional representation is tested.
- 7.1.55: E=(ṢaṭClass OR Catur) AND NumeralPrincipal AND GenPluralĀm. — Local extension can avoid widening a shared designation and triggering unrelated rules.
- 8.3.28: If wordFinal AND next∈śar AND nasal∈{ṅ,ṇ}: {identity, augment(mapping[nasal],owner=priorWord)}. — Boundary ownership, not just the inserted segment, affects future rules.

86 synthetic comparisons, 9 differences, 77 identical. Not grammatical error rates.


# E3-3763

- 1.4.25: E=FearOrProtect AND Kāraka AND FearCause; reduction via conceptual separation is alternative — Relational cause and physical location differ; abstract semantic relation can subsume specialized rule.
- 2.4.47: E=Iṇ AND San AND NOT Cognition; downstream long-vowel behavior differs by origin in passive examples — Substitution provenance and selective inheritance are independent.
- 3.3.166: E=Adhīṣṭa AND Sma; temporal guard absent; replace liṅ by loṭ locally — A later exception can retain a trigger and operation while terminating a previous time condition.
- 4.4.143: E=Vedic AND Base∈{Śiva,Śam,Ariṣṭa} AND KaraSense AND GenitiveCompatibility; naming flag unresolved — Semantic relation in rule notation need not equal the surface case of explanatory paraphrase.
- 5.1.51: E=ActionRelation AND OrderedPair(Base,Affix); competing ṭhak displaced locally — Ordered mapping and default suppression are distinct from semantic lexical qualification.
- 6.1.160: E=GroupMember AND MemberSpecificGuard; final udātta is not confined to ghañ — A lexical exception group contains member-specific predicates and morphology as well as accent.
- 7.1.56: Explicit E=Vedic AND GenPlural AND (Śrī OR Grāmaṇī); prior route Nadi OR ShortFinal; incremental authorization differs by parse — One rule can make an already optional result obligatory for one operand and introduce a new result for another.
- 8.3.29: E=PadaFinalḌ AND NextPadaInitialS; branch ∅ or dhuṭ owned by next; cartva→t; ownership controls retroflexion — Same inserted value with different ownership yields different downstream boundary behavior.

Synthetic comparisons: 88; differing 10. Not derivation proofs.


## E3-3766 — local mathematical refinement

- 1.4.26: E=ParāJi ∧ Unbearable ∧ Participant; alternative 1.4.24 via conceptual separation. Sense-specific semantic role; alternative derivation does not erase the original rule.
- 2.4.48: E=Iṅ ∧ San; output Gam; Pada=source-licensed ātmanepada. Substitution does not imply loss of relevant original grammatical properties.
- 3.2.161: E=Characteristic ∧ ListedRoot ∧ (root≠Bhañj ∨ Karmakartṛ). A common affix enumeration can have member-specific semantic roles.
- 4.1.156: E=AṇTerminal ∧ (VowelCount=2) ∧ Descendant. Technical affix ancestry and structural vowel count are separate predicates; a counterexample to one route need not be globally forbidden.
- 5.1.52: E=QualifiedMeasure ∧ (Capacity ∨ Collecting ∨ Cooking); cooking does not entail capacity. Do not conflate real-world correlations with grammatical semantic entailment.
- 6.2.151: E=Kāraka ∧ ListedSecondMember; prior 6.2.150 handles action/object subset; explicit 151 adds coverage of instrument/locus in named cases. A shared lexical group can be reused across compound construction and accent; new rule fills a semantic coverage gap.
- 7.1.57: E=Vedic ∧ GoGenPl ∧ MetricalPadaEnd; if E then {Nuṭ, ordinary branch} locally. Prosodic boundary differs from ordinary word boundary; optionality can preserve two attested outcomes.
- 8.3.30: E=PadaFinalN ∧ NextS; local hypothetical Ru=OtherGuards ∧ Visible(Dhuṭ) ∧ Visible(Cartva); both false under cited visibility. Visibility of a chain of transformations differs from visibility of its final output; one hidden prerequisite can suffice to block earlier rule.

88 abstract comparisons, 11 differences. Not a derivation test.


## E3-3769 — local mathematical research
- 1.4.27: E=Prevention ∧ Kāraka ∧ IntendedBlockedTarget. Semantic role is not equivalent to desire or incidental location.
- 2.4.49: E=Iṅ∧Liṭ; output carries explicit Gāṅ marker; precedence locally Gāṅ before Eś. Preservation of operative properties is distinct from transfer of literal form; specificity of conditioning affects order.
- 3.3.167: E=TimeUpapada∧Praiṣādi; nominative alone insufficient; local output set may include lyuṭ. Inherited semantic guard can exclude cases that surface syntax cannot distinguish.
- 4.2.144: If parvata & śaiṣika: human→{छ}; nonhuman→{छ,अण्}. The same lexical predicate can denote conventional or compositional meaning depending on rule context.
- 5.1.53: E=ListedMeasure∧(Capacity∨Collecting∨Cooking); if E {ख,ठञ्}. Optional exception retains independently established default; measure classification determines which default.
- 6.4.151: E151=ConsonantBeforeY∧DescendantOwnedY∧NextTaddhita∧¬StartsĀ; E150 distinct ī pathway. Repeated term can clarify inheritance without changing correct extension; independent predecessor route must survive.
- 7.1.58: E=Dhātu∧IndependentShortIIt; insert at instruction stage, not arbitrary suffix i. Technical marker atomization and operation stage affect later eligibility.
- 8.3.31: E=PadaFinalN∧NextŚ; if insert, owner=previous; local ChPossible additionally requires appropriate downstream guards. Insertion ownership affects downstream eligibility; alternate interpretive solution to retroflexion kept separately.

92 comparisons; 14 differences. Synthetic countermodels only.


## E3-3772
- 1.4.28: E=concealmentIntent ∧ intendedObserver ∧ selfNotSeenDesired. Intent and role direction, not realized outcome.
- 2.4.50: E=Iṅ ∧ (Luṅ ∨ Lṛṅ); outcomes={gāṅ,iṅ}. Alternative paths retain distinct downstream conditions.
- 3.2.162: E_K=Characteristic ∧ (VidKnowledge ∨ ((Bhid∨Chid)∧Karmakartṛ)); alternative E_T permits agent. Sense-indexed root identity and competing semantic interpretations.
- 4.3.150: E=Vedic ∧ vowelCount=2 ∧ (Modification∨Part); subtract 4.3.151 exceptions. Register-sensitive extension plus locally scoped exception.
- 5.1.54: E=Dvigu ∧ listedMeasure ∧ intendedSense; branches={ṣṭhan,kha,ṭhañ}; Luk only qualified ṭhañ branch. Precedence depends on affix path; deletion cannot erase purpose of specific prescription.
- 6.1.161: E=ActualUdāttaDeleted ∧ FollowingAnudātta ∧ conditionedByFollowing; if E set first accent U. Accent reassignment depends on causal deletion event, not absence of prior accent alone.
- 7.1.59: E=Mucādi∧Śa; supplementary E=nasalListedVariant∧Śa; deletion then insertion only for latter. Provenance-sensitive replacement of a nasal; pattern-defined subset not all adjacent entries.
- 8.3.32: E=ShortVowel∧FinalNgam∧NextVowel∧Boundary; mapping ṅ→ṅ, ṇ→ṇ,n→n. Ordered mapping, ownership and explicit mandatory reset; alternative boundary analyses.

92 synthetic comparisons; 15 differences.


E3-3775 1.4.29: E=Instructor∧DisciplinedLearning∧Kāraka; general derivability alternative separate. Information transfer need not deplete source; semantic instructional relation differs from ordinary auditory reception.


E3-3775 2.4.51: E=Iṅ∧Follow(Iṅ,Ṇi)∧(Follow(Ṇi,San)∨Follow(Ṇi,Caṅ)); outputs {retain,replace}. Nested relational guards; same case notation need not refer to same operand.


E3-3775 3.3.168: E=TimeUpapada∧Yad∧Praiṣādi; if E select Liṅ over Tumun. Lexical trigger and inherited semantic guard jointly define exception domain.


E3-3775 4.4.144: E=Vedic∧Base∈{śiva,śam,ariṣṭa}∧Bhāva; same affix as 4.4.143. One output may have distinct semantic derivations; explicit scope endpoint.


E3-3775 5.1.55: Branches={Ṣṭhan,Kha,Retain(Ṭhañ),Luk(Ṭhañ)}; count=4. Optional deletion is branch on affix ancestry; textual three-way proposal distinct from four surface pathways.


E3-3775 6.2.152: E=LocativeAntecedent∧FinalMemberPuṇya; output final udātta; default depends on lexical analysis. Same output spelling is insufficient for accent; different theoretical default routes converge.


E3-3775 7.1.60: E=ListedRoot∧ActualJhalInitial; masj position before final j; iṭ branch alters actual guard. Insertion location and event-conditioned eligibility distinct; unusual position preserves later deletion.


E3-3775 8.3.33: E=MayBefore∧Uñ∧AcAfter; if v selected, VisibleTo(8.3.23)=false; early-placement counterfactual true. Rule location changes visibility even when local replacement is identical.

# Continuation from E3-3775 — E3-3778

2026-12-21. Same continuous research; 3 initial commentary examinations and 5 deeper examinations. No complete audit.
- 1.4.30: E=BirthOrArising∧Kāraka∧(MaterialCause∨AuxiliaryCause)
- 2.4.52: E=AsRoot∧Ārdhadhātuka∧¬QualifiedAnuprayoga
- 3.2.163: E=ListedRoot∧CharacteristicAgent; BlockGuṇa=Kit∧OtherwiseApplicable; Tuk=Pit∧ShortVowel∧Kṛt
- 4.1.157: E=UdicyaAnalysis∧TechnicalVṛddha∧¬Gotra∧Descendant; overlap with KāriIñ → Phiñ
- 5.1.56: E=PrathamāCompatible∧(ShareOf∨PriceOf∨WageOf); select affix by separate qualified prescription
- 6.4.152: E=DescendantOwnedY∧PrecedingConsonant∧(Kyac∨Kyaṅ∨Cvi)
- 7.1.61: Num(s)=1; Num(V(s))=1; V(s)=1; V(Num(s))=0 in qualified overlap
- 8.3.34: E=PadaFinalVisarga∧Saṃhitā∧NextKhar∧¬LocalException; Inherit(8.3.15,8.3.34,khar) not interval-wide

## Counts

3 E1 → E3; 5 deeper E3 examinations; 54 new dependency candidate pairs; 98 synthetic comparisons (77 agreement, 21 disagreement). Original fields unchanged.

Full Sanskrit Documents page inaccessible this run; bounded commentary pages available. Three fresh GRETIL and repository comparisons. Independent manuscripts not consulted. All mathematical predicates editorial.



## E3-3781
- 1.4.31: E=Kāraka AND FirstManifestationLocus; MB alternative SeparationSource — First observable locus is not necessarily material cause. Compound-internal inheritance needs explicit evidence.
- 2.4.53: E=Brū∧Ārdhadhātuka; Ātmanepada qualified by inherited function and agent-directed result — Substitution carries selected operational properties without keeping pronunciation-only characters.
- 3.3.169: E=AgentFitness; alternatives={kṛtya,tṛc,liṅ}; preserve existing alternatives by explicit restatement — New authorization need not suppress previous options when expressly retained.
- 4.2.145: E=ListedBase∧CountryDenotation∧BhāradvājaRegion; not merely semantic relation to Bhāradvāja — A contextual qualifier may restrict the input base rather than meaning of the affix.
- 5.1.57: E=MeasureOf(x,y); count or physical measure can qualify; disputed branch LukBlockedByReauthorization — Numerical extent and physical measure can share a semantic domain without being identical everywhere.
- 6.1.162: E=Root; accentTarget=lastVowel(root), not lastVowel(word) — Accent assignment is constituent-local, not a global last-character operation.
- 7.1.62: Block=Radh∧ItInitial∧¬Liṭ; do not equate with Allow=ItInitial∧Liṭ — Negative guard intersection is not equivalent to reversing a positive restriction; marker provenance affects downstream deletion.
- 8.3.35: E=Visarga∧KharNext∧ŚarAfterKhar∧Saṃhitā; local allowed output={visarga} — Explicit identity replacement can suppress multiple alternatives; order-sensitive context and visibility matter.
68 synthetic comparisons, 12 disagreements; not empirical errors.


## E3-3784 — provisional local models

- 1.4.32: E=Giving AND ObjectOf(g,gift) AND IntendedRecipient(g,recipient,gift). Role(gift,giving)≠Role(gift,connecting). Supplementary action model separate. — Role is indexed by action and relation, not permanently assigned to an entity.
- 2.4.54: E=Cakṣiṅ AND Ārdhadhātuka; voice after replacement subject to ñ and agent-benefit qualification (1.3.72). — Explicit replacement metadata can defeat an inherited property; alternative spelling mechanisms may differ in visibility.
- 3.2.164: E=Gam AND Characteristic; exceptional pair {kvarap,nasal-delete}; ordinary deletion predicate need not hold. — An exceptional listed form may authorize a coupled operation even when one normal precondition is absent.
- 4.3.151: Block=OtherwiseMayaṭ AND (ContainsShortU OR Vardhra OR Bilva). ContainsShortU≠EndsShortU; long ū alone not trigger. — Feature containment and duration restriction are independently encoded; exclusion of one operation does not erase fallback rules.
- 5.1.58: E=Number AND domain∈{Name,LivingGroup,Text,Study}; dimension=label/member/chapter/repetition respectively; supplementary stoma not part of this list. — The same cardinality is typed by its counted entity; naming may be self-denoting rather than a measure relation.
- 6.2.153: E=InstrumentalPrior AND (DeficiencyMeaning OR LiteralKalaha); variant E also admits LiteralArtha. Target=last vowel of latter constituent. — Lexical and semantic matching can coexist within one rule; alternate parses yield distinct eligibility sets.
- 7.1.63: E=Rabh AND VowelInitial AND NOT(Śap OR Liṭ) — A phonologically eligible suffix may be excluded by its technical ancestry.
- 8.3.36: E=Visarga AND ŚarNext; base outputs={visarga,s-derived}; supplementary add deletion if NextNextKhar. — Optional identity and optional deletion are distinct branches; an additional guard changes output set cardinality.

74 synthetic cases; 58 agreements. Not derivation validation.


## E3-3787
8 local examinations; 3 E1→E3; 5 deeper; 51 new directed candidate pairs; 86 synthetic comparisons (74 agree, 12 differ). No complete audit.

- 1.4.33: E=RuciSense AND Experiencer AND OtherAgentCausesDesire — Role assignment requires causal direction, not simply desire or a root spelling.
- 2.4.55: If Cakṣ and Liṭ: {Khyāñ,Cakṣ}; otherwise this rule does not change default — Optionality changes authorization set, not merely spelling.
- 3.3.170: E=Agent AND (Necessity OR Indebtedness); OvertUpapada not a required guard — Semantic qualification on affix meaning differs from syntactic co-occurrence.
- 4.1.158: If Group AND Descendant AND branchChosen: require kuk+phiñ; newly authorized set = {kuk} if phiñ already licensed, else {kuk,phiñ} — Coupled instructions may introduce one or two new authorizations depending on prior state.
- 5.1.59: For k=2..10, numerical denotation=10k; pañkti metrical denotation=5, row sense need not have cardinality 5. Lexical agreement independent of counted objects. — Separate numeric denotation, lexical realization and grammatical agreement; retain competing analyses.
- 6.4.153: If ListedDerivedBase AND Bha AND FollowingTaddhita AND TargetCha: (kuk,cha)→(kuk,∅); neither delete kuk nor just y. — Joint authorization need not entail joint removal; explicit target overrides correlated removal.
- 7.1.64: E=Labh AND VowelInitial AND NOT(Śap OR Liṭ); next rule inherits Labh, not Rabh — Separate rules with identical local effects can control future inheritance.
- 8.3.37: If Visarga AND Ku or Pu AND NOT ŚarAfterStop: {Visarga, Jihvāmūlīya if Ku else Upadhmānīya}; protected context {Visarga} — Ordered sound mapping, pronunciation notation and exception visibility are independent.


## E3-3790 — local research, not implementation
- 1.4.34: Intended addressee is distinct from semantic object and actual receipt. Model: E = listedRoot ∧ intendedAddressee ∧ kāraka; actual comprehension not a necessary condition in this local reading
- 2.4.56: An explicitly enumerated exception can also receive a compressed class interpretation; lexical naming constrains replacement. Model: Base guard Aj ∧ ārdhadhātuka ∧ ¬(Ghañ∨Ap); separate supplement Kyap exclusion and Val-initial optional retention
- 3.2.165: Reading a compact rule as a final lexical output can erase its reusable operation in the next rule. Model: E = Jāgṛ ∧ characteristicAgent; operations include ūka, with independent tṛn alternative
- 4.3.152: One lexical list may override different defaults; one member has its own semantic restriction. Model: E = materialOrPart ∧ groupMember ∧ (base≠Tāla ∨ bow); output aṇ
- 5.1.60: A broader semantic category needs explicit coverage rather than reuse of a narrower conventional term. Model: E = N∈{5,10} ∧ Varga; outputs {Ḍati,Kan}
- 6.1.163: A marker can control an aggregate larger than its own constituent. Model: If Cit: Target=LastVowel(relevant marked substitute or base+affix aggregate); not LastVowel(affix) universally
- 7.1.65: Prospective conditioning can determine an operation before its conditioning affix is selected. Model: Early: labh→lambh→ṇyat; late: labh→yat→lambh. Same unaccented form, different accent predictions.
- 8.3.38: Examples are not necessarily exhaustive; boundary and derivational provenance independently constrain replacement. Model: Core=Visarga∧KuPu∧¬PadaInitial; supplements separately constrain Avyaya and Ru origin in Kāmya


## E3-3793
- 1.4.35: E=DebtSense AND Creditor(x) AND Karaka(x,a); Directed obligation role is distinct from possession and location
- 2.4.57: E=Aj AND Lyut; result set={retain,replace}; Resolve a compressed designation via contextual possibility, not matching visible characters
- 3.3.171: K=(Necessity OR Debt) AND (Bhava OR Karman OR qualifiedExceptionalAgent); overlap with Ṇini only on qualified agent branch; Competing operations need overlapping semantic domains before blocking can arise
- 4.1.159: Allowed pairs (phiñ,kuk)={(1,1),(1,0),(0,0)}; not (0,1); Nested optionality gives three branches, not four independent combinations
- 5.1.61: E=Vedic AND Varga AND n=7; 7 groups each of size 7 => 49 in Sāyaṇa local explanation; Nested group count differs from group size, register guard distinct from numeric value
- 6.2.154: E=Instrumental AND Miśra AND NOT Prefixed AND NOT Sandhi_i; Sandhi_i parameterized by commentary interpretation; Explicit local exclusion can imply broader default matching elsewhere; semantic relation is not phonetic sandhi
- 7.1.66: E=UpaLabh AND IntendedY AND Praise; num changes affix selection; Contextual evaluation may alter future morphological selection without changing underlying root sense
- 8.3.39: Within local eligible domain output=ṣ if iṇ else s; outside domain do not apply either by this rule; Concurrent inherited alternatives need disjoint condition partitions, not destructive overwrite

## E3-3796

- 1.4.36: Under Nyāsa/Bālamanoramā: most_intended -> karma; intended_only -> sampradana; mere_topic -> genitive relation (later account); otherwise no assignment here. Alternative tradition kept separate. — Degree and construal of intention determine classification; competing traditions must not collapse
- 2.4.58: E=QualifiedGotraAncestry AND YuvanMeaning AND affix in {aṇ,iñ}; if E luk(affix); supplements separate — Identical surface forms do not imply identical genealogical or affix ancestry
- 3.2.166: E=ListedRootIdentity AND YaṅAncestry AND CharacteristicAgent; output ūka; nasal-deleted reference resolves to daṃś; other operations separate — Derivational ancestry and anticipatory normalized root references are distinct from current spelling
- 4.3.153: E=GoldDenotation AND ProductSense AND MeasureSpecified; choose aṇ instead of applicable local default — Semantic class can be wider than literal lexeme; measure qualification independently selects operation
- 5.1.62: E=n∈{30,40} AND NamedBrahmana AND ChapterCount; register is not a guard — Denoted entity and context of utterance are independent; named textual cardinality is typed
- 6.4.154: Visible(tṛ)=false for both lopa and luk; local AffixConditionAvailable(lopa)=true, (luk)=false for aṅga via 1.1.62; guṇa if independently eligible — Deletion mode affects retained derivational functionality; surface absence does not uniquely specify semantic state
- 7.1.67: Within khal/ghañ and labh, E_num=HasUpasarga; outside this subdomain this rule does not decide E_num — Restriction direction matters: conditional necessity is not a biconditional
- 8.3.40: E=ListedLexeme AND GatiDesignation AND Visarga AND KuPuContext; no nonwordinitial guard here — Technical designation and lexical identity determine phonetic transformation; selective inheritance termination

# E3-3799
- 1.4.37: E=RelevantSense AND DirectedAnger AND Kāraka — Semantic target is not simply the object associated with an emotion.
- 2.4.59: E=GroupMembership AND YuvanAffix; open class membership requires evidence — Open lexical class cannot be treated as a closed enumerated list.
- 3.3.172: If AbilitySense then {Liṅ,Kṛtya}; otherwise no authorization from this rule — Preserve competing affix authorizations; meaning may be implicit.
- 4.1.160: Eligibility is a partial lexical relation B(base), not an unconstrained binary choice; E=Descendant AND NonVrddha AND tradition-qualified AND B(base) — Bahulam variability can include lexical nonapplication; do not assign independent universal optionality.
- 5.1.63: E=WorthinessToReceive(x,y) AND AccusativeCompatible(y); affix choice independent — Paraphrase can require an implicit predicate to preserve argument structure.
- 6.1.164: If CitTaddhita and local conflict, final accent wins over ÑitInitial; other accent rules not modeled — Priority is operation-specific; overriding one marker effect need not remove its other effects.
- 7.1.68: Block=Labh AND KhalOrGhañ AND UpasargaSet∈{{su},{dur}} — Count technical prefix roles rather than visible preceding elements.
- 8.3.41: E=UnderlyingShortIorU AND NonAffixVisarga AND KuPu AND NOT QualifiedException — Rule-specific visibility may preserve pre-vṛddhi/pre-pluta conditioning; provenance also matters.


## E3-3802 — provisional research abstractions

- 1.4.38: A contextual feature can change a semantic-role label without changing the participant. Model: If listed root and directed anger and prefix then Karman; if same domain without prefix, Sampradāna (1.4.37).
- 2.4.60: The same textual operator can qualify an entity in one rule and express variation elsewhere. Model: If EasternGotra and IñAncestry and YuvanAffix then mandatory Luk.
- 3.2.167: A lexical entry can encode a derived root expression; uninterrupted activity is semantic, not a repetition count. Model: E=ListedRootExpression AND CharacteristicAgent; Ajasa=Negative(Jas); continuity sense separately licensed.
- 4.3.154: Reasserting an already authorized operation can suppress a competing alternative without adding a new operation. Model: If (AnimateDenotation OR RajatadiMember) AND ProductOrPart then Añ; competing default depends on base and accent.
- 5.1.64: Semantic frequency and execution modality are independent. Model: E=GroupMember AND HabitualDeserving; not a blanket Mandatory(Affix) reading of nitya.
- 6.2.155: Negative classification depends on the scope and target of negation, not merely the presence of a negative token. Model: E=Nañ AND DirectNegation(DerivationalProperty) AND Taddhita AND MeaningIn{Sampādin,Arha,Hita,Alam}; assign final accent.
- 7.1.69: Optionality is a function of context; inheritance may recombine separately inherited conditions. Model: If Labh AND CiṇOrṆamul then {Num} if Prefixed else {Num,NoNum}; otherwise rule outside domain.
- 8.3.42: Lexical identity alone does not confer a technical designation or optional operation. Model: If Tiras AND Gati AND KuPu then optional s; other permitted outputs evaluated separately.

## E3-3805 — 2026-12-22
- 1.4.39: E=ListedRoot AND FortuneInquiry AND SubjectOfInquiry — Information subject is distinct from requester and respondent; an explicit condition may clarify an inherited relation.
- 2.4.61: Delete=PriorLuk AND NOT Taulvalyadi — An exception set can inhibit a deletion without inhibiting the underlying affix selection.
- 3.3.173: E=WishForUnattainedDesiredResult; branches={Liṅ,Loṭ}; declarative report does not trigger — Separate textual placement can preserve downstream inheritance and change conflict precedence simultaneously.
- 4.1.161: JātiBranch=Manu AND Jāti; Affix∈{Añ,Yat}; Ṣuk jointly authorized; plural descendant-luk is not licensed merely by Añ — Lexical ancestry does not entail semantic category; augmentation ownership and later eligibility must remain separate.
- 5.1.65: Substitution=QualifiedDerivation AND AffixIntroduction; ordinary paraphrase does not imply substitution — A stem alternation can depend on jointly authorized affix introduction, not semantic equivalence alone.
- 6.4.155: Ti(s)=s[lastVowelIndex:]; DeleteTi(s)=s[:lastVowelIndex]; Transfer(f) only if qualified base-directed operation, not affix-internal — Typed operational analogy transfers behavior at the appropriate target, not every property of the reference environment.
- 7.1.70: E=Sarvanamasthana AND ((Ugit AND NominalHistory) OR QualifiedAnc) — Historical classification can license an operation even if a constituent has subsequently acquired a root designation.
- 8.3.43: E=ListedNumeralAdverb AND RepetitionSense AND QualifiedFollowingClass; branches={ṣ,visarga} in documented simple cases — Numerical identity does not imply the semantic type of counting; count of action recurrence differs from constituent cardinality.
Finite countermodels: 64 cases; 52 identical, 12 different; not empirical accuracy or Sanskrit derivations.

## E3-3808
1.4.40: E(x)=Promise(a2) ∧ Prefix∈{prati,āṅ} ∧ Prompt(a1,a2) ∧ Agent(x,a1) — Cross-event role assignment; earlier action’s agent receives a role in later action.
2.4.62: E=Tadrāja ∧ OwnDenotationPlural ∧ NonFeminine; surface plural alone insufficient — Attribute a numerical property to its semantic owner before applying deletion.
3.2.168: E=(SanDerived ∨ WishĀśaṃs ∨ Bhikṣ) ∧ CharacteristicAgent — Distinguish a suffix-class reference from a homographic root; resolve lexical sense independently.
4.3.155: E=PriorÑit ∧ PriorSense∈{product,part} ∧ NewSense∈{product,part} — Eligibility can require the semantic provenance of a previous operation, not merely its marker.
5.1.66: E=Daṇḍādi ∧ Deserving; no Habitual guard — Selective withdrawal of inherited semantic restriction; polysemy can be explicitly accepted.
6.1.165: E=Kit ∧ Taddhita; target=final vowel in qualified accent domain — Marker-driven operation has an inherited type restriction; override applies to accent, not every other function.
7.1.71: E=RootIdentity(Yujir) ∧ Sarvanāmasthāna ∧ ¬Compound — Technical root identity and structural embedding are independent conditions.
8.3.44: E=IsUsVisarga ∧ NextKuPu ∧ SemanticDependence; optional ṣ; baseline depends on derivational analysis — Phonological adjacency is insufficient; semantic dependency and derivational analysis can control sandhi.
72 synthetic comparisons; 64 agreements. Not grammatical accuracy.


## E3-3811 — local abstractions, not implementation

1.4.41: E = correctRoot ∧ (anu ∨ prati) ∧ priorAgent ∧ encouragement — Typed root identity and cross-event role assignment; disjunction rather than joint prefixes.

2.4.63: E = listed ∧ laukikaGotra ∧ ownPlural ∧ nonFeminine — Same semantic label can have domain-dependent extension.

3.3.174: E=blessing ∧ aggregateName; eligible set={ktic,kta} — Scope of semantic guard may be the entire derived expression; reauthorization prevents displacement.

4.1.162: G(x,a,c)=Descendant(x,a) ∧ distance(x,a)≥2 ∧ Intended(c,x,a) — Relational designation must be indexed by selected reference entity and contextual intent.

5.1.67: E=Vedic ∧ deserving; operation=yat — Accent-marked inheritance can select non-adjacent technical item.

6.2.156: E=directNeg ∧ taddhita ∧ exactYaYat ∧ ¬tadartha — Surface suffix identity is insufficient; semantic purpose and technical affix marker identity independently guard accent.

7.1.72: E=neuter ∧ jhalOrVowel ∧ sarvanāmasthāna; overlapping authorization resolves to one insertion in Kāśikā model — A defeated competing authorization need not re-trigger merely because its guard remains true; alternatives in Bhāṣya retained.

8.3.45: E=compound ∧ isUsVisarga ∧ kuPu ∧ ¬embeddedLatter; then obligatory ṣ; excluded compound not optional by 8.3.44 — Structural membership must be tracked relative to embedded constituents, not flattened token positions.


## E3-3814 — provisional refinements
- 1.4.42: Necessary participation differs from contextually selected instrumental role. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.4.42.htm)
- 2.4.64: Affix identity and its semantic plurality jointly govern deletion. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.4.64.htm)
- 3.2.169: Exceptional specification can select a root-specific transformation bundle without blocking ordinary downstream operations. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.2.169.htm)
- 4.3.156: Analogical reuse may include eligibility conditions, base operations and deletion, not just the affix. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.3.156.htm)
- 5.1.68: Polysemous lexical identity can yield different defeated defaults under one exception. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.1.68.htm)
- 6.4.156: Inherited terms can change grammatical interpretation locally; ordered occurrence selection and coupled transformations matter. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.4.156.htm)
- 7.1.73: Phonological class and grammatical affix type jointly constrain augmentation; apparent redundancy can reveal local visibility. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.1.73.htm)
- 8.3.46: Lexical class references can encompass gender-marked variants while preserving explicit boundary and duration guards. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.3.46.htm)


### E3-3817 — 1.4.43
A={Karaṇa,Karman} if div and most-effective; otherwise general domain only

Role authorization is a set of alternatives, not necessarily a unique label.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.4.43.htm. Provisional local abstraction.


### E3-3817 — 2.4.65
E=listed AND gotra AND ownPlural AND nonFeminine; T=luk

One operation can be extended over heterogeneous affix origins while retaining inherited guards.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.4.65.htm. Provisional local abstraction.


### E3-3817 — 3.3.175
If technicalMāṅ: {luṅ}, or {luṅ,laṅ} with sma; aṭ blocked; homographic mā remains disputed

Typed lexical conditioning selects a special operation set and associated downstream restriction.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.3.175.htm. Provisional local abstraction.


### E3-3817 — 4.1.163
E=parentDescendantDistance>=2 AND livingLineageAncestor AND intendedRelation; yuvan only in local domain

Inherited expression may change syntactic binding; classification can depend on a live relation and exclude another designation.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.1.163.htm. Provisional local abstraction.


### E3-3817 — 5.1.69
R=B×A; |B|=|A|=2, |R|=4 not 2

Equal-length lists need not define a zip operation; evidence can indicate Cartesian pairing.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.1.69.htm. Provisional local abstraction.


### E3-3817 — 6.1.166
E=tisṛ context AND affix=jas; T=udātta on final of jas

Explicit type guards can be needed for structurally embedded cases even where redundant in an isolated domain.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.166.htm. Provisional local abstraction.


### E3-3817 — 7.1.74
E=neuter AND ik AND vowelInitial AND case>=3 AND sameUsageBasis; if E permit analogy branch

Analogy transfers absence of an operation as well as positive operations; identity of semantic basis is required.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.1.74.htm. Provisional local abstraction.


### E3-3817 — 8.3.47
E=listedStem AND compound AND notEmbedded AND nextLiteralPada; T=s

A technical name and its ordinary lexical form must be disambiguated by redundancy and context.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.3.47.htm. Provisional local abstraction.

## E3-3820
- 1.4.44: FixedTermEngagement ∧ EffectiveParticipant ⇒ {sampradāna,karaṇa}
- 2.4.66: E=MultiVowel ∧ Iñ ∧ (East∨Bharata) ∧ OwnPlural ∧ NonFem
- 3.2.170: E=Vedic ∧ KyAncestry ∧ HabitualAgent; separate broader Tattvabodhinī branch
- 4.3.157: E=Uṣṭra ∧ (Product∨Part) ⇒ vuñ; broader animate rule otherwise evaluated separately
- 5.1.70: E=PotMouthSense ∧ FitFor ⇒ {cha,yat}
- 6.2.157: E=Nañ ∧ AcOrKaAffix ∧ Inability
- 7.1.75: E=ListedNeuterConstituent ∧ Case≥3 ∧ VowelInitial; aggregate gender independent
- 8.3.48: KnownMember ∧ Kupvoḥ ⇒ (Iṇ?ṣ:s); keep disputed embedded scope as separate policy
132 finite synthetic comparisons; 123 agreements.


## E3-3823

1.4.45: Loc(x,a) := exists y [Role(y,a) in {agent,object} and Supports(x,y,a)] subject to role precedence; support types distinguished. Relational composition with typed support edges, not unrestricted transitive closure.

2.4.67: BlockLuk = PriorLuk ∧ Member(local_witness,x); unknown/disputed membership unresolved. Versioned exception membership is distinct from parent group membership.

3.3.176: A(m,s) = {luṅ,laṅ} if m∧s; {luṅ} if m∧¬s under 3.3.175; otherwise outside local rules. Sequence-conditioned expansion of authorization, not replacement.

4.1.164: Y_local(x,a)=QualifiedDesc(x,a) ∧ exists b[Brother(b,x)∧Senior(b,x)∧Alive(b)]. Collateral relation is not ancestry; distinct relational edges can authorize the same designation.

5.1.71: R={(yajña,gha),(ṛtvij,khañ)} under deserving guard; separately record supplementary activity sense. Ordered pairing versus Cartesian combinations; compare 5.1.69.

6.4.157: f: B→S ordered 10-element bijection; execute only when independently licensed affix belongs to {iṣṭha,iman,īyas}. Compact indexed mapping must not imply authorization of all affixes for each base.

7.1.76: E = OrdinaryGuard ∨ (Vedic ∧ AttestedContext); not unconditional 2^3 expansion. Evidence-based exceptions may relax multiple independent guards, not all combinations by default.

8.3.49: If Vedic∧Kupvoḥ∧¬Pra∧¬Āmreḍita then add optional s branch, otherwise no authorization here. Optionality can change an existing mandatory rule or authorize a previously absent alternative, with exclusions.

## E3-3826 — 2026-12-22, continuation of E3-3823

3 E1→E3; 5 E3 local revisits; 65 novel dependency candidates; 82 synthetic comparisons (72 equal, 10 different). Complete audits: 0.
- 1.4.46: If Support ∧ ListedRoot ∧ Adhi then Karman else prior role remains outside this rule — Role changes without changing support relation
- 2.4.68: E=ListedPair ∧ Dvandva ∧ GotraAffix ∧ Plural — Pair membership is not union of individual member classes
- 3.2.171: E=Vedic ∧ QualifiedSense ∧ (ListedRoot ∨ AttestedExtension); transfer applicable liṭ effects excluding incompatible type/meaning — Transfer rule effects without retyping the affix or importing all rule definitions
- 4.3.158: A(umā)={vuñ,aṇ}; A(ūrṇā)={vuñ,añ} in qualified sense — Optional override must retain operand-specific fallback, not a pooled fallback
- 5.1.72: E=ListedPractice ∧ Performs ∧ ConventionallyDenotedRole — Participation is not sufficient for conventional lexical authorization
- 6.1.167: E=Catur ∧ Śas ∧ ¬CatasṛPath (local surface of traditional account) — A substitution may preserve selected conditioning without inheriting every accent result
- 7.1.77: If Vedic ∧ Listed ∧ Dual then ī with udātta; competing num suppressed in local overlap — Conflict resolution must retain defeated operation status; phonetic equality does not ensure accent equality
- 8.3.50: E=Vedic ∧ Visarga ∧ ListedNext ∧ ¬Aditi; if E then mandatory s — Termination of inherited modality plus lexical exception; same root may yield multiple typed following forms
Synthetic cases only.

### E3-3829 1.4.47
Support ∧ AbhiNiVis ∧ UsageLicense → Karman; otherwise prior locative outside local authorization
Noncontiguous scoped inheritance; contextual rather than universal optionality
Provisional, not implementation.

### E3-3829 2.4.69
If eligible and Dvandva and Pair68 then {delete}; else eligible → {delete,retain}; competing Kaiyaṭa reading separate
Terminating a scope restriction is not the same as forbidding that scope
Provisional, not implementation.

### E3-3829 3.2.172
ListedRoot ∧ HabitRole → affix; Ṅit → block guṇa; final phonology separate
Metadata marker versus audible stem segment; inherited Vedic restriction can terminate
Provisional, not implementation.

### E3-3829 4.1.165
E = EligibleDesc ∧ Alive(x) ∧ Alive(y) ∧ OtherSapinda(y,x) ∧ SeniorRank ∧ SeniorAge
Repeated predicate can bind to different variables; seniority is multidimensional
Provisional, not implementation.

### E3-3829 5.1.73
Eligible = DoubtEvent ∧ TargetOfDoubt; Experiencer alone insufficient
Typed semantic participant determines lexical designation
Provisional, not implementation.

### E3-3829 6.2.158
E157∨158 = Nañ ∧ Affix ∧ (Inability ∨ Reproach)
Independent semantic grounds can authorize one operation; negative literal need not encode incapacity
Provisional, not implementation.

### E3-3829 7.1.78
Block(Num) iff Abhyasta ∧ Śatṛ ∧ NumCandidate; intervening rule position immaterial
Resolve prohibition target by operand compatibility, not nearest preceding operation
Provisional, not implementation.

### E3-3829 8.3.51
E = Vedic ∧ Ablative ∧ Visarga ∧ NextPari ∧ AboveSense
Phonological operation may require semantic disambiguation and case identity
Provisional, not implementation.

E3-3832 | 1.4.48 | E=Prefix∈{upa,anu,adhi,ā} ∧ DwellingRoot ∧ SupportOfThisEvent | Bind support to the correct event; distinguish explicit exception from alternative semantic analysis. (provisional)

E3-3832 | 2.4.70 | E=QualifiedPlural ∧ ¬AlukBlock; (base,affix)→(mapped_base,∅) | Linked transformations have distinct targets and share a guard; preserve deletion-sensitive derivation. (provisional)

E3-3832 | 3.2.173 | E=(root=śṝ ∨ root=vand) ∧ HabitualAgent; āru; śṝ also uk(a)ñ per Nyāsa | A common affix prescription need not have identical competitor sets for every root. (provisional)

E3-3832 | 4.3.159 | E=BaseEṇī ∧ ProductOrPart; output ḍhañ else eṇa → añ under 4.3.154 | Gender-explicit lexical citation can have asymmetric inclusion; avoid symmetric normalization. (provisional)

E3-3832 | 5.1.74 | Base: unit=yojana ∧ count=1 ∧ Travel; supplemental: count=100 ∧ unit∈{krośa,yojana} ∧ (Travel ∨ WorthyApproach) | Quantity, unit, action and evaluative modality must be bound separately. (provisional)

E3-3832 | 6.4.158 | (bahu,iman/īyas)→(bhū,tail(affix)); paired targets not alternatives | Identical surface words may encode distinct argument bindings; coordinate separate operand transformations. (provisional)

E3-3832 | 7.1.79 | E=Abhyasta ∧ ŚatṛFinal ∧ NeuterAggregate ∧ Sarvanāmasthāna; {num,no num} | Selective inheritance excludes previous negation while retaining compatible operands; gender scope is aggregate-level. (provisional)

E3-3832 | 8.3.52 | E=Vedic ∧ AblativeVisarga ∧ NextPātu ∧ AttestedReplacementContext | Bahulam is not an unrestricted Boolean option for every token; attestation controls model confidence. (provisional)


## E3-3835 — local provisional research

- 1.4.49: E(x,a)=Kāraka(x,a) ∧ PrincipalIntendedAttainment(x,Agent(a),a); support not required — Restating an output designation can terminate its earlier bound guard; distinguish produced, changed and attained objects.

- 2.4.71: E(s,X)=Sup(s) ∧ ConstituentOf(s,X) ∧ (Dhātu(X) ∨ Prātipadika(X)) — Structural containment is not adjacency; classify aggregate before applying its internal deletion.

- 3.2.174: Core={kru,klukan}; supplement={krukan}; E=FearRoot ∧ HabitualAgent; distinguish provenance — An explicitly enumerated operation set and a traditionally justified extension must be represented separately.

- 4.1.166: E=LineageVṛddha ∧ Respect; optional Yuva; phonological Vṛddha not sufficient — Technical names need a domain/definition namespace; social construal can authorize an otherwise unavailable classification.

- 5.1.75: E=Pathin ∧ TravelMeaning ∧ AccusativeCompatible; marker effects distinct — Separate route operand from quantitative distance operand; technical markers control independent features.

- 6.1.168: E=MonoBeforeLocPluralSu(stem) ∧ Case≥3 ∧ IsVibhakti ∧ ¬LaterExclusion; distinguish test context from actual ending — A rule may qualify operands using an independently evaluated reference environment; later exception can disambiguate earlier homographic technical token.

- 7.1.80: E=QualifiedŚatṛStructuralContext ∧ (Śī ∨ Nadī); optional Num; separate alternatives A,B — Preserve structural argument binding through coalescence; prior-state metadata alone can overgenerate.

- 8.3.53: E=Vedic ∧ GenitiveOrigin ∧ FollowingListed; local S substitution — Surface-identical visarga requires morphological provenance; original inflection can remain visible to a phonological rule.

No implementation or full audit.


## E3-3838

- 1.4.50: E=SimilarActionLink AND attitude∈{adverse,neutral}; desired handled by 1.4.49 — Complement of intended includes neutral, not merely adverse; bind attitude to event and agent.
- 2.4.72: E=Adadi(root) AND Affix=śap — Class-conditioned deletion preserves distinct finite ending and downstream operations.
- 3.2.175: E=ListedRoot AND QualifiedAgent; output varac; ItGuard(root,affix) separate. — Shared affix does not imply shared phonological conditions or competing operations.
- 4.3.160: E=(base∈{go,payas}) AND (product OR part); select yat; competing defaults differ. — One specific operation overrides different defaults depending on operand.
- 5.1.76: Kāśikā E=PathTravel AND Habitual; alternative Bhāṣya does not require that wording; coordinated pair (substitution,affix). — Semantic modality differs from operation modality; competing traditional analyses must remain separate.
- 6.2.159: E=Nañ AND Name AND Reproach — A negative name construction may retain reference to its actual bearer while expressing reproach.
- 7.1.81: E=EligibleParticiple AND vikaraṇa∈{śap,śyan} AND next∈{śī,nadī}; mandatory — Explicit modality may govern both local execution and onward inheritance.
- 8.3.54: E=Vedic AND genitiveIda AND listedSuccessor; allowed outputs {s,visarga} locally. — Explicit exception modality clarifies interpretation of earlier rule; later rule can constrain earlier reading.

48 finite comparisons, not grammatical validation.

## E3-3841
- 1.4.51: E=Participant AND LicensedSense AND NOT SpecificallyIntendedRole
- 2.4.73: Ordinary Delete=Adādi; Vedic outcome determined by attested construction, not class alone.
- 3.2.176: E=Root(या) AND HasYaṅ AND HabitualAgent
- 4.1.167: If Yuvan AND Reproach then outcomes {Yuvan,Gotra}; else retain existing classification.
- 5.1.77: E=RouteBase AND Instrumental AND (Carried OR Travels)
- 6.4.159: Allowed pairs (delete-i, yi), (retain-i, y); yi+ṣṭha=y+iṣṭha.
- 7.1.82: E=Anaduh AND Su; Num depends on ām/am under model A; coapplication under B.
- 8.3.55: E=NotPadaFinal AND LaterGuard; output=nearest qualified retroflex phoneme
56 synthetic cases, 44 agree. These are model comparisons, not accuracy tests.


# E3-3844 — continuous research, 22 December 2026

Predecessor E3-3841 CRC and mounted file checks passed. Three E1→E3, five deeper examinations; zero complete audits. All original fields preserved.
- 1.4.52: K(x,e2)=Agent(x,e1) ∧ NonCausative(e1) ∧ Causes(e2,e1) ∧ QualifiedSense(e1) ∧ ¬Blocked(e1,x) — Bind classification to event and derivational layer, not immutable entity label.
- 2.4.74: E=Yaṅ ∧ (AcAffix ∨ AttestedExtension); EffectsAfterLuk ⊂ PriorEffects — Selective inheritance and selective survival of effects after deletion.
- 3.2.177: E=ListedRoot(r) ∧ DispositionalAgent; Qvip licensed despite local competing affix under first account. — Explicit reauthorization can matter when a general operation is suppressed; preserve alternative interpretation.
- 4.3.161: E=(b=द्रु) ∧ (Product∨Part); choose Yat over default AÑ/Mayaṭ as qualified. — Same surface form can arise under distinct lexical and semantic derivations.
- 5.1.78: Scope(r,b)=InHeading(r) ∧ TimeDenotation(b) — A separate scope declaration may select a semantic class rather than a literal token.
- 6.1.169: E=Mono(finalMember) ∧ FinalUdātta(finalMember) ∧ ¬NityaAdhikāra(compound) ∧ Case≥3; outcomes={EndingAccent,CompoundAccent} — Test membership by rule provenance rather than paraphrasability; evaluate property of constituent, not aggregate.
- 7.1.83: E=Listed(b) ∧ SuNomSg ∧ Vedic; AugmentNum then qualified phonology — Distinguish inserted segment from resulting surface segment and downstream context.
- 8.3.56: E=Root(sah) ∧ State(sāḍ) ∧ Target(s) ∧ NonFinal; T(s)=ṣ — A phonetic guard can require joint root provenance and current form; interpretive non-vacuity constrains visibility.
Synthetic cases: 96, matches 78; not derivational validation.


## E3-3847

- 1.4.53: E = noncausative_agent AND causative AND (root∈{hṛ,kṛ}); supplementary E2 = same AND root∈{abhivād,dṛś} AND middle_voice — Optional classification is guarded by original event and root; supplementary branch is separately gated by voice.
- 2.4.75: Visible(śap after ślu)=Visible(śap after luk)=false; Trigger6.1.10(ślu)=true; Trigger6.1.10(luk)=false — Distinct deletion types can yield identical visible states but different downstream eligibility.
- 3.2.178: E(root,opset)=Domain(root) AND Attested(root,opset); not arbitrary Cartesian product — Attested extension of operation bundles differs from unrestricted extension of the affix.
- 4.1.168: E = RegionDenotation(word) AND KshatriyaSense(word,context) AND DescendantRelation — Polysemy requires conjunction of lexical availability and context-selected sense; one lexical label is insufficient.
- 5.1.79: E = TimeDenotation AND CompletionRelation AND InstrumentalBinding — Identical wording and case morphology can select different semantic roles; time units are typed operands, not conversion ratios.
- 6.2.160: E=NañCompound AND (AffixEnding∈Kṛtya/Uka/Iṣṇuc family OR ListedStem); special lexical guards remain — Affix-family membership and exact lexical membership are distinct branches, with explicitly justified marker exception.
- 7.1.84: E=NominalDiv AND SuNomSg; surface spelling not sufficient — Technical-marker provenance can disambiguate homonymous operands.
- 8.3.57: Context=Previous∈Expand(i,later ṇ) ∪ {k,kh,g,gh,ṅ}; operation only if consumer conditions satisfied — A pratyāhāra with repeated end marker must resolve endpoint before class expansion; heading is not an executable rewrite.

Synthetic comparisons: 110; 89 match; 21 differ.

## E3-3850

- 1.4.54: Agent(x,e,c) = Karaka(x,e) AND PrincipalAsIntended(x,e,c). Contextual primacy, not intrinsic animacy or possession. Source: https://ashtadhyayi.com/bhashya/17
- 2.4.76: Slu = attested_override if Vedic and override known; otherwise ordinary class rule only where supported. Typed deletion and variation: override operation type, not just visible absence. Source: https://ashtadhyayi.com/sutraani/sk3401
- 3.2.179: Eligible = Root(bhū) AND (Name OR ActiveSuretyRelation). Spatial intermediacy is not a sufficient proxy for relational role; role may expire without entity deletion. Source: https://ashtadhyayi.com/sutraani/3/2/179
- 4.3.162: Affix(dru,product,measure)=vaya if measure else yat (local defaults only). A semantic subtype overrides a more general material-product rule. Distinguish measure, instrument and quantity; no ratio implied. Source: https://vishvasa.github.io/sanskrit/vyAkaraNam/pANinIyam/mUlAni/kAshikA/puShpA-pratiH/4/03/
- 5.1.80: RelevantDuration=duration(resulting_activity) for engagement/hire; duration(existence) for past/future. Temporal quantity must bind to the right event; identical derived adjective can encode distinct relations. Source: https://www.ashtadhyayi.com/nyaas/18?scroll=nyaas-51115
- 6.4.160: Rewrite(jya,īyas)=(jya,āyas); initial-target rule 1.1.54; final surface via later operations. Explicit output instruction can reveal limitations on class expansion and repeated operation; interpretive evidence not general ban on all repetition. Source: https://ashtadhyayi.com/sutraani/6/4/160
- 7.1.85: Output=exact oral ā if base in specified set AND su; not expand to nasalized savarṇa. Class denotation and generation of concrete output are distinct; subsequent 7.1.86–87 still needed. Source: https://sanskritdocuments.org/~sanskrit/learning_tools/ashtadhyayi/vyakhya/7/7.1.85.htm
- 8.3.58: GapOK=(len(gap)==1 AND (num_origin_anusvara OR visarga OR shar)); adjacency remains separately authorized; other predicates required. Bounded typed gap, not arbitrary skipping; origin metadata distinguishes identical surface anusvāra. Source: https://sanskritdocuments.org/~sanskrit/learning_tools/ashtadhyayi/vyakhya/8/8.3.58.htm

## E3-3853

- 1.4.55: Causer(x,e) -> {Hetu(x,e),Kartṛ(x,e)}; Hetu licenses ṇic, Kartṛ participates in agent expression
- 2.4.77: Luk(sic) iff EligibleRoot(r) AND Parasmaipada(next); not Ślu(sic)
- 3.2.180: D(u)=RootBhū AND Prefix∈{vi,pra,sam} AND NOT Name; separate Name->Kvip pathway
- 4.1.169: If Listed AND Qualified: añ; otherwise evaluate competing rules independently
- 5.1.81: Local authorized affix set={yat,khañ} if Month AND Age AND PastExistence (Kāśikā reading); future sense unresolved
- 6.1.170: E=Vedic AND Añc AND Vibhakti AND NOT Sarvanāmasthāna
- 7.1.86: Generate(a_short) then optionally lengthen in qualified 6.4.9 context; not Generate(ā) always
- 8.3.59: E=Context AND (IsSubstitute(s) OR AffixPart(s) OR SingleMemberAffix(s)); not PartOfSubstitute(s) alone

Finite synthetic cases only; not derivational validation.


# E3-3856
- 1.4.56: Scope(r)=57≤r≤96; labels are a set with qualified coexistence
- 2.4.78: If eligible: outcomes={retain,delete}; prior mandatory vs prior absent authorization distinguished.
- 3.2.181: E=(root∈{dheṭ,ḍudhāñ}) AND DenotedRole=Karman; no mandatory present time or upapada predicate in Nyāsa reading
- 4.3.163: E=FruitSense AND (ProductSense OR PartSense); D1=Luk(taddhita); D2=Luk(feminine) if 1.2.49 qualifies
- 5.1.82: E=Dvigu AND EndsInMonth AND Age; choose YAP over YAT/KHAÑ; accent is independent of surface suffix
- 6.2.161: E=Nañ AND (EndsWithTṛn OR Lexical∈{anna,tīkṣṇa,śuci}); if E, accent alternatives={final udātta,avyaya accent}
- 7.1.87: E=Base∈{pathin,mathin} AND Sarvanāmasthāna AND target=th; substitute local span th→nth
- 8.3.60: E=Context AND ListedRootOrQualifiedGhasSubstitute AND target=s; PartOfSubstitute(s) alone does not authorize 8.3.59

## E3-3859

- 1.4.57: E = Chadi(x) AND NOT DravyaComponent(sense); contrast MixedSense != PureDravya — Negative guard on a semantic component rather than inequality with a single category.
- 2.4.79: E = Tanadi AND Sic AND Atmanepada AND Ending∈{ta,thas}; outcomes if E={luk,retain} — Disambiguate a homonymous symbol by co-enumerated context and morphosyntactic type.
- 3.2.182: E=RootInList AND Role=Instrument; nasal-less mention as separate jñāpaka claim, not universal transformation — A finite root list and semantic-role guard are independent; unusual textual encoding may signal a supplementary interpretive principle.
- 4.1.170: E=RegionalKshatriya AND DescendantOrQualifiedRuler AND (VowelCount=2 OR ListedBase) — Structural cardinality and explicit lexical overrides converge on one exception.
- 5.1.83: E = (n=6 AND unit=māsa AND age); F(E)={ṇyat,yap,ṭhañ}; each alternative independent — Explicit conjunction and inherited accent signal can restore default while retaining prior specialized alternative.
- 6.4.161: E_local=ListedSix AND QualifiedAffix; E_surface=InitialConsonant/adjacentConsonant AND light ṛ AND QualifiedAffix; not equivalent outside list — Explicit enumeration can constrain a structural generalization; two attachment parses may both overgenerate.
- 7.1.88: Bha⇒NOT Sarvanamasthana; E=ListedBase AND Bha; adding S makes E unsatisfiable — Distinguish carried context from locally consumed context; incompatible local guards are not blindly conjoined.
- 8.3.61: If D=RetroflexedSan AND AbhyasaTrigger, allow base rule only when StuOrNi; outside D preserve base eligibility, not automatically grant it — Restrictive rule narrows one existing authorization path; does not impose global ban across other trigger paths.

Synthetic comparisons: 78; 67 agreement, 11 difference. Impossible bha/sarvanāmasthāna joint states excluded. No language accuracy inference.


## E3-3862 — provisional local models
- 1.4.58: Nipāta=Prādi∧NonEntity; Upasarga via separate 1.4.59 with action relation. Separate classification scopes prevent leakage of lexical membership.
- 2.4.80: Vedic∧RootQualified→Luk(Cli); no sic-specific effect solely via deleted cli. Changing deletion target changes downstream operation eligibility.
- 3.2.183: E=Root∈{pūṅ,pūñ}∧Instrument∧Owner∈{plough,boar}∧Mouth. Distinguish part-of relation from denotation and contextual co-occurrence.
- 4.3.164: E=ListMember∧Fruit∧(Product∨Part); if E choose aṇ, block 4.3.163 for this affix. Interpret explicit operation so it retains distinguishing effect, rather than nullifying it automatically.
- 5.1.84: Age alternatives={ṇyat,yap,ṭhañ}; non-age local alternatives={ṭhan,ṇyat}. Same numerical operand; semantic context changes affix set and inheritance target.
- 6.1.171: E=QualifiedList∧NonSarva∧AccentGuard∧(not ūṭ-case or penultimate ūṭ). List membership can require positional and provenance guards; scope may stop inside a referenced list.
- 7.1.89: E=Puṃs∧Sarva; accent proposal models early substitute for accent evaluation. Visibility/time of operation can be adjusted for a specific dependent property; not general reordering.
- 8.3.62: E=ListedRoot∧Causative∧RetroflexSan∧AfterAbhyāsa; if E retain s rather than ṣ. Identity transformation can be meaningful as an explicit override, not an inert no-op.


## E3-3865

- 1.4.59: E(p,e)=Prādi(p)∧Relation(p,e); not ∃e Relation(p,e) for arbitrary target — Classification is indexed by a specific event, not merely the prefix identity.
- 2.4.81: E=MeaningfulAffix∧DirectlyDesignated∧FollowingLakāra — Match typed morpheme and provenance rather than substring.
- 3.2.184: E=ListedRootIdentity∧InstrumentRole — Root identity includes technical-marker provenance; homophones not interchangeable.
- 4.1.171: E=InheritedSemantics∧(Vṛddha∨ShortIFinal∨ListedBase) subject to specific exceptions — Union of independently qualifying structural and lexical predicates, with exceptions.
- 5.1.85: E_main=Sama∧FourMeanings; E_alt=Sama∧Completion as additional authorization, extent unresolved — Same surface output can arise from distinct inherited semantic domains.
- 6.2.162: E=Bahuvrīhi∧Demonstrative∧Ordinal∧ActionCounting — Ordinal value and counted domain are distinct; identical strings may require different accent.
- 7.1.90: QualifiedEnding→Effects(Ṇit), not identity or marker insertion — Behavior transfer is distinct from identity, renaming or physical marker insertion.
- 8.3.63: E=InRange∧BaseConditions∧(NoGap∨AṭAugmentGap) — Bounded exception to adjacency is provenance-specific, not a generic phonetic class.

78 synthetic cases; 67 agree, 11 differ. No empirical accuracy claim.


# E3-3868
- 1.4.60: Prādi(p) ∧ ActionLink(p,e) ⇒ Gati(p,e) ∧ Upasarga(p,e); not a universal Gati⇒Upasarga. — Overlap of classifications without equivalence of classes; separate declarations enable asymmetric future extension.
- 2.4.82: E=Avyaya(base) ∧ PrescribedTo(affix,base) ∧ affix∈{Āp,SuP}; E⇒Luk(affix). — Affix provenance and absence are distinct; deletion presupposes a licensed operand, not arbitrary neighbor matching.
- 3.2.185: E=Root∈{Pūṅ,Pūñ} ∧ Instrument ∧ Name(WholeExpression); E⇒Itra. — Semantic qualification attaches to the whole expression, not necessarily to an individual component.
- 4.3.165: Outcomes(Jambū,Fruit)={Retain(Aṇ),Luk(Añ)}; do not take Cartesian product of affix and deletion options. — Correlated branches: optional affix selection controls the legality of later deletion.
- 5.1.86: E=Dvigu∧EndsInSamā∧Meaning∈{completion,engagement,hiring,past,future}; E⇒{Kha,Ṭhañ}. — Optional specialization exposes a fallback operation; the five semantic roles are explicitly confirmed here.
- 6.4.162: E=Base(Ṛju)∧Vedic∧Affix∈{Iṣṭha,Iman,Īyas}; E⇒{Replace(ṛ,r),Retain(ṛ)}. — Register-specific optional exception to a structural predicate; distinguish allowed form from independently attested form.
- 7.1.91: FirstPersonṆal⇒{EffectsOn,EffectsOff}; UpadeśaMarker(Ṇal)=constant. — Selective effect suppression is not marker deletion; corroborates 7.1.90 behavior/identity distinction.
- 8.3.64: E_gap=QualifiedPrefix∧ListedSthādi∧AbhyāsaGap; E_target=QualifiedPrefix∧ListedSthādi∧AbhyāsaS; separate paths. — Intervening operand and transformation target are different roles; one rule can extend one pathway and constrain another.


### E3-3871 1.4.61
Gati(x,e) = (Uryadi(x) OR CviFinal(x) OR DacFinal(x)) AND Root(e)∈{kṛ,bhū,as} AND Associated(x,e)

A semantic relation can force expansion from a suffix to the whole suffix-bearing operand; co-enumeration can restrict domain.


### E3-3871 2.4.83
B=Avyayi AND AFinal; BlockLuk=B; Am=B AND NOT Ablative

One compact rule may express two operations with asymmetric guard scope.


### E3-3871 3.2.186
KashikaEligible=Pū AND ((Rishi AND Instrument) OR (Deity AND Agent))

Ordered mapping of two lists differs from their Cartesian product; preserve competing interpretation.


### E3-3871 4.1.172
Eligible=RegionalKshatriya AND Relation AND (Kuru OR InitialN)

Reauthorization can distinguish identical outputs by scope and competing rules.


### E3-3871 5.1.87
E=DviguForTaddhita AND Unit∈{night,day,year} AND TemporalRelation; branches={kha,ṭhañ}

Numerical quantity is distinct from unit and compound derivational purpose; optional upstream rules alter downstream eligibility.


### E3-3871 6.1.172
Accent=LongAṣṭan AND NonSarvanamasthana; infer OptionalĀ and Ṣaṭ(LongAṣṭan) under traditional argument, not an executable implication for other roots.

A seemingly redundant guard can reveal a hidden alternative and persistence of a classification; separate direct rule from interpretive inference.


### E3-3871 7.1.92
E=Sakhi AND Sarvanamasthana AND NOT Vocative; transfer ṇit effects

An excluded class limits one behavior transfer without cancelling independent alternate operations.


### E3-3871 8.3.65
E=ListedRoot AND PrefixRelatedToTarget AND IṇTrigger AND PermittedIntervention

Action-relative relation and morphological root identity constrain phonetic rewrite; matching visible prefix is insufficient.


## E3-3874

- 1.4.62: Gati=Imitation ∧ ActionRelation ∧ ¬FollowingIti. Directional boundary test, not symmetric token exclusion.

- 2.4.84: If qualified and case∈{3,7}: {am} for special locative, otherwise {am,retain} locally. Context-dependent variability is not unrestricted optionality.

- 3.2.187: LocalKta=ÑitRoot ∧ Present; general past niṣṭhā independent. Technical marker permits a context-specific extension of an affix beyond its ordinary temporal domain.

- 4.3.166: Erase(lup)=Erase(luk)=∅; agreement(lup)=base gender/number in qualified scope. Typed elisions share surface deletion but differ in feature inheritance.

- 5.1.88: Paths={(kha,keep),(ṭhañ,keep),(kha,luk),(ṭhañ,luk)}; 3 local surface outcomes. Distinct derivation paths may converge to one surface output; temporal sense influences downstream transformation.

- 6.2.163: E=Bahuvrīhi ∧ NumeralPrior ∧ StanaFollowing. Two orthogonal operand conditions plus structural compound type; previous action-count condition does not carry over.

- 7.1.93: Sakhi + nonvocative nominative su → intermediate an → downstream lengthening and deletions → sakhā. A temporary intermediate symbol licenses a subsequent operation despite being absent from final output.

- 8.3.66: E=Sad ∧ EligiblePrefix ∧ ¬Prati ∧ ¬ProtectedPostReduplicationS. A general permission can be refined by both lexical prefix exception and segment-specific later restriction.

# E3-3877 local models
- 1.4.63: G=relation AND ((sat AND respect) OR (asat AND anādara)); anādara includes expected and unanticipated absence in this discussion. Semantic absence differs from negating an expected positive state; ordered matching, not cross product
- 2.4.85: F(pada,n)=map(n), map={sg:ḍā,du:rau,pl:ras}; defined for luṭ prathama only. Many-to-one mapping keyed by semantic features, not ordinal zip
- 3.2.188: DirectE=Present AND Sense∈{desire,knowledge,honour}; supplemental membership separately evidenced. Closed explicit semantic guard plus separately evidenced extensions; do not generalize examples into an unrestricted rule
- 4.1.173: E=Descent AND RegionalKṣatriya AND (PartOfSalva OR NamedMember). Qualified part-of relation and explicit enumeration are distinct ways to enter a lexical exception
- 5.1.89: Mandatory=YearDvigu AND SentientReferent AND BhūtaSense (Nyāsa); elsewhere prior local alternatives subject to other rules. A mandatory operation can be guarded by two independent semantic dimensions; not all time quantities have the same alternatives
- 6.4.163: Protect=Bhā AND OneVowel(residual stem) AND Affix∈{iṣṭha,iman,īyas} AND relevant local deletion; not all rewrites. A prior conflict resolution does not automatically protect a new operand created by deletion; reevaluate eligibility on residual state
- 7.1.94: VocUśanas paths={(no an-aṅ, no n-deletion),(an-aṅ, retain n),(an-aṅ, delete n)}. Second optional choice exists only after first choice creates its operand; not independent switches
- 8.3.67: E=Stanbh AND EligiblePrefix; not gated by ¬Prati. Negative inheritance boundary is narrower than positive prefix scope; do not propagate all guards

82 synthetic comparisons: 64 agree, 18 differ.


## E3-3879
- 1.4.64: E=Alam ∧ Adornment ∧ ActionRelation. Lexical identity alone insufficient; choose sense-specific classification.
- 2.1.1: E=BaseAuthorized ∧ (¬WordRule ∨ CompatibleForOperation). Global metarule with operation-type gating; semantic edges are not mere adjacency.
- 3.3.1: Evidence = explicit prescription OR independently attested inference (qualified domain). Evidence-bound lexical extension; separate observed forms from inferred rule candidates.
- 4.3.167: Gout=Gbase; Nout=Nreferent, if qualified Lup. Feature-wise inheritance rather than copying all features as one block.
- 5.1.90: E=(Duration=(60,रात्रि)) ∧ ConventionalGrainName ∧ RipeningSense. Separate numeric measurement from naming and incidental grammatical features.
- 6.1.173: E=Śatṛ ∧ ¬Num ∧ FinalUdātta ∧ (Nadī ∨ (VowelInitial ∧ ¬Sarvanāmasthāna)); supplementary extension separate. Explicit local visibility exception; independently gate morphological and accent attributes.
- 7.1.95: E=Kroṣṭu ∧ Sarvanāmasthāna ∧ ¬Vocative; donor=Kruś+tṛc. Typed transfer: preserve target identity while selecting a specific donor form and accent.
- 8.3.68: E=Ava ∧ Stanbh ∧ (Support ∨ NonRemote). Semantic expansion beyond ordinary phonetic trigger; negative distance class is broader than near-only.

# E3-3881
## 1.4.65
G=A∧Action∧¬Taking
Usage guard differs from persistent lexical class
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.4.64.htm
## 2.1.2
Transfer(x,y,property)=Sup(x)∧Voc(y)∧Relation(x,y)∧Accent(property) [Kāśikā + qualified Bhāṣya proposal]
Property-specific grouping without erasing separate operand identity; nontransitive adjacency
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.1.2.htm
## 3.3.2
PastAuthorization=Unadi∧Past∧AttestedUsage
Attestation guards an extension to a semantic domain; no unrestricted tense cross-product
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.3.2.htm
## 4.1.174
TadRaja(a)=Origin(a)∈{4.1.168,…,4.1.173}
Resolve anaphoric reference to prescription provenance rather than surface affix name
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.1.174.htm
## 5.1.91
E=VatsaraFinal∧Vedic∧TemporalSense
Register can select a different operation for the same unit and semantic relation
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.1.91.htm
## 6.2.164
FinalAccentAllowed=B; AlternateAllowed=B∧Vedic (local model)
Register-scoped optionality; retain accent-bearing witness separately from bare string
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.2.164.htm
## 7.1.96
SemanticTrigger=Krostu∧Feminine; SuffixTrigger=Krostu∧NgisPresent (requires extension)
Same surface forms can have competing trigger models; deletion need not erase semantic qualification
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.1.96.htm
## 8.3.69
E=(Vi∨Ava)∧Svan∧AudibleEating
Independent reasons for ineligibility can be overridden by a common semantic exception
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.3.69.htm

## E3-3883
- 1.4.66: G=Lexeme∧Action∧DesireSatisfied; Identical surface form can be a particle or inflected nominal; meaning selects classification
- 2.1.3: InScope∧CompoundAuthorized ⇒ Samāsa; Subtype ⇒ Samāsa retained; Type refinement preserves qualifying general designation; no arbitrary universal multi-label claim
- 3.3.3: Eligible=Listed∧FutureSuffix; future root alone insufficient; Semantic features attach to specified constituent, not automatically to entire root
- 4.3.168: M={(kaṃsīya,yañ,ch),(paraśavya,añ,yat)}; Delete(old nominal suffix) only; Correlated insertion and deletion at distinct provenance levels
- 5.1.92: E=Vedic∧YearStem∧Prefix∈{sam,pari}∧Sense; outputs={kha,cha}; Named lexical subclasses and register condition constrain alternative affixes
- 6.4.164: Preserve=InFinal∧Aṇ∧¬Descendant; Preservation guard depends independently on exact affix identity and semantics
- 7.1.97: OptionalTransfer=Kroṣṭu∧Case≥3∧VowelInitial; qualified Num/Nuṭ wins local overlap; Earlier rule can prevail in explicit traditional conflict account; numeric ordering insufficient
- 8.3.70: E=Prefix∈{pari,ni,vi}∧TypedListedOperand; optional intervention governed separately; Repetition can establish membership for a subsequent operation; heterogeneously typed list
72 finite local comparisons, 63 agreements; not empirical validation.

## E3-3885
1.4.67: G=Puras∧Indeclinable∧ActionRelated — One classification has multiple downstream consumers; homophony not identity
2.1.4: EligiblePair(x,y)∧LaterLicense(x,y) → Samāsa((x,y)); not Samāsa(x)∧Samāsa(y) — Group designation differs from per-member designation; split parsing permits qualified broader partner type
3.3.4: Lat=Future∧Particle∧ListedUpapada — Morphological tense form need not match semantic time; lexical type constrains override
4.1.175: Luk=Kamboja∧TadrājaProvenance∧RoyalSense; extension set separate — Deletion depends on provenance and semantic sense, not string identity
5.1.93: E=TimeBase∧Instrumental∧Sense∈{Conquerable,Obtainable,Doable,Easy} — Temporal quantity plus typed relation and modality; repeated qualifier resets case scope
6.1.174: E=YaṇFromUdātta∧ConsonantBefore∧QualifiedEnding; n branch separate — Same segmental output can conceal distinct accent provenance; preserve alternative textual parses
7.1.98: E=QualifiedStemFinal∧Sarvanāmasthāna; augment.accent=Udātta — Explicit feature override plus selective nonadjacent inheritance
8.3.71: E=Prefix∈{pari,ni,vi}∧Operand∈{sivu,saha,suṭ,stu,svañj}∧InterveningAṭ — Nearest-list resolution plus optionality on both previously permitted and unpermitted paths

# E3-3887

1.4.68: G=Astam∧Indeclinable∧Disappearance∧ActionRelation. Distinguish homographs and explicitly renewed inheritance

2.1.5: Scope={2.1.n | 6≤n≤21}; Licensed(x,r)∧r∈Scope⇒Avyayībhāva(x)∧Samāsa(x). Named category conveys a semantic tendency and governs a bounded rule range

3.3.5: E=Future∧ListedUpapada; fallback=luṭ if lexical AnadyatanaIntended else lṛṭ (Nyāsa model). Word-level intended time and sentence-level inferred time may diverge

4.1.176: L=ListedBase∧TadRājaOrigin∧Female; downstream FeminineAffix(base)=ṅīṣ for Avanti/Kunti, ūṅ for Kuru. Deletion of one suffix can expose base for distinct later suffix selection

5.1.94: Q=(n,unit,coverage,target∈{practitioner,observance}); same n/unit can yield two referents. Measurement modifies a relation; target identity and case construction matter

6.2.165: E=Named∧Bahuvrīhi∧Final∈{mitra,ajina}∧¬(Final=mitra∧SageName). Lexical category exception is scoped to one list member; preserve accent identity

7.1.99: Augment=am if QualifiedStem∧Vocative else ām if QualifiedStem∧Sarvanāmasthāna. Special-case override of augment, not global removal of other operations

8.3.72: For nonempty agent-set A, E=ListedPrefix∧Syand∧∃a∈A:¬Animate(a); contrast ∀a∈A:¬Animate(a). Negation scope differs for collective operands; distinguish not-all-animate from all-nonanimate

Synthetic tests: 92, 77 agree; not empirical grammar accuracy.


# E3-3889
- 1.4.69: E=IndeclinableDirectional∧ActionRelation∧(MotionRoot∨Vad) — Sense and lexical category are both required; semantic class and explicit singleton may share authorization.
- 2.1.6: E=Indeclinable∧CompatibleSup∧Relation∈R16; EndReached does not imply AllCovered — Distributed qualification; terminal boundary and set completeness are independent.
- 3.3.6: E=Future∧DesireToObtain∧(InflectedKim∨KimḌatara∨KimḌatama) — Bounded lexical closure, not unrestricted substring or descendant matching.
- 4.1.177: E=AffixExactlyA∧TadRāja∧Feminine; not EndsInA — A general match-expansion rule can be blocked locally by evidence from a preceding explicit instruction.
- 5.1.95: E=SacrificeDesignation∧FeeRelation; not require TimeWord — Local explicit domain expansion overrides inherited domain restriction; relation-sensitive derivation.
- 6.4.165: Local extension E=ListedStem∧Aṇ∧Descendant; combined with 164: InFinal∧Aṇ∧(¬Descendant∨ListedStem) — A narrow positive exception restores eligibility in a previously excluded semantic domain.
- 7.1.100: E=VerbalRoot∧LongṚFinal independent of original/derived provenance — A redundant-looking type guard can reveal inclusion of derived instances.
- 8.3.73: E=Vi∧Skand∧Kṛt∧¬Niṣṭhā; rival E=Vi∧Skand∧¬Niṣṭhā — Negative class restricted to relevant positive domain; not complement of universal universe.

## E3-3891
- 1.4.70: E=Adas ∧ ActionRelated ∧ ¬InstructionToOther. Communicative intent can change grammatical classification of the same expression.
- 2.1.7: E=Yatha ∧ NonSimilarity ∧ CompatibleNominal. A restriction on a group-level semantic operation is not identical to restriction of a constituent.
- 3.3.7: Combined E=Future ∧ ((Desire ∧ KimFamily) ∨ DesiredObjectAccomplishment). Separate branches preserve a conditional lexical gate while extending a narrower semantic case.
- 4.1.178: Block=LukCandidate ∧ Feminine ∧ TadRaja ∧ (Eastern ∨ Bhargadi ∨ Yaudheyadi). A prohibition can reveal the scope of an earlier authorization outside its immediate textual domain.
- 5.1.96: Transfer(AffixFamily)=true; Transfer(AllEffects)=false. Typed behavior transfer, scoped to one operation family; time scope terminates at this instruction.
- 6.1.175: Block=PriorAccentCandidate ∧ (OriginUṅ ∨ OriginRoot). Negative operation removes one accent authorization, not the whole accent pipeline.
- 7.1.101: E=Root ∧ Longṝ ∧ PenultimateOfRoot. A fixed lexical formation does not authorize general transformations; position must be evaluated on the correct operand.
- 8.3.74: E=Skand ∧ ((Vi ∧ NonNiṣṭhāKṛt) ∨ Pari) within cited local domains. Separate prescriptions can deliberately reset a negative guard; derivational order can affect later visibility.


# E3-3895
1.4.71: G=ParticleTiras ∧ ActionRelation ∧ InterpositionSense — Semantic guard on designation; downstream compound and lyap are distinct operations.
2.1.8: E=YāvatParticle ∧ CompatibleNominal ∧ QuantityDetermined; determined by capacity, not necessarily stated numeral — A bounded quantity can be determined by reference to a set of available objects, without an explicit numeral; equal quantities need not be known.
3.3.8: E=Future(EventA) ∧ Indicates(EventA,DirectiveB); optional laṭ for A, loṭ for B separately — Directed semantic relation between two events; morphology of condition event is not morphology of consequent directive.
4.2.1: E=Instrumental ∧ DyeSubstance ∧ DyeingEvent; likeness is a distinct derivation — Semantic role and lexical sense distinguish a physical transformation from similar output appearance; case alone insufficient.
5.1.97: E=ListedGroup ∧ (Given ∨ ToBeDone) ∧ ((Locative ∧ OrdinaryMember) ∨ (NityaTemporal ∧ AccusativeCoverage)) — Lexical co-membership can restrict sense and override a default case requirement; explicit suffix blocks different inherited suffixes.
6.2.166: E=Bahuvrīhi ∧ AntaraFinal ∧ IntervenerSense — Semantic relation (interposition) rather than surface homonym licenses accent.
7.1.102: E=LongṚ ∧ StemInternalPrecedingLabial; final local effect conditional on competing guṇa/vṛddhi — Adjacency is typed by constituent ownership, not raw character adjacency. Multiple articulatory places can license the same category.
8.3.75: E=QualifiedFormation ∧ PrācyaBharataUsage; eligible output has s; previous optionality not forced outside domain — Register/group restricted fixed formation; exception is local to a derivation, and alternative analyses may converge on same output.
6.1.176: E=Matup ∧ ((ShortFinal ∧ FinalUdātta) ∨ QualifiedNuṭ); separate Re extension and Tri exclusion — A usually applicable abstraction (ignore consonants in accent rules) is locally disabled when an explicit augment would otherwise be redundant.
6.2.167: E=Bahuvrīhi ∧ MukhaFinal ∧ SvāṅgaSense — Physical part category is a qualified semantic class; metaphorical part names do not automatically qualify.
6.4.166: E=InFinal ∧ Aṇ ∧ (¬Descendant ∨ ListedStem6.4.165 ∨ ClusterInitial) for combined local rules — Structural predicate extends a prior enumerated exception, independently of specific lexical membership.


## E3-3898 — 2026-12-23
- 1.4.72: E=Tiras ∧ Concealment ∧ Kṛ; if E then gati∈{0,1} — Optional designation can govern subsequent operations; independent dispute over sound-rule inheritance.
- 2.1.9: E=Sup ∧ Prati ∧ SmallAmount; prior indeclinability not imposed on first operand — Explicit restatement can terminate a coupled inherited restriction.
- 3.3.9: E=Future ∧ BeyondMuhūrta ∧ ImperativeIndicatoryRelation; local option adds {Liṅ,Laṭ} — Native relative time boundary and directed semantic dependency are independent conditions.
- 4.2.2: Core={lac,rocanā}; Supplement={śakala,kardama}; Ṭhak domain=Core∪Supplement; aṇ alternative only Supplement in Kāśikā — Textual provenance controls domain expansion; scoped optionality can inherit nonlocally.
- 5.1.98: Map={yathākathāca→ṇa,hasta→yat} × {given,done}; four combinations — Ordered matching applies to specified axis only; semantic relation need not have visible case marking.
- 6.1.177: E=FinalUdātta ∧ ShortInMatupContext ∧ NāmWithNuṭ; optional accent — Property test uses a different derivational context, not present surface length.
- 6.2.168: Block=Bahuvrīhi ∧ MukhaSvāṅga ∧ ListedPrior; prior accent still separately determined — Specific prohibition can preempt later optionality; precedence is typed.
- 6.4.167: E=AnFinal ∧ Aṇ; descendant value irrelevant — Changing operand class can reset a semantic restriction while preserving other context.
- 7.1.103: Labial neither necessary nor sufficient in attested Vedic domain; output constrained by attestation, not arbitrary optionality — Irregular domain requires attested distribution, not a universal Boolean replacement.
- 8.3.76: E=Root∈{sphur,sphul} ∧ Prefix∈{nis,ni,vi}; optional root s→ṣ — Finite lexical product with optional operation and separate downstream phonological changes.
No implementation authorization.


## E3-3901
- 1.4.73: E=ListedParticle ∧ StrengtheningSense ∧ Kṛ; Gati∈{0,1} when E — Surface case appearance is not morphological category; optional label feeds downstream rules.
- 2.1.10: For binary orientations x∈{0,1}^5, win iff sum(x)∈{0,5}; relative to previous uniform orientation, loss iff 1≤HammingDistance≤4 — Boundary outcomes are equivalent; a count of deviations requires a reference state. No historical probability assumption.
- 3.3.10: E=Future(target) ∧ Action(context) ∧ Purpose(context,target); outputs {tumun(action),ṇvul(agent)} — Purpose is directed and not equivalent to causal implication; repeated prescription can restrict competing alternatives.
- 4.2.3: Label(t,n) licensed when time referent and Near(Moon(t),n); threshold unspecified — Time labels can depend on a changing relationship between two observed entities rather than on an intrinsic time property.
- 5.1.99: E=InstrumentRelation ∧ QualityAfter>QualityBefore (ordinal abstraction, not quantified by text) — Relative improvement requires reference to a prior state; not a universal scalar measure.
- 6.1.178: E=Vedic∧ṄīFinal∧Nām; outcome constrained by attested accent distribution, not free Boolean choice — Retain accented witness and contextual variation separately; do not generalize bahulam into unrestricted optionality.
- 6.2.169: If E and no blocker, outcomes final accent or fallback; fallback 6.2.109 optional in qualified prefix-niṣṭhā case — Nested optionality can produce three qualified outcomes rather than two; preserve branch provenance.
- 6.4.168: E=AnFinal∧Taddhita∧YInitial∧¬(Bhāva∨Karman) — The negative compound restricts semantic roles, not an assertion of absence; affix-initial matching replaces prior aṇ-only environment.
- 7.2.1: E=IkFinal∧SicAfterAṅga∧ParasmaipadaAfterSic∧¬KitNgit; precedence vṛddhi>guṇa only in eligible overlap — Blocked operation cannot inhibit independent transformation; relational adjacency is typed.
- 8.3.77: E=PrefixVi∧RootSkambh; outcome {ṣ}, not {s,ṣ} — Lexical inventory must include roots attested within sūtras independently of Dhātupāṭha; citation form is not matching pattern.


## E3-3904 — 23 December 2026 — continuation

- 1.4.74: E=Kṛ∧Group∧BecomeState; if actual Cvī, prior mandatory rule applies; else local optional branch — Lexical identity, state transition, and actual affix identity are distinct. Preserve linked surface stipulations separately.
- 2.1.11: Applicable(r,x)∧InForwardScope(r) → {compound, noncompound}; overrides and semantic equivalence require separate checks — Optionality as scoped metadata on instructions rather than a free choice across the whole grammar.
- 3.3.11: E=PurposeFuture∧OriginallyLicensed(root,affix,guard) — Reauthorization preserves original conditions; transfer is not a Cartesian product of bases and affixes.
- 4.2.4: Lup=PriorAffix∧NoExpressedTemporalSpecification; distinguish explicit whole-name from unnamed whole — Part-whole semantic resolution controls elision; unspecified absolute date is irrelevant.
- 5.1.100: E=Base∈{karman,veṣa}∧InstrumentalRelation∧Sampādin; select yat — Homonymous lexical base and semantic condition must be independently typed.
- 6.1.179: E=(ṢaṭLabel∨Tri∨Catur)∧HalInitial(Vibhakti); no stem-final udātta guard — Technical designation replaces literal numeral matching; explicit inherited restriction ends.
- 6.2.170: E=Bahuvrīhi∧KtaFinal∧((Jāti∧¬Cover)∨Time∨Sukhādi)∧¬ExcludedFinal — Disjunctive input classes with branch restrictions and independent exclusions.
- 6.4.169: E=Base∈{ātman,adhvan}∧AffixIdentity=Kha — Exact affix identity constrains preservation, rather than arbitrary surface suffix match.
- 7.2.2: E=Sic∧Parasmaipada∧EndsWith(a+r or a+l); target=a — Distinguish eligibility based on terminal pattern from replacement target; local adjacency not merely same stem.
- 8.3.78: E=IṇFinal(Aṅga)∧AuthorizedFollowingGroup∧DhInGroup; target=dh — Qualify a structured operand before its internal target; string coincidence does not establish grammatical grouping.

Synthetic comparisons: 92 cases; 79 agree; 13 differ. Not a grammatical accuracy benchmark.


## E3-3907

- 1.4.75: E=ListedParticle∧Kṛ∧¬PhysicalContact — Semantic relation and surface case shape must be kept separate.
- 2.1.12: E=Listed∧Ablative∧QualifiedRelation — Explicit input condition can reveal an otherwise unexpressed licensing relation; inference is local.
- 3.3.12: E=Future∧PurposeAction∧ObjectUpapada — A repeated permission can modify precedence, not just eligibility.
- 4.2.5: E=Named∧Base∈{Śravaṇa,Aśvattha}∧QualifiedTemporalAffix — Named temporal subtype can authorize a special deletion while preserving independent gender behavior.
- 5.1.101: E=Listed∧DativeRelation∧Capability — Capability is not event occurrence; collective/separate lexical authorization must be preserved.
- 6.1.180: E=QualifiedNumeral∧JhalInitialEnding∧n≥3; target=n−2 (zero-based) — An ordinal target is defined only within a minimum-length domain; do not assume every penultimate position qualifies.
- 6.2.171: E=PriorEligible∧FinalMember=Jāta; outcomes={finalAccent, independently licensed fallback} — A narrow rule changes modality without changing the target or every inherited condition.
- 6.4.170: Block=AnFinal∧MBeforeAn∧Aṇ∧Descendant∧¬VarmanFinal; Hitanāman optional branch supplementary — A prohibition can contain an exclusion from itself, plus separately sourced optional exception.
- 7.2.3: E= Sic∧Parasmaipada∧(ListedRoot∨ConsonantFinal); history controls repeat in cited derivation — Visibility and prior application history independently influence a derivation; no universal once-only rule inferred.
- 8.3.79: E_A=IṇFinalAṅga∧AdjacentIṭ∧ListedDh; E_B=IṇImmediatelyBeforeIṭ∧ListedDh — Optionality can relax existing mandatory permission or introduce new alternatives; structural ownership and disputed inheritance alter scope.

## E3-3910
- 1.4.76: E=Listed∧Kṛ∧¬LiteralContact; result {gati,non-gati}. Case-like surface and syntactic status distinct; compound can retain case material.
- 2.1.13: E=Āṅ∧Ablative∧(Exclusive∨Inclusive); endpoint inclusion flag separate. Boundary membership is distinct from bound location; redundant explicit guard can improve intelligibility.
- 3.3.13: E=Future∧(PurposeContext∨ResidualContext). Complementary contextual branches can receive the same operation; ca preserves branch identity.
- 4.2.6: E=NakṣatraDvandva∧TimeAssociation; two competing priority explanations yield retention. Same outcome can arise from conflict resolution or disjoint applicability; do not conflate.
- 5.1.102: E=Yoga∧Capability; local choices={yat,ṭhañ}. Specific affix authorization can coexist with inherited general authorization.
- 6.1.181: E=QualifiedNumeral∧Jhal∧n≥3; if Bhāṣā, {n−2,n−1}; otherwise local previous rule unchanged (zero-based). Register is a guard on a modality change, not a new phonological target.
- 6.2.172: E=Bahuvrīhi∧First∈{Nañ,Su}; target=FinalVowel(WholeCompound), subject to subsequent exceptions. Nested constituent membership permits an affix to belong to a part and the whole; retain alternative analyses.
- 6.4.171: Delete=BaseBrahman∧Aṇ∧¬(Descendant∧Jāti). Split an apparently single statement into differently scoped positive and negative operations; preserve semantic attachment.
- 7.2.4: Block=HalFinal∧IṭInitialSic∧InheritedContext. Inhibition targets a prior authorization, not all vowel changes; classify operand before competing operations.
- 8.3.80: E=Compound∧First=Aṅguli∧Second=Saṅga; local s→ṣ. Structural boundary and case interpretation are independent of adjacent visible characters.


## E3-3913 — 2026-12-23 continuation of E3-3910
- 1.4.77: E=ListedForm ∧ Kṛ ∧ Marriage; mandatory label — Lexical identity and semantic event type jointly govern modality; retention of case material is separate.
- 2.1.14: E=ListedParticle ∧ Landmark ∧ Facing; allowed {compound, analytic} — Directional relation, target intent and lexical identity are independent guards.
- 3.3.14: E=FutureLṛṭ; if mandatory-context then {Sat}; else if nominative-coreference then {Sat,Lṛṭ}; unresolved other contexts — Optionality is a partition of contextual domains, not unconditional branching.
- 4.2.7: E=SeerRelation ∧ ObjectType=Sāman; affix selection by separate prescriptions — Relational semantic typing and affix selection are independent; supplementary source layer retained.
- 5.1.103: E=KarmanBase ∧ CapableForAction ∧ BowReferent — Conventional referent restriction cannot be inferred from semantic capability alone.
- 6.1.182: Block=PriorAccent ∧ (OtherListedQualified ∨ (AñcDerived ∧ NRetained)) — Prohibition can depend on whether an intermediate deletion occurred; named class must be interpreted, not substring matched.
- 6.2.173: E=Bahuvrīhi ∧ Initial∈{Nañ,Su} ∧ Kap; Target=final vowel before Kap — Operand-relative accent target changes without removing underlying compound conditions.
- 6.4.172: E=Karman ∧ HabitualṆa; infer AṇEffects only for HabitualṆa (traditional inference, not universal equivalence) — Affix identity differs from qualified operational equivalence; a seemingly redundant form may signal scope-limited transfer.
- 7.2.5: Block=IṭSic ∧ Parasmaipada ∧ (HMYFinal ∨ Named ∨ EMarker) — Same prohibition can suppress distinct prior operations; apparent redundancy constrains local scheduling.
- 8.3.81: E=Compound ∧ Left=Bhīru ∧ Right=Sthāna; s→ṣ — Separating instructions can control list correspondence; structural matching distinct from linear adjacency.
Synthetic comparisons: 36, agreement 32; not empirical validation.

## E3-3916 local research (editorial, not final)
- 1.4.78: E=Pradhvam AND Kr AND BindingCausesSuitability — Causal qualification differs from coincident state or literal/secondary lexical sense.
- 2.1.15: E=Anu AND ProximitySense AND Landmark; if E then {compound,not compound} — A specific semantic rule can change modality of a more general one; use vs mention matters.
- 3.3.15: E=Future AND NonTodayOnly; mixed support fails; lamentation separately modeled — Temporal domain exclusivity differs from a nonempty intersection; word-level tense differs from sentence inference.
- 4.2.8: E_narrow=Kali AND SeenSaman; E_supp=(Kali OR Agni) AND qualified extended semantic domain — Keep original-numbered text and supplementary provenance independently; separate specific guard from broad supplement.
- 5.1.104: E=SamayaBase AND TimeArrivedForReferent; carry case guard forward — An explicit field can be redundant locally yet required as inherited information downstream.
- 6.1.183: Block=Div AND JhalInitial AND (Prior168 OR Prior171) — Multiple prior authorizations can be inhibited by one qualified prohibition; do not treat all inflectional accents as blocked.
- 6.2.174: If short-final then select pre-final eligible vowel if exists; otherwise block 6.2.173 fallback and use 6.2.172 where qualified — A target-selection restriction may prevent fallback to the previously available target even if new target is absent.
- 6.4.173: E=Uksan AND Aṇ AND NOT Descendant — Different semantic relation can select distinct deletion targets for same base and affix.
- 7.2.6: NonNit -> {Guna,Vrddhi}; Nit -> Uvaṅ (under other applicable conditions) — Nested choices depend on classification; do not flatten all three outcomes into unconditional alternatives.
- 8.3.82: E=Compound AND Agni AND (StutOrStoma OR (Soma AND LongI)); semantic interpretation separately recorded — A list may have a branch-specific phonological constraint and alternative semantic explanation.


# E3-3919

- 1.4.79: E=ListedWord ∧ Kṛ ∧ Simile — Semantic comparison licenses a designation distinct from literal object relation. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.4.78.htm)
- 2.1.16: E=Anu ∧ LengthRelation ∧ RecognizedLandmark; Landmark and measured entity are ordered roles — Reference-relative geometry is not symmetric merely because both entities have length. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.1.15.htm)
- 3.3.16: E=Root∈{pad,ruj,viś} ∨ (Root=spṛś ∧ Affliction); no Future guard — Identical segmental output can conceal different affix provenance and accent. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.3.16.htm)
- 4.2.9: E=Vāmadeva ∧ SeenSāman; Affix∈{Ḍyat,Ḍya}; Match(ya,Ḍya)=false in cited context — Markers distinguish entities with identical surface realizations; exact technical matching not surface matching. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.2.9.htm)
- 5.1.105: E=ExactLexeme(Ṛtu) ∧ AppointedSeasonArrived; no duration numerical value — Temporal trigger differs from duration and generic season class. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.1.105.htm)
- 6.1.184: E=Nṛ ∧ JhalInitial; permitted local actions={BlockUdātta,DoNotBlock} — Optional prohibition changes modality; not unconditional two fully derived accents. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.184.htm)
- 6.2.175: E=Bahuvrīhi ∧ Bahu ∧ MultiplicityOfFinalReferent; Transfer(NañAccentFamily) includes nonlocal rule 6.2.116 — Scoped analogy transfers a family of operations across noncontiguous locations, not entity identity. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.2.175.htm)
- 6.4.174: Lookup relation keyed by (base,affix,semantic relation) → local operation(s); not a uniform replacement — One enumerated prescription can encode heterogeneous operations and multiple provenance paths to a surface form. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.4.174.htm)
- 7.2.7: E=HalInitial ∧ LightA ∧ IṭSic ∧ Parasmaipada ∧ QualifiedInterveners — Target identity, position and syllable weight independently constrain optional operation. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.2.7.htm)
- 8.3.83: E=Compound ∧ First∈{Jyotis,Āyus} ∧ Second=Stoma — Structure qualifies operation before segmental matching; explicit lexical branches can omit generalized sound guard. (https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.3.83.htm)

- 1.4.80: Qualified(x) ⇒ Before(x,root), outside exceptions — Separate type designation from allowed placement; retain competing analysis (editorial local abstraction).

- 2.1.17: ListedWhole(x) ⇒ Designate(x,Avyayībhāva) — Whole-object registration differs from constructive composition (editorial local abstraction).

- 3.3.17: Root=sṛ ∧ PersistentAgent ⇒ Ghañ; supplementary domains separately — Persistence predicate differs from static immobility or literal duration (editorial local abstraction).

- 4.2.10: Chariot ∧ ConventionalCovering(material,object) ⇒ Affix — Semantic coverage is not literal universal coverage of every component (editorial local abstraction).

- 5.1.106: Vedic ∧ RtuArrival ⇒ Ghas; Sit ⇒ Pada ⇒ not Bha in this context — Technical designation can suppress downstream operation (editorial local abstraction).

- 6.1.185: TitAffix ⇒ Svarita(Affix) — Invisible technical marker determines accent; no inheritance of unrelated optionality (editorial local abstraction).

- 6.2.176: Block=PriorFinalAccent ∧ BahuBahuvrīhi ∧ Guṇādi ∧ ComponentSense — Semantic part relation gates inherited operation; open class is not closed list (editorial local abstraction).

- 6.4.175: Vedic ∧ (base,affix,gender)∈ListedTuples ⇒ LocalFixedOperation — Enumerated result family dispatches heterogeneous transformations (editorial local abstraction).

- 7.2.8: Block=IṭEligible ∧ Kṛt ∧ Initial∈Vaś — Examples do not close a structurally defined class (editorial local abstraction).

- 8.3.84: Compound ∧ Left∈{Mātṛ,Pitṛ} ∧ Right=Svasṛ ⇒ ṣ — Specific authorization can bypass default structural guard (editorial local abstraction).

## E3-3924 editorial local models
- 1.4.81: AllowedPosition(Vedic,qualified)={before,after}; downstream effects not inferred from position alone — Placement authorization independent of designation consequences
- 1.4.82: Intervenes(x,r) depends on type of intermediate constituent, not raw token count — Noncontiguous dependency and typed intervention
- 2.1.18: Outcomes={Avyayībhāva(e),GenitiveTatpuruṣa,Phrase}; separate authorization layers — Optional exception does not automatically restore general construction
- 2.1.19: E=Numeral ∧ LineageMember ∧ CommonContinuity; count does not identify lineage — Cardinality and membership criterion separate
- 3.3.18: RootMeaning × PresentationMode × Gender × Number; local affix guard includes bhāva — Semantic mode independent of inflectional feature values
- 4.2.11: E=BasePāṇḍukambala ∧ ChariotCovered; AllowIni, BlockAṇ — Redundant positive authorization can suppress rival
- 5.1.107: E=Kāla ∧ TimeArrived; no numeric duration implied — Homonymous form does not entail common derivational source
- 6.1.186: E=LaDerived ∧ Sārvadhātuka ∧ (Tāsi∨AnudāttaIt∨DirectionalṄit∨AFinalUpadeśa) ∧ ¬ExcludedRoot — Technical designation may be direction-specific; original instruction properties independent of surface state
- 6.2.177: E=Bahuvrīhi ∧ Prādi ∧ BodyPart ∧ PersistentConfiguration ∧ ¬Parśu — Stable state and temporary pose distinct; technical terms can be context-sensitive
- 7.2.9: Block=IṭEligible ∧ Kṛt ∧ ListedAffixIdentity ∧ ¬QualifiedGrahaException — Surface affix resemblance does not imply technical identity
- 8.3.85: Compound ∧ RetainedGenitive ∧ Svasṛ ⇒ {ṣ,s}; noncompound excluded — Partial surface change need not erase technical identity; modality depends on retained material

## E3-3926 — editorial models
- 1.4.83: QualifiedParticle(x,relation) → K(x); K participates in downstream case licensing — Relation semantics and designation are independent of action-denotation
- 2.1.20: E=Numeral ∧ RiverDenoting ∧ Aggregate; outputs optional compound or phrase — Cardinality alone does not specify aggregate semantics
- 3.3.19: E=NonAgentKāraka ∧ (Designation ∨ separately licensed exception) — Separate semantic role, naming and exception; do not treat ca as unrestricted override
- 4.2.12: E=Chariot ∧ CoveredWith(Skin) ∧ Animal∈{Dvīpin,Vyāghra}; Affix=añ — Context constrains a general material relation; same segmental output may differ in accent
- 5.1.108: E=TimeAssociated ∧ ExtendedDuration; no numerical threshold stated — Duration magnitude and arrival-event predicates differ; explicit restatement can disambiguate inheritance
- 6.1.187: E=SicEnding; O={Initial, independently determined fallback}; fallback differs with iṭ/ending — Optional selection can return a context-computed target rather than a fixed alternative
- 6.2.178: E=Compound ∧ PrefixBefore ∧ FinalMember=Vana; no Bahuvrīhi-only guard — Explicit broader type can terminate inherited narrower type while retaining other conditions
- 7.2.10: Block=PriorIṭAuthorization ∧ SingleVowel(Upadeśa) ∧ Anudātta(Upadeśa), subject to specific rules — Lexical instruction state, class and sense must survive surface changes; lists are evidence not unique root keys
- 8.3.86: E=CombinedPrefixes ∧ BhvādiStan ∧ SoundDesignation; O={s,ṣ}; no compound-only guard — Compound scope termination and source-sensitive root identity are independent


## E3-3928
- 1.4.84: Anu ∧ CausalSense ⇒ KPV ⇒ Accusative (local competition) — Semantic subtype mediates case competition
- 2.1.21: River ∧ ExternalReferent ∧ Name ⇒ mandatory compound — Name identity may restrict general optionality
- 3.3.20: MeasureOrCount ⇒ ghañ candidate; override base-specific ac/ap, preserve independent feminine semantic route — Quantifier domain determines override scope
- 4.2.13: FirstMarriage(woman) ∧ QualifiedRelation ⇒ fixed derivative; Referent may vary — Semantic guard attaches to participant, not necessarily output referent
- 5.1.109: PurposeOf(base,referent) ⇒ ṭhañ; purpose subtype retained — Motivation and intended result can share lexical label but differ in relation
- 6.1.188: E=ListedRoot ∧ LaSārvadhātuka ∧ VowelInitial ∧ NoIṭ ∧ Ṅit; O={initial,affixAccent} — Inherited grammatical case can be reinterpreted to fit new syntactic role; local lexical iṭ condition differs from root-wide seṭ status
- 6.2.179: Compound ∧ First=Antar ∧ Final=Vana ⇒ final accent; not PrefixRequired — Extend prior operation to new operand class without inheriting excluded type guard
- 7.2.11: Block=EligibleIṭ ∧ (Śri ∨ (OneVowel(Upadeśa) ∧ UkFinal(Upadeśa))) ∧ Kit; disputed Git branch separate — Marker interpretation and original lexical state must be separately retained
- 8.3.87: E=QualifiedPrefixOrPrādus ∧ AsRoot ∧ Following∈{y,vowel} ⇒ s→ṣ — Lexical identity plus following context jointly guard transformation

- E3-3930 1.4.85: E=Anu ∧ AssociationSense ⇒ Karmapravacanīya; case selection separately resolved — Semantic case relation is distinct from realized case morphology (editorial)

- E3-3930 2.1.22: InScope(rule) ∧ CompoundBy(rule) ⇒ Tatpuruṣa; downstream operations depend on designation — Scope label can carry inherited semantic criteria and activate remote operations (editorial)

- E3-3930 3.3.21: RootID=Iṅ ∧ LocalSense ⇒ Ghañ; supplementary branches separate — Affix override uses exact lexical ID; supplementary semantics must retain provenance (editorial)

- E3-3930 4.2.14: Vessel(base) ∧ LocativeSupport ∧ QualifiedLeftover ⇒ TaddhitaAsPrescribed — Physical event and grammatical relation cannot be inferred from each other mechanically (editorial)

- E3-3930 5.1.110: E=Purpose ∧ ((base=Viśākhā ∧ referent=Mantha) ∨ (base=Āṣāḍha ∧ referent=Daṇḍa)) — Ordered correspondence is not Cartesian-product matching (editorial)

- E3-3930 6.1.189: E=Abhyasta ∧ LaSārvadhātuka ∧ VowelInitial ∧ NoIṭ ⇒ Mandatory(InitialUdātta) — Explicit renewal of an inherited field can terminate its linked modality (editorial)

- E3-3930 6.2.180: Compound ∧ PrefixBefore ∧ FinalMember=Anta ⇒ FinalUdātta — Identical-looking adjacent instructions may name different operands and attach to different slots (editorial)

- E3-3930 7.2.12: E=San ∧ (Grah∨Guh∨UkFinal); inhibit Iṭ → JhalInitial(San) → Kit → BlockGuṇa — Resolve apparent dependency cycles by establishing causal order and distinguishing derived eligibility from input (editorial)

- E3-3930 8.3.88: E=ListedPreceding ∧ (SvapAfterSamprasāraṇa ∨ ExactSūti ∨ Sama) ⇒ s→ṣ; reduplication-specific visibility separate — Operand recognition may depend on prior transformation, lexical form, or semantic granularity; visibility is operation-relative (editorial)

## E3-3932 — local abstractions
- 1.4.86: Inferior(x,y) ∧ anuSignalsRelation ⇒ Designate(anu); Acc(y) via 2.3.8; Asymmetric semantic relation with one designated morphological endpoint
- 2.1.23: Dvigu(x) ⇒ Tatpuruṣa(x); subsequent suffix eligibility still separately qualified; Subtype designation exposes inherited operations without constructing another object
- 3.3.22: Root=RuSound ∧ UpasargaUpapada ⇒ Ghañ; local override Ap; A contextual condition changes affix choice for one lexical identity
- 4.2.15: SleepOnSthaṇḍila(x) ∧ PrescribedVow(wholeMeaning) ⇒ Taddhita; Whole-expression semantic qualification is not reducible to a component or physical event
- 5.1.111: Purpose(x,y) ∧ Member(x,G_witness) ⇒ Chha; separate structural supplement; Lexical membership and structural generation are distinct sources of authorization
- 6.1.190: Abhyasta ∧ LaSārvadhātuka ∧ ¬HasUdātta(ending) ⇒ InitialUdātta; Negative state predicate differs from explicit technical label; survives deletion/substitution
- 6.2.181: PriorFinalUdātta ∧ Prefix∈{ni,vi} ⇒ Block(6.2.180); downstream accent independently computed; Blocking an operation is not a complete output assignment
- 7.2.13: In liṭ: restrict baseline blocks 7.2.10/11 to list; separately block relevant alternative iṭ for stu group; KṛWithSuṭ exception; no converse implication outside liṭ; Domain restriction may modify several independent justifications and leave other domains unaffected
- 8.3.89: ListedPreceding ∧ Snā ∧ SkillMeaning ⇒ s→ṣ; Identical phonological environment can yield different output depending on semantic state

## E3-3934
- 1.4.87: Upa ∧ (Excess ∨ Inferiority) ⇒ K; Excess ⇒ Abl(comparator); Inferiority ⇒ Acc(superior) — Classification does not uniquely determine case; semantic branch selects consumer
- 2.1.24: Acc(x) ∧ ListedHead(y) ∧ Compatible(x,y) ⇒ Optional(Tatpuruṣa); supplement separate — Open extension requires explicit evidence; distinguish original list and supplementary authorization
- 3.3.23: SamContext ∧ Root∈{yu,dru,du} ⇒ Ghañ — Specific prefix guard, not any prefix
- 4.2.16: PreparedIn(x,locus) ∧ Bhakṣa(x) ⇒ Taddhita(locus) — Event role (locus) and result type independently constrain affix selection
- 5.1.112: Purpose ∧ Samāpana ∧ PriorPada ⇒ Cha; PriorBahuc alone insufficient — Structural constituent typing distinguishes preceding word from preceding affix
- 6.1.191: Sarva ∧ (SupPresent ∨ SupElided) ∧ ¬Akac ⇒ InitialUdātta (local supplemented model) — Deleted structure may remain relevant; supplementary restriction separate
- 6.2.182: PariCompound ∧ (NaturallyBilateral(y) ∨ y=Maṇḍala) ⇒ FinalUdātta — Semantic property and named exception are distinct paths; output can converge across compound parses
- 7.2.14: Niṣṭhā ∧ (Śvi ∨ Īdit) ⇒ ¬Iṭ; separate Ḍīṅ inference and Odit ⇒ N-substitution — Lexical grouping may imply a prerequisite of an independent downstream operation
- 8.3.90: SūtraQualifier ∧ ExactForm ⇒ RetroflexFixedForm — Fixed-form exception constrains both lexical and affix scope

## E3-3936 — local editorial models

- 1.4.88: Semantic relation selects designation and consumers. Model: Particle∈{apa,pari} ∧ Exclusion(event,entity) ⇒ K; K enables 2.3.10; pari exclusion enables 8.1.5
- 2.1.25: An inherited condition may bypass a rule yet remain active downstream. Model: Eligible=Svayam ∧ KtaHead ∧ Compatible; Accusative condition not consumed locally
- 3.3.24: Final string with a prefix-like component does not prove prefix presence at earlier operation. Model: Root∈{śri,ṇī,bhū} ∧ NoUpasargaAtDerivation ⇒ Ghañ
- 4.2.17: Lexical sense rather than string identity determines eligibility. Model: BaseSense∈{spit,pot} ∧ FoodPreparedIn ⇒ Yat
- 5.1.113: Fixed form may encode semantic restriction and selective marker effects. Model: Purpose(Ekāgāra,x) ∧ Thief(x) ⇒ FixedForm; marker effect bounded
- 6.1.192: Target is selected relative to affix boundary, not fixed initial index. Model: ListedAbhyasta ∧ Pit(LaSārvadhātuka) ⇒ Accent(VowelBeforeAffix)
- 6.2.183: Semantic negative guard and naming guard are independent; absence of evidence is not negative evidence. Model: PraCompound ∧ NonSvāṅgaMeaning(y) ∧ Name ⇒ FinalUdātta
- 7.2.15: Optionality has a scope key; do not promote local property to global root flag. Model: OptionalIṭ(root,qualifier) ∧ Match(qualifier,context) ∧ Niṣṭhā ⇒ BlockIṭ, subject to fixed exceptions
- 8.3.91: Same term in metalanguage may denote ordinary rather than technical class. Model: LineageName(Kapisthala) ⇒ fixed ṣṭh form; compositional meaning not licensed

## E3-3938
- 1.4.89: KP(āṅ,c) iff qualified boundary or inclusive extent; not a general spatial exclusion
- 2.1.26: Eligible = Khatvā_acc ∧ Kta ∧ Censure; compound required within this conventional meaning
- 3.3.25: vi-context ∧ root∈{kṣu,śru} ∧ inherited semantic domain ⇒ ghañ
- 4.2.18: Locus(curd,e)∧food⇒ṭhak here; Instrument(curd,e)⇒candidate 4.4.3; same surface result possible
- 5.1.114: E=conventional rapid cessation (Kāśikā); Δt>0, no numeric upper bound; later same-clock-time reading separate
- 6.1.193: Lit(affix)⇒Udātta(previous vowel at qualified stage); position may change after deletion
- 6.2.184: Member_of_attested_or_justified_ākṛtigaṇa(x)⇒FinalUdātta; alternate structural analyses can converge
- 7.2.16: BlockIṭ=Ādit∧Niṣṭhā subject to 7.2.17; transfer depends on original relied-upon qualification, not arbitrary context equality
- 8.3.92: LeadingSense∧qualified lexical formation⇒fixed ṣṭh; no extension to measure sense

## E3-3940
- 1.4.90: KP(p,c) if p∈{prati,pari,anu} and semantic relation∈{indicator,state,share,distribution}; case operation depends on relation.
- 2.1.27: Sāmi∧KtaBase∧syntactic relation⇒Tatpuruṣa compound; local Accusative guard not consumed.
- 3.3.26: E=Root(nī)∧Upapada∈{ava,ud}∧qualified meaning; choose ghañ; separately licensed ac possible.
- 4.2.19: E=Udaśvit∧LocusOfPreparation∧Food; outcomes={ṭhak,aṇ} subject to remaining rules.
- 5.1.115: E=InstrumentalComparator∧SimilarityDomain=Action⇒vati; quality/substance comparisons not licensed locally.
- 6.1.194: For qualified ṇamul: targets={initial,lit-preceding vowel}; distinct output count=cardinality of deduplicated targets, not number of rule branches. Repeated second member is separately governed by 8.1.3.
- 6.2.185: E=Compound∧First(abhi)∧Final(mukha)⇒FinalUdātta; no universal body-part or persistence guard inherited here.
- 7.2.17: Ādit∧Niṣṭhā∧(Bhāva∨Ādikarman)⇒optional BlockIṭ; other contexts retain applicable prohibition; supplementary śak branch separate.
- 8.3.93: Meaning∈{tree,seat}∧qualified lexical form⇒fixed viṣṭara; otherwise this rule does not license retroflexion.


### E3-3942 1.4.91
E=Abhi AND relation∈{sign,characterization,distribution}; share excludes E; independent upasarga and transitivity evaluated separately

Same surface case need not have same licensing relation
Source: https://sanskritvidya.com/panini/1/4/91


### E3-3942 2.1.28
Let T be time interval and C contact set; full contact iff T⊆C; 2.1.28 permits proper partial contact with kta; no numerical duration fixed

Interval coverage is independent from mere temporal association
Source: https://sanskritvidya.com/panini/2/1/28


### E3-3942 3.3.27
E=Prefix(pra) AND root∈{dru,stu,sru}; E⇒Ghañ

Prefix-specific lexical selection, not sound-only matching
Source: https://sanskritvidya.com/panini/3/3/27


### E3-3942 4.2.20
E=Kṣīra AND locus(preparation); later interpretation does not require edible-solid predicate; authorize ḍhañ

Inherited category may be locally narrowed or removed; example tests interpretation
Source: https://sanskritvidya.com/panini/4/2/20


### E3-3942 5.1.116
E=(case∈{6,7}) AND ivaComparison; action predicate not required

Comparison relation and morphological case are distinct
Source: https://sanskritdocuments.org/~sanskrit/learning_tools/ashtadhyayi/vyakhya/5/5.1.116.htm


### E3-3942 6.1.195
E=VowelFinal(UpadeśaView(root)) AND Yak AND AgentConstrual; outcomes={initialUdātta, YakAccent under independent conditions}

Same suffix and surface form can differ by semantic role; original-state view can be rule-qualified
Source: https://sanskritdocuments.org/~sanskrit/learning_tools/ashtadhyayi/vyakhya/6/6.1.195.htm


### E3-3942 6.2.186
E=Compound AND first=apa AND final=mukha; prescribe final accent; next scope carries apa alone

Separate rule segmentation encodes selective future inheritance
Source: https://sanskritdocuments.org/~sanskrit/learning_tools/ashtadhyayi/vyakhya/6/6.2.186.htm


### E3-3942 7.2.18
R={(form_i,meaning_i):i=1..8}; not Cartesian product; analogy requires separate support; effort qualifier may denote specific object

Ordered mapping with semantic type constraints and explicit analogical extensions
Source: https://sanskritvidya.com/panini/7/2/18


### E3-3942 8.3.94
E=MeterName AND vi+stṛ+Ghañ; output=viṣṭāra; inherited operation not fixed string

Cross-rule lexical inheritance can require recomputing form under independent affix rule
Source: https://sanskritvidya.com/panini/8/3/94

## E3-3944
- 1.4.92: E=Prati ∧ (RepresentativeOf(x,y) ∨ RepaymentFor(x,y)); case via independent 2.3.11
- 2.1.29: T⊆C ∧ Time(T) ∧ Acc(T) ∧ Subanta(y) ⇒ optional compound; kta not necessary
- 3.3.28: f(पूङ्)=f(पूञ्)=पू; f(लूञ्)=लू; R={(निर्,पू),(अभि,लू)}; membership via f, identity retained
- 4.2.21: NamedPeriod(p) ∧ FullMoonName(m) ∧ Contains(p,m) ⇒ taddhita(m,locative meaning)
- 5.1.117: E=AccRelated(x) ∧ Deserves(x,action) ⇒ vati; not merely Similar(action,other)
- 6.1.196: if Set(Thal): choices={iṭ,final,initial,lit-target}; else {lit-target}; distinct positions and accented output count need derivation
- 6.2.187: E=Apa∧FinalMember∈{listed identities,plough-name class}; if AcSamāsānta, independent accent; otherwise current rule
- 7.2.19: E=Root∈{धृष्,शस्} ∧ Niṣṭhā ∧ Impudence; restrict prior no-iṭ authorizations; alternative branch separately recorded
- 8.3.95: E=Compound ∧ First∈{गवि,युधि} ∧ Second=स्थिर; prescribe ṣ and qualified aluk; alternative derivation separate

## E3-3946
- 1.4.93: E=(token∈{अधि,परि}) ∧ ¬AddsNewMeaning(token,context); assign K; suppress competing labels locally — Semantic redundancy relative to context is distinct from semantic emptiness
- 2.1.30: E=Instrumental(x) ∧ ((QualityWord(y) ∧ CausedBy(quality(y),referent(x))) ∨ y=अर्थ); form compound — Causal association differs from mere adjacency or possession; literal lexical branch separate
- 3.3.29: E=prefix∈{उद्,नि} ∧ root∈{गॄ शब्दे,गॄ निगरणे}; prescribe घञ् rather than अप् — Unqualified common phonological name may refer to multiple distinct lexical identities; no collapse of root records
- 4.2.22: E=NamedIntervalByFullMoon ∧ base∈{आग्रहायणी,अश्वत्थ}; affix=ठक् — Specialized affix can inherit a complete semantic relation without generalizing its lexical domain
- 5.1.118: E=Vedic ∧ Prefix ∧ RepresentsActionWithParticipant; prescribe वति in own sense — A lexical element can express a richer semantic structure when its ordinary host is absent
- 6.1.197: E=(marker∈{ञ्,न्}) ∧ qualifying affix present in relevant view; assign initial udātta; historical affix alone insufficient locally — Historical grammatical relevance must be rule-specific, not globally inherited after deletion
- 6.2.188: E=Compound ∧ first=अधि ∧ AboveReferent(second,context); assign final udātta — Spatial semantic predicate independent of string prefix and alternate compound analysis
- 7.2.20: E=Niṣṭhā ∧ root∈{दृह्,दृंह्} ∧ sense∈{स्थूल,बलवत्}; fixed form implies earlier visible deletion; distinguish n-present and n-absent paths — Same surface deletion can differ in visibility; fixed prescription may change dependency availability
- 8.3.96: E=first∈{वि,कु,शमि,परि} ∧ second=स्थल ∧ qualified compound; s→ṣ; distinct parse retained — Same local phonological exception can operate on multiple grammatical parse types; explicit length limits scope
No synthetic tests; models are editorial.


## E3-3948 (editorial; no proofs)
- 1.4.94: Praise(su,C) ⇒ K(su,C); K displaces Upasarga locally; 8.3.65 requires Upasarga — Semantic designation can disable a phonological operation without changing the particle string
- 2.1.31: E=ThirdCase(x) ∧ [y∈listed lexemes ∨ Sense(y)=Deficit]; avara supplementary, not base list — A mixed operand list can contain both named lexemes and a semantic class
- 3.3.30: E=RootSense=scatter ∧ ObjectType=grain ∧ Prefix∈{ud,ni}; then ghañ — Semantic argument type is neither root denotation nor affix denotation
- 4.2.23: E=base∈{phālgunī,śravaṇā,kārttikī,caitrī} ∧ NamedInterval; Affixes={aṇ,ṭhak} — Optional specific operation retains independently available default
- 5.1.119: E=GenitiveSupport(base) ∧ GroundOfNaming(base,p); form abstract noun denoting p with tva or tal — Abstract a licensing property rather than arbitrary attribute; semantic typing survives nominalization
- 6.1.198: E=Āmantrita(state or qualified history); set initial vowel udātta; historical recognition permitted even for luk — Rule-relative historical affix relevance can include lum deletion; contrast 6.1.197
- 6.2.189: E=prefix=anu ∧ (Dependent(second,parse) ∨ lemma(second)=kanīyas); assign final udātta — Semantic head selection distinguishes accent despite identical unaccented surface form
- 7.2.21: E=LordSense ∧ qualified lexical root; fixed output; further denominal derivation retains separate pari + base — Fixed form need not be opaque for later derivation; boundaries affect both accent and affix selection
- 8.3.97: E=listed predecessor ∧ second=stha; s→ṣ; expanded operands require separate authorization — Long operand lists require independent tokenization and preservation of fixed case endings

## E3-3950 — provisional abstractions
- 1.4.95: E=Ati AND (ContinuesAfterGoal OR Praise) — Threshold completion and evaluative quality are distinct triggers for one designation
- 2.1.32: E=(CoreCondition AND TraditionalLicense) OR DocumentedExtension; exceptions not Boolean complement — Bahula permits attested under- and over-extension relative to the core predicate; not a wildcard
- 3.3.31: E=Root(stu) AND Prefix(sam) AND RitualContext AND LocusReading — Semantic domain and argument role jointly constrain affix selection
- 4.2.24: E=DeityRecipient(x,y) OR ConventionallyLicensedHymnDeity(x,y); analogy separate; ScopeReset(संज्ञा) — Reasserting a shared argument can reset its prior attached qualification
- 5.1.120: AllowedAffixes(x,c)=LicensedSpecial(x,c) ∪ LicensedGeneral(x,c) within explicit coexistence domain — Exception does not invariably eliminate general rule; explicit coexistence modifies conflict policy
- 6.1.199: E=Lexeme∈{pathi,mathi} AND QualifiedPresentSarvanamasthana; historical deleted affix insufficient — Historical affix visibility requires rule-specific authorization, not merely stored provenance
- 6.2.190: E=AnuCompound AND Puruṣa AND (SecondaryInstruction OR SubsequentMention); not MereFollowing — Discourse relation can distinguish identical unaccented compound forms
- 7.2.22: E=Kaṣ AND Niṣṭhā AND (Hardship OR Dense/Inaccessible OR LicensedCauseOfHardship) — A semantic prohibition may extend to traditionally licensed causal metonymy, not arbitrary causal neighbors
- 8.3.98: E=TraditionallyLicensedMember(x) AND TargetS(x); apply ṣ; not unrestricted pattern matching — Lexically authorized exceptions can bypass general prerequisites; open class requires evidence of membership

- E3-3952 1.4.96: KPV(api,c) if sense(c)∈{implicit meaning,capacity,permission,censure,conjunction}; case eligibility requires direct qualified relation — Implicit semantic participant and surface neighbour are distinct; designation alone does not assign case to every nearby nominal.

- E3-3952 2.1.33: Eligible = instrumental(agent/instrument) ∧ qualified kṛtya ∧ rhetorical attribution; evaluative polarity separately determined — Same attributed predicate can support opposed pragmatic interpretations; distinguish clarification from exclusivity.

- E3-3952 3.3.32: Ghañ if Root(stṛñ) ∧ Pra ∧ ¬YajñaDomain; failure does not prescribe replacement — Negative semantic domain guard does not itself determine a fallback operation.

- E3-3952 4.2.25: Authorize(a→i) ∧ PreserveEffect(i,6.4.148) in qualified path; i→ai→āy before suffix a — Prescriptive efficacy can justify a narrow exception to an otherwise applicable deletion; not universal suppression of later transformations.

- E3-3952 5.1.121: Block(a,x) iff LaterBhāva(a) ∧ NañFirst(x) ∧ Tatpuruṣa(x) ∧ ¬ListedException(x); tva/tal outside blocked set — A negative rule can constrain only a selected affix range and parse class; exceptions may reveal independent class membership.

- E3-3952 6.1.200: AccentPositions(w)={first vowel,last vowel} jointly; not alternatives {{first},{last}}; override single-udātta invariant in qualified domain — Simultaneous multi-target operation is distinct from choice among individual targets; invariant needs scoped exception.

- E3-3952 6.2.191: Base B=Ati ∧ (¬Kṛdanta ∨ Pada); supplementary S=Ati ∧ UnderstoodOmittedVerb; B and S differ in both directions; not silently unioned — Semantic provenance may correct extensional over- and under-coverage of a surface-class predicate.

- E3-3952 7.2.23: Local BlockIṭ = Ghuṣ ∧ Niṣṭhā ∧ ¬Viśabdana; jñāpaka evidence for ¬Mandatory(ṇic) under cited interpretation; no universal proof — A nonvacuity argument can infer conditional modality; competing lexical account must stay separate.

- E3-3952 8.3.99: E = Next(e) ∧ Previous(Iṇ∪Ku) ∧ Previous≠g ∧ Name; previous evaluated in rule-visible state — Explicit phonological exclusion may depend on underlying state; embedded gaṇasūtra status distinct from numbered corpus entry.


E3-3954 1.4.97 — KPV(adhi,c) if Owns(owner,owned); locative endpoint depends on construction, not symmetric ownership — Directed relation and selected case-bearing endpoint are distinct. (editorial, untested).


E3-3954 2.1.34 — Eligible iff Instrumental(x) ∧ Condiment(x) ∧ Food(y) ∧ Prepares(x,y); optional compound — Implicit semantic event can establish constituent compatibility without an overt verb. (editorial, untested).


E3-3954 3.3.33 — Eligible=Stṛ ∧ Vi ∧ Extension ∧ ¬SpeechDomain — Positive semantic predicate and independent negative domain restriction; sandhi segmentation controls modality. (editorial, untested).


E3-3954 4.2.26 — Eligible=BaseŚukra ∧ DeityOf; operation=Ghan — Lexical affix override retains inherited semantic relation. (editorial, untested).


E3-3954 5.1.122 — Allowed(x)=EligibleSpecial(x) ∪ {imanic,tva,tal} in qualified domain; no Cartesian affix stacking — Local optionality is explicit preservation of a competing operation family, not generic fallback. (editorial, untested).


E3-3954 6.1.201 — If lemma=kṣaya and sense=dwelling, target=initial vowel; no double-accent inference — Lexical homographs require sense and derivational provenance; do not leak previous simultaneous operation. (editorial, untested).


E3-3954 6.2.192 — If NiCompound ∧ ¬NidhānaSense then final accent; independently derived same accent may exist for avyayībhāva — Semantic negation qualifies rule eligibility, not globally negative outcome; structural routes converge. (editorial, untested).


E3-3954 7.2.24 — BlockIṭ=ArdQualified ∧ Prefix∈{sam,ni,vi} ∧ Niṣṭhā — Conjunctive identity/context restriction; negative result of this rule does not prove positive iṭ universally. (editorial, untested).


E3-3954 8.3.100 — If prior condition AND Nakṣatra then locally {s,ṣ}; otherwise prior rule or independent rules remain — Specific rule changes operation modality without discarding inherited exclusion. (editorial, untested).

## E3-3956 — local editorial abstractions
- 1.4.98 — Optional designation can change downstream accent without requiring a change of visible word. Model: If Adhi(c) AND Authority(c) AND Kṛ(c), local labels {KPV,gati} as alternatives; accent consequences differ.
- 2.1.35 — Typed semantic relation rather than mere adjacency; implicit event distinct from deletion Model: Eligible iff Instrumental(x) AND MixingAgent(x,y) AND Bhakṣya(y); local optional compound
- 3.3.34 — Condition may apply to a containing structure rather than the target itself. Model: Eligible if Root=stṛ AND Prefix=vi AND Exists whole w: Constituent(derived,w) AND MeterName(w)
- 4.2.27 — Affix-conditioned allomorphy; operation authorization is jointly constrained, not a global lexical replacement. Model: If DeityRelation(base,c) AND base in {Ap onapāt,Apāṃnapāt}, jointly authorize gha and stem-allomorph; absence of suffix does not authorize stem change.
- 5.1.123 — Semantic class membership and enumerated membership are distinct; contextual co-listing constrains polysemy. Model: E=PropertyAbstraction AND (SpecificColourQuality OR DṛḍhādiMember); permitted set includes ṣyañ, imanic, tva, tal
- 6.1.202 — Same phonological form can receive distinct accent by semantic role and derivational provenance. Model: If Lexeme=jaya AND DenotesMeansOfVictory then initial udātta; no local effect for event-denotation.
- 6.2.193 — Parse-specific eligibility and redundant output pathways; inclusion can be indirect evidence of nonmandatory operation. Model: If Prati AND AṃśvādiMember(second) AND Tatpuruṣa then final accent; rājan has independent suffix path when ṭac present.
- 7.2.25 — Semantic guards may be qualitative; a word used in a prescription can provide evidence about a different operation. Model: If Abhi AND Ard AND NearOrNotVeryRemote AND Niṣṭhā, block iṭ. Fixed metalinguistic word attests a separate qualified exception.
- 8.3.101 — Conjunctive phonological and morphological guards; supplementary restrictions remain separate. Model: If short i/u before s AND Taddhita(f) AND StartsT(f) AND not excluded tiṅanta, authorize ṣ locally.

- E3-3958 1.4.99: P(x) iff x is a qualified replacement of L, excluding taṅ/āna under 1.4.100; not P(L) by default. Finite labels have orthogonal dimensions. — Distinguish designation of an abstract placeholder from designation of its replacements; labels person/number and pada are different dimensions. (provisional)

- E3-3958 2.1.36: For tadartha branch: Dative(x) AND MaterialFor(y,x). Other enumerated branches evaluated independently; no global purpose wildcard. — A purpose relation does not imply a material-to-product relation; apparent redundancy is traditional evidence of narrower scope. (provisional)

- E3-3958 3.3.35: Prefix=ud∧root=grah ⇒ ghañ [provisional] — Domain-specific supplementary expansion is not a change to the original guard. (provisional)

- E3-3958 4.2.28: B={two deity stems}; A={घ,छ}; authorization B×A, not zip(B,A); four local pairings, not necessarily four distinct outputs. — Equal cardinality is not sufficient to infer correspondence; rule separation can express the Cartesian product. (provisional)

- E3-3958 5.1.124: BaseEligible AND (Bhāva OR Action); action-result interpretation retained as separate model or figurative extension, not merged as unconditional rule. — Retain alternative semantic analyses rather than collapse action and produced object. (provisional)

- E3-3958 6.1.203: If LicensedVṛṣādi(x,context) then Accent(x,initial)=udātta. Listed or traditionally evidenced pattern membership; no arbitrary default. — Class membership can cross derivational categories; open class is not unrestricted arbitrary extension. (provisional)

- E3-3958 6.2.194: E=UpaPrefix AND Tatpuruṣa AND (VowelCount(second)=2 OR Ajina(second)) AND NOT Gaurādi(second); if E, final udātta. Otherwise local rule does not fire, not universal prohibition. — Union of quantitative and lexical guards, intersected with structural guard and lexical exclusions. (provisional)

- E3-3958 7.2.26: Qualified sense of root Vṛt AND ṇi AND niṣṭhā → block iṭ and delete ṇi; competing vartita authorization separately retained. Not equivalent to NiṣṭhāMeaning(study). — Attach semantic guard to the right constituent, not merely to output category; preserve dissenting authorization. (provisional)

- E3-3958 8.3.102: NisTap AND not intended repeated action → local ṣatva; distinguish Vedic alternate authorization. — Semantic intention and event count are not interchangeable; Vedic alternative kept separate. (provisional)


## E3-3960
- 1.4.100: A(x)=Lsub(x) AND (x in Taṅ OR x in {Śānac,Kānac}); A⇒Ātmanepada; 1.4.99 otherwise in its domain — Typed substitute identity, not literal ending, governs exclusive designation
- 2.1.37: Core=ABL(x) AND y=bhaya; V1,V2 separately labeled extensions, not universal synonym matching — Separate original predicate, competing supplemental extensions, and independent general authorization
- 3.3.36: E=Grah AND Sam AND FistGripSense; MeasureSense not sufficient — Polysemy resolution through nonredundancy and attachment of semantic qualifier
- 4.2.29: Allowed(Mahendra,deity)={gh,aṇ,cha} — Explicit enumeration avoids ambiguity of inheritance reach
- 5.1.125: E⇒{yat,delete(na)} as jointly authorized effects; alternate analysis adds ṣyañ only in its own evidence layer — Atomic group deletion and sequential deletions can differ in historical visibility
- 6.1.204: E=ComparisonTerm(w) AND NamesComparand(w); E⇒InitialUdātta(w); existence of deleted kan alone not globally sufficient — Rule-local historical relevance inferred through traditional nonredundancy argument
- 6.2.195: E=SuCompound(x) AND Tatpuruṣa(x) AND Censure(utterance(x)); Praise(su) compatible with Censure(utterance) — Lexical evaluative polarity differs from whole-utterance pragmatic polarity
- 7.2.27: R(r)={Fixed(r),Regular(r)}; Fixed(r) entails NoIṭ AND DeleteṆi plus root-specific effects; not independent toggles — Branch-level optionality couples operations; root-dependent effects and provenance retained
- 8.3.103: E=EligibleS AND NextListedT AND WithinMetricalPāda; E⇒S→Ṣ — Metrical boundary is an independent contextual guard, not simply token adjacency

## E3-3962 — provisional local abstractions
- 1.4.101: For j=0..17 in the ordered 3.4.78 inventory: pada=floor(j/9), person=floor((j mod 9)/3); local mapping only — Partition before ordered correspondence; distributed grouping is not global pairing
- 1.4.102: number(j)=j mod 3; person and number labels coexist for each ordered tiṅ item — Orthogonal classification axes can coexist on one grammatical element
- 2.1.38: E=Ablative(x) AND Listed(y) AND LicensedPair(x,y); unknown pairs remain unresolved — Attested restricted lexical relation is not a quantitative threshold or unrestricted optionality
- 2.1.39: E=Ablative(x) AND (Meaning(x) in {stoka,antika,dūra} OR Lexeme(x)=kṛcchra) AND Kta(y) — Scope of a semantic-class operator may cover only a subset of an enumeration
- 3.3.37: R={(pari,nī,dyūta),(ni,iṇ,abhreṣa)}; not unrestricted product of three sets — Ordered correspondence extends to a relation over three independently typed axes
- 4.2.30: E=Soma AND DeityRelation; O=ṭyaṇ; marker effects={vṛddhi,ṅīp}; downstream conditions separate — One affix can carry multiple independent operation-enabling properties
- 5.1.126: Base E=Lexeme(sakhi) AND (bhāva OR karman); supplementary eligibility indexed by commentary account — Authority-specific rule extensions and semantic constraints must remain separate
- 6.1.205: E=NiṣṭhāEnding(w) AND VowelCount(w)=2 AND InitialVowel(w)≠ā AND Name(w); E⇒InitialUdātta(w) — Orthogonal conjunction of derivational, quantitative, phonological and semantic guards
- 6.2.196: Before: FinalAllowed=0 or 1 obligatorily by parse; after qualified rule: FinalAllowed∈{0,1}; preserve provenance of each branch — Same optionality output may extend an unavailable operation or relax a mandatory one
- 7.2.28: On intersection of local E and prior prohibitions: Iṭ∈{0,1}; outside E do not modify prior state — Precedence on intersection does not erase independent application domains
- 8.3.104: E=Yajus AND QualifiedFollowing AND OtherSoundGuards AND TraditionAllows; E⇒ṣ — Tradition-indexed rule sets differ from unconstrained per-token optionality

## E3-3964
- 1.4.103: For ordered sup inventory index j, Number(j)=j mod 3; group=floor(j/3), 0≤j<21 (editorial; case classification not conferred by this rule alone). — Reuse number mapping across different typed inventories; preserve position identities.
- 2.1.40: E=Locative(x)∧GroupMember(y)∧CompatibleSemanticRelation(x,y); classify parse independently. — Implicit events can license case; plural group reference is not a literal singleton.
- 3.3.38: E=Prefix(pari)∧Root(iṇ)∧RegularSuccession; E⇒घञ्. No claim of actual scheduler behavior. — Order-sensitive semantic predicate, not literal repetition; alternative textual factoring is not canonical rewriting.
- 4.2.31: E=DeityRelation∧base∈{वायु,ऋतु,पितृ,उषस्}; affix=यत्; downstream transform depends on base. — Shared affix authorization does not imply identical derivational trajectory.
- 5.1.127: R={कपि,ज्ञाति}×{भाव,कर्म}; |R|=4, two displayed derived strings. — Local suspension of ordered correspondence; distinguish semantic derivations from surface forms.
- 6.1.206: Named∧Niṣṭhā∧other guards⇒6.1.205; listed non-name⇒6.1.206; visibleNiṣṭhā(earlierRule,H) can remain true despite later k/ṣṭ effects. — Rule-relative grammatical classification depends on which transformations are visible.
- 6.2.197: E=Bahuvrīhi∧first∈{द्वि,त्रि}∧second∈{पाद्,दत्,मूर्धन्}; local final accent optional. Target=final(compound,branch), not a fixed lexical index. — Bind accent to whole compound, resolve target after selecting qualified morphology; explicit inclusion is evidence of nonmandatory samāsānta.
- 7.2.29: Prior Iṭ∈{absent, present}; qualified hair context changes allowed states to {absent,present}; supplementary senses separate. — Same optional state reached from opposite prior lexical defaults; do not collapse lexical identities.
- 8.3.105: E=Vedic∧target∈{स्तुत,स्तोम}∧soundGuards∧TraditionAllows; PreviousWord need not equal CompoundMember. — Boundary type and rule explanation distinct from general prohibition; preserve authority-specific variation.


## E3-3968 — provisional abstractions
- 1.4.104: L(x)←L(x)∪{vibhakti}; for a consumer of 1.3.4, test Vibhakti(x) before deleting terminal t/u/s/m markers (exact pratyāhāra scope requires audit). — Independent label coexistence protects later operations; do not overwrite number/person.
- 2.1.41: Eligible(x,y)=Locative(x) ∧ y∈{siddha,śuṣka,pakva,bandha}; local authorization only, not universal acceptance. — Explicit instances can elaborate a broad attestation rule without granting unbounded closure.
- 3.3.39: E=Prefix∈{vi,upa}∧Root(śī)∧Turn; in qualified extent overlap use gh-añ per Nyāsa; not a global override. — Explicit semantic condition can override a competing general operation even where meanings overlap.
- 4.2.32: For b∈SixBases and deity relation, A(b)={cha,yat}; Default(b)=ṇya if vāstoṣpati else aṇ (local explanation). 12 licensed pairings, not 12 proven surface forms. — A shared specialized operation can displace different default operations for different lexical operands.
- 5.1.128: Eligible(b,m)=((EndsPati(b)∨Purohitādi(b))∧m∈{bhāva,karman})∧¬(RajEnding(b)∧Compound(b)) for rajan branch; do not generalize exclusion to others. — Set-membership, suffix predicate and compound exclusion are distinct guards; defaults vary per base; cross-product rather than zip.
- 6.1.207: E=Lemma(āśita)∧AgentMeaning; Accent(first)=udātta when E; no local authorization for Patient/Event. — Semantic role is a typed guard for accent; the same unaccented stem does not suffice.
- 6.1.208: If rikta AND designation AND guards(6.1.205), initial={1}; if rikta and ordinary use, initial={0,1}. Other branches not audited. — Priority can favor an earlier rule in a specific overlap; numeric order is not a complete conflict policy.
- 6.2.198: If Bahuvrīhi∧ṢacDerived(sakthi)∧¬EndsKra(first), final accent optional. If EndsKra, this exception fails; cit default final accent remains. — A prohibition on optionality is not a prohibition on the underlying operation; morphological history and suffix feature determine default.
- 6.2.199: Position∈{first.begin,first.end,second.begin,second.end}; Allowed(form,position,tradition) requires attested local authorization; immediate rule second.begin for qualified Vedic saktha; broader commentary evidence separate. — Attested variability needs a bounded evidence relation over structural accent positions rather than universal random choices.
- 7.2.30: Nistha: fixed branch {NoIṭ, Cāy→Ci} or regular cāy branch. Ktin: Ci obligatory per supplementary text, not by unrestricted extrapolation. — A fixed optional form and obligatory extension in another affix domain must be modeled separately; preserve competing analyses.
- 8.3.106: Vedic∧PriorWordTrigger∧TargetS∧TeacherPolicy → local ṣ substitution. No compound prerequisite; examples attest one form, not free variation across recensions. — Relative word reference is not restricted to compound containment; tradition-specific authorization and metrical/domain restrictions remain independent.

### E3-3972 / 1.4.105
Person2(x) eligible if YuṣmadReferent(x) ∧ SameKāraka(x); overt realization and linear order are not necessary conditions. Not a constraint that all la substitutes must be second-person.
Semantic co-reference and role alignment independent of realization, distance and word order; constrain a typed subset, not every substitute.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.4.104.htm

### E3-3972 / 2.1.42
E=LocativeNominal ∧ CrowDenotation(second) ∧ DisparagingComparison. No assertion that all synonyms are freely substitutable globally.
Meaning-based matching versus exact lexical matching; a compound can encode an implicit comparison relation.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.1.41.htm

### E3-3972 / 3.3.40
E=RootCi ∧ DirectlyReachable(object,context) ∧ ¬Theft; separate supplementary exception for uccaya. No physical distance threshold inferred.
Qualitative feasibility predicate and independent negation; wording may indicate a contextual property rather than literal physical action.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.3.40.htm

### E3-3972 / 4.2.33
Original=Agni∧Deity; supplement={Agni,Kali}×PrāgdivyatīyaMeaning. Distinguish sources even where eligibility overlaps.
Versioned authority-specific domain extension; original and supplementary authorization kept separately.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.2.33.htm

### E3-3972 / 5.1.129
E=Meaning∈{Bhāva,Karman} ∧ ((Living∧SpeciesDenoting)∨AgeDenoting∨QualifiedListMember); qualification of subhaga scoped to mantra; no universal precedence inferred.
Typed semantic union and evidence-versioned lexical sets with per-member conditions.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.1.129.htm

### E3-3972 / 6.1.209
If Vedic∧lexeme∈{juṣṭa,arpita}, local initial-accent modality={apply,omit}; otherwise no authorization by this rule. 6.1.210 narrows the mantra domain.
Register-sensitive override of a default accent, with subsequent lexical/domain narrowing.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.209.htm

### E3-3972 / 6.1.210
Tradition A: M∧x∈{juṣṭa,arpita}⇒{initial}; Tradition B: M∧x=juṣṭa⇒{initial}, arpita retains 6.1.209; Kaumudī: fixed attestation selects permitted outcome, no independent rule necessary. Do not union these analyses as one authority.
Authority-indexed inheritance and rule redundancy under fixed corpus attestation.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.210.htm

### E3-3972 / 6.1.211
E=base∈{yuṣmad,asmad}∧affix=ṅas; target=initial vowel of qualified formation. Preserve historical origin of substitutions.
Substitution provenance and accent inheritance are separate from the local override.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.211.htm

### E3-3972 / 6.1.212
B={yuṣmad,asmad}; C={ṅas,ṅe}; R211∪R212=B×C, |R|=4. Pairing is about local authorization, not a complete derivation.
Separate prescriptions avoid accidental one-to-one correspondence; explicit evidence for Cartesian eligibility.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.1.212.htm

### E3-3972 / 7.2.31
E=RootHvar∧Niṣṭhā∧Vedic⇒Substitute(hru); iṭ ban separately authorized, not a second effect of this rule without further proof.
Distinguish operative effects from already-satisfied conditions; textual redundancy reasoning reveals actual operation.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.2.31.htm

### E3-3972 / 8.3.107
E=Vedic∧ParticleSuñ∧QualifiedTrigger(previous word)∧ConnectedSpeech; only local ṣatva authorization modeled.
Homograph disambiguation by lexical category plus cross-word context; saṃhitā and padapāṭha remain distinct layers.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.3.107.htm

## E3-3976
- 1.4.106: E=Jest∧Cooccurs(manya); then person(other)=2, person(manya)=1, number(manya)=1.
- 2.1.43: E=Locative(x)∧YatEnding(y)∧Obligation(event); compound(x,y) locally allowed.
- 3.3.41: E=Root(ci)∧Sense∈{residence,pile/body of altar,body,heaping}; E→(Affix=ghañ, Initial=k).
- 4.2.34: R_deity={(b,a,q): (b,a,q)∈R_bhava ∧ Time(b) ∧ DeityMeaning}; preserve q, change semantic domain.
- 5.1.130: E=(EndsWith(hāyana)∨Member(yuvādi,witness))∧(Bhāva∨Karman). Supplementary Śrotriya branch separately keyed.
- 6.1.213: E=Affix(yat)∧Vowels(qualified formation)=2∧Base≠nau; E→InitialUdātta.
- 6.1.214: E=RootID∈specified5∧AffixID=ṇyat; E→InitialUdātta.
- 6.1.215: O_initial(veṇu ordinary)={0,1}; O_initial(veṇu comparison name)={1}; O_initial(indhāna)={0,1}, but alternative accent depends on affix history.
- 6.1.216: L={tyāga,rāga,hāsa,kuha,śvaṭha,kratha}; E=Member(L); select initial accent or derivation-specific default.
- 7.2.32: E=Vedic∧QualifiedFixedPlural; E→Block(substitution_7.2.31).
- 8.3.108: E=Vedic∧Root(san)∧NoN∧QualifiedTrigger; E→ṣatva. Rival analyses of excluded cases not collapsed.
Synthetic relation transfer assertion passed: 2 guarded mappings, not 4 Cartesian pairs; no linguistic tests.

## E3-3983
- 1.4.107: E=Asmad∧SameKāraka; E⇒person=uttama, independent of overt pronoun.
- 2.1.44: E=Loc(x)∧Sup(y)∧Name(Compound(x,y)); E⇒Compound; retention evaluated separately.
- 3.3.42: E=Root(ci)∧LivingGroup∧¬VerticalArrangement; E⇒{ghaÑ,initialK}.
- 4.2.35: E=Base∈{mahārāja,proṣṭhapada}∧DeityRelation; E⇒ṭhañ.
- 5.1.131: E=LastVowel∈ik∧EndsInIk∧Light(PrecedingSyllable)∧Sense∈{bhāva,karman}; E⇒aṇ.
- 6.1.217: E=RitEnding∧n≥3; target=n−2 (zero-based vowel index).
- 6.1.218: E=CaṅEnding∧n≥3; Allowed=Default∪{n−2}.
- 6.1.219: E=Matup∧Feminine∧Name∧PrevA; E⇒accent(PrevA).
- 6.1.220: E=Name∧Feminine∧EndsWith(View_r(x),avatī); target=last vowel.
- 6.1.221: E=Name∧Feminine∧EndsWith(īvatī); target=last vowel.
- 6.1.222: E=AñcAfter∧NDeleted∧¬Taddhita (supplementary); target=LastVowel(PreviousMember).
- 6.1.223: E=Compound; target=max(VowelPositions); specialized rules evaluated separately.
- 7.2.33: E=Vedic∧Hvṛ∧Niṣṭhā∧Soma; E⇒{Iṭ,Guṇa}.
- 8.3.109: E=Sah∧Preceding∈{pṛtanā,ṛta}; extension ṛti guarded by Saṃhitā per Kāśikā.
Three synthetic assertions passed; no linguistic evaluator tested.

# E3-3983-D733
- 1.4.108: Let A,Y be eligible first/second-person referents: person=uttama if A, else madhyama if Y, else prathama. Local ordinary joint-subject model only; 1.4.106 special context excluded.
- 2.1.45: E=Locative(x) ∧ ProperPart(x,DayOrNight) ∧ Kta(y) ∧ Related(x,y); E does not quantify the time division.
- 3.3.43: E=ReciprocalAction∧Bhāva∧Feminine; candidate ṇac; conflict resolved by lexical evidence under 3.3.113, not universal permission.
- 4.2.36: R={(Father,Brother,Vyat),(Mother,Brother,Ḍulac),(Father,Father,Ḍāmahac),(Mother,Father,Ḍāmahac)}; supplementary branches separately tagged.
- 5.1.132: E=UpadhaPhoneme(x)=y ∧ SyllableCount≥3 ∧ Guru(Syllable[n−2]) ∧ (Bhāva∨Karman).
- 6.2.1: If Bahuvrīhi and Accent(first)∈{udātta,svarita}, preserve position/type from first member; else local rule silent, default final accent available.
- 7.2.34: Partition 19 enumerated items by operation families 4+2+3+5+5; each family has its own guard. No free cross-product or assertion of 19 distinct derivations.
- 8.3.110: Block=OtherwiseRetroflexible∧(FollowedByR∨NamedRoot∨WitnessQualifiedGaṇa); preserve alternative domain inference as candidate.
Three synthetic assertions passed; no full linguistic tests.

## Continuation E3-3983-D741 — 2026-12-24
- 1.4.109: S(a,b)=Successive(a,b) ∧ MaxProximity(a,b); no word-boundary requirement; duration and gap distinct.
- 2.1.46: E=Tatra(x)∧LocativeFunction(x)∧Kta(y)∧Related(x,y); Compound branches only when E.
- 3.3.44: If E=Bhāva∧Abhividhi, authorize Inuṇ, reject local Ghañ alternative, allow Lyuṭ only by 3.3.113; not a blanket exclusivity operator.
- 4.2.37: Collective(b) fixes meaning; Affix(b)=qualified special rule or default Aṇ; open group membership is evidence-qualified.
- 5.1.133: (Dvandva(b)∨Manojñādi_w(b))∧(Bhāva∨Karman); class-level relation has four pairs, not two.
- 6.2.2: Tatpuruṣa∧OR(7 predicates) → PreserveAccent(first); refine avyaya branch by commentary supplement, not whole rule.
- 7.2.35: DefaultIṭ=Ardha(affix)∧InitialInVal(affix); effective authorization also evaluates applicable prohibitions/optionality.
- 8.3.111: Block=OtherwiseEligible∧(SātAffixS∨PadaInitialS); special Vedic authorization evaluated separately.
Three synthetic relation/Boolean checks passed; no complete linguistic proof.


# E3-3983-D749
- 1.1.1: V(x)=family(x)∈{ā,ai,au} ∧ durationQualified(x); origin(x) not a guard. — Designation is a property of qualified sounds, not their production history.
- 2.2.1: Eligible = partTerm∧partOf(p,w)∧singleSubstrate(w)∧samartha; outputs include permitted compound. — Relational eligibility needs typed part and whole operands, not only the genitive relation.
- 3.1.1: Pratyaya(e)=inScope(source(e))∧role(e)=affix; syntactic/semantic roles determine designation. — One scoped designation compresses repeated declarations; role filtering prevents false assignment.
- 4.1.1: BaseDomain(x)=Pratipadika(x)∨EndsIn(x,ṄīFamily∪ĀpFamily); subsequent rule guards still necessary. — Nested scope can select operand types without authorizing every operation.
- 5.2.1: E=Grain(b)∧GenitiveRelation(b,f)∧GrowthPlace(b,f)∧Field(f). — Conjunction of semantic type and event relation; disambiguate growth location from storage location.
- 6.3.1: AlukScope(r)=6.3.1≤r<6.3.24; UttaraScope(r)=6.3.1≤r<6.4.1; Retain=AlukScope∧SpecificLicense∧FollowingMember. — Multiple scope tokens launched together can expire independently; retention is a specific exception to loss.
- 7.3.1: E=base∈L5∧Taddhita∧markedAffix∧VṛddhiDue; substitute(targetVowel,ā); target may be resolved by 7.3.14. — Override a default value while preserving the operation trigger and selected structural target.
- 8.1.1: CopyDomain(x)∧License(r,x)→(x,x); for shared obligatory identity constraint choose variant once then copy, rather than independent choices. — Correlation of branches matters: duplicating a choice is not independent sampling twice.
Provisional local models only.

# E3-3983-D757 — provisional local abstractions

- 1.1.2: G(x)=family(x)∈{a,e,o} ∧ qualifiedDuration(x); origin irrelevant — Shared designation logic with 1.1.1 but independently scoped duration guard
- 2.2.2: E=neuterHalf(x)∧partOf(x,w)∧singleSubstrate(w); singleSubstrate ≠ atomic object — Separate semantic part/whole from ownership and plurality of constituents
- 3.1.2: default Position(a,b)=after(b); if explicit positional specification, evaluate it separately; scope-mode ∈{local,global} — Distinguish propagation semantics from operational result; keep competing traditional scope models
- 4.1.2: slot(c,n)=3c+n for c=0..6,n=0..2; inverse divmod; identity=(case,number,technical form) — Repeated spellings need distinct positional identity; abbreviation ranges operate on ordered inventory
- 5.2.2: if FieldGrowth(b,w) ∧ b∈{vrīhi,śāli}: ḍhak; else evaluate general domain — Override operation without altering inherited semantic relation
- 6.3.2: E=compoundLicensed∧firstMember∧ablative∧stokaDomain; if E then block(luk); not create compound — Inhibition depends on prior structural authorization; preserve number semantics before deleting/retaining endings
- 7.3.2: E=b∈{Kekaya,Mitrayu,Pralaya}∧Taddhita(a)∧marker(a)∈{ñ,ṇ,k}; replace qualified ya/yu segment with iya — Separate target span from lexical owner; semantic sense of technical terms can be context-specific
- 8.1.2: A(o)=localRepeatEvent(o.event)∧o.ordinal=2; identity(lexeme) shared, occurrence IDs distinct — Occurrence-level metadata even when lexical representation is identical; event provenance guards classification

No engine implementation or complete audit.

## E3-3983-D765

- 1.1.3: If namedOperation(r)∈{guṇa,vṛddhi} and explicitTargetNotSettled(r), constrain target to ik-family; otherwise respect specialized target prescription. — A metarule can complete an underspecified operand without overriding an explicitly specified one.
- 2.2.3: If ordinal∈{2,3,4,turya} and partOf and singleSubstrate, select one of two licensed compound analyses; turīya separately authorized in tradition. — Optionality can enable an otherwise inhibited alternative derivational analysis.
- 3.1.3: DefaultAccent(a)=FirstVowel(a) if Pratyaya(a) and no more specific accent instruction; unresolved if no eligible vowel. — Separate property default and target resolution from authority propagation.
- 4.1.3: ScopeFem(r) and FeminineMeaning(x) are guards; affix selection delegated to descendant rule; retain competing semantic analyses. — Selective inheritance and semantic scope are not the same as affix selection.
- 5.2.3: If FieldGrowth(b,w) and b∈{yava,yavaka,ṣaṣṭika}: choose yat instead of khañ. — Lexical dispatch overrides operation but preserves semantic guard.
- 6.3.3: If compoundLicensed∧firstMember∈{ojas,sahas,ambhas,tamas}∧case=3 then block(luk); supplementary branches independent. — Separate original closed lexical domain from later extensions and conflicting structural interpretations.
- 7.3.3: If EligibleVrddhi(r,x)∧PadaFinal(yv)∧QualifiedConstituent: block(r,x), insert map[y→ai,v→au] before yv. — Negative rule may define positive operation domain; correlated inhibit/insert and ordered dispatch.
- 8.1.3: If Amredita(o): suppress udātta within o; do not modify first occurrence by this rule. — A property update can be occurrence-specific and act on a complete expression rather than one phoneme.

No engine implementation or complete audit.

## Scope endpoint correction — E3-3983-D773
Prior D749 illustration assigned आनङृतो द्वन्द्वे to 6.3.24; SD lines 3021–3023 and GRETIL/TextGrid 5555–5559 place it at 6.3.25, after विभाषा स्वसृपत्योः 6.3.24. Preserve original historical report; scope endpoint correction by lemma, audit pending. Master 6.3.24=विभाषा स्वसृपत्योः; master 6.3.25=आनङ् ऋतो द्वंद्वे.

### E3-3983-D773 1.1.4
Block(a,o)=Ardhadhatuka(a) ∧ RootPartLossDueTo(a) ∧ StrengtheningDueTo(o,a).
Inhibition depends on shared causal identity, not mere history of deletion.

### E3-3983-D773 2.2.4
AllowedOrder={verb-first,accusative-first} for local qualified pair; semantic guards from 2.2.1 are not retained.
Structural reorder authorization can coexist with independent ordinary order.

### E3-3983-D773 3.1.4
Exception(x)=Sup(x) ∨ Pit(x); default accent if neither and no other exception.
Interpret the technical class rather than homographic member; overlapping reasons do not duplicate the assignment.

### E3-3983-D773 4.1.4
Eligible(x)=Feminine(x) ∧ (AjadiQualified(x) ∨ ShortAFinal(x)); resolve specialized competition separately.
Lexical and structural alternatives are independent; group entries can carry guards.

### E3-3983-D773 5.2.4
Local relation={tila,māṣa,umā,bhaṅgā,aṇu} × {yat,khañ} under FieldGrowth; cardinality 10, not 10 independently proven derivations.
List membership is not closed-world classification; optional exception preserves default branch.

### E3-3983-D773 6.3.4
BlockLuk=CompoundAuthorized ∧ Stem=manas ∧ Case=Instrumental ∧ NameUse.
Pragmatic naming can alter morphological retention without changing the base.

### E3-3983-D773 7.3.4
Local E=OtherwiseVṛddhi ∧ QualifiedYV ∧ (PadaFinal ∨ DvaradiQualified); map y→ai, v→au, only in local combined abstraction.
Inheritance can preserve a correlated operation while relaxing a specific guard.

### E3-3983-D773 8.1.4
Eligible=(IterativeAction ∧ (Ting ∨ IndeclinableKrt)) ∨ (DistributiveIntent ∧ Sup); output=(x,x).
Same duplication operation serves distinct semantic predicates; semantic cardinality does not fix copy count.

# E3-3983-D781 — 2026-12-25

Same continuous iteration, predecessor E3-3983-D773. Eight deeper local records; no complete audits.

- 1.1.5: Block(o,a)=IkTarget(o) AND Marker(a)∩{g,k,ṅ}≠∅ AND Cause(o,a), subject to separately licensed exceptions.
- 2.2.5: Eligible(t,x)=TimeExpression(t) AND Delimits(t,x) AND Samartha(t,x); allow distinct parse trees where independently licensed.
- 3.1.5: San(root,sense)=qualified lexical-sense relation, not RootInSet alone; marker inheritance requires licensed family.
- 4.1.5: Eligible(s)=Feminine(s) AND Final(s)∈{ṛ,n}; Family(ṅīp)=ṅī while surface after it-elision is ī.
- 5.2.5: Surface tree=[sarva,carman]; semantic scope=Whole(result) AND MadeWith(result,leather); Affix∈{kha,khañ}.
- 6.3.5: Retain(s)=Compound(s) AND Base1=manas AND Case1=instrumental AND Base2=ājñāyin.
- 7.3.5: If Kevala AND Qualified: derived ⇒ restrict existing 7.3.3; underived ⇒ license local operation; both yield same local operation pair.
- 8.1.5: If Pari AND ExclusionByPari AND NotCompound: multiplicity∈{1,2}; otherwise local repetition unavailable.


## E3-3983-D789 — Local mathematical abstractions

- 1.1.6: Block(o)=Eligible(o) AND TargetOwner(o)∈{dīdhī,vevī,iṭ}; separately record Vedic objection — Type-specific target restriction; a prohibition may have a vacuous branch for an impossible operation
- 2.2.6: Compound(Nañ,x) if Compatible(x); semantic domain C(x)∩¬P(x) only for local resemblance analysis — Negation can be context-restricted rather than complement of the entire universe
- 3.1.6: SanBranch(r) ⇒ AddSan(r) AND LengthenAbhyasaI(r) — Coupled updates share a branch choice; later rule can supply optionality
- 4.1.6: E(s)=Feminine(s) AND ExistsTerminalUgitCarrier(s) AND QualifiedRootPolicy(s) — A designation can be queried across multiple constituent types without conflating them
- 5.2.6: E(b,x)=b∈{yathāmukha,sammukha} AND ReflectionLocus(x); exceptional compound licensing separate — Lexical licensing may override structural eligibility without changing the general rule
- 6.3.6: Retain(s)=AtmanInstrumental(s) AND Compound(s) AND OrdinalAffixFinal(Right(s)) — A retention rule depends on independently licensed structure and typed right-member suffix
- 7.3.6: If Reciprocal AND PairEligible then cancel pair; VṛddhiAllowed=BaseEligible AND NOT OtherBlock — Cancellation of an inhibition restores eligibility, not unconditional execution
- 8.1.6: E(s,p)=Vedic(p) AND s∈{pra,sam,upa,ud} AND Completes(Duplicate(s),p) — A guard can be defined by a candidate operation’s resulting state
No complete derivation or execution audit.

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


### D805 1.1.8
A(x)=Oral(x) AND Nasal(x), local Kāśikā interpretation only.
Conjunction of distinct articulatory features; distinction between classification and transformation.


### D805 2.2.8
Eligible=Genitive AND Compatible AND NOT ApplicableBlock, with separate supplementary guards.
Negative rules can supply evidence of otherwise eligible domains, not unconditional proof of every derivation.


### D805 3.1.8
E=SupUnit(x) AND DesireObject(x,d) AND RelatedTo(x,Experiencer(d)); optional choice, except special guards.
Ownership/semantic-role binding and syntactic atomicity are separate constraints.


### D805 4.1.8
E=Feminine AND EndsIn(CompoundFinalPād); allowed local choice {ṅīp, noṅīp}.
Surface ending alone does not establish eligibility; use provenance.


### D805 5.2.8
E=CanReach(object, FootBoundary); full coverage is not required.
Modal capability predicate differs from realized contact and complete coverage.


### D805 6.3.8
E=Para AND Dative AND CompoundAuthorized AND GrammarianTechnicalName; E inhibits luk.
Shared domain, different lexical target; commentary heading cannot merge rule identities.


### D805 7.3.8
E=ŚvaInitial AND FollowingIñ; cancel paired exception; extensions separately guarded.
A restriction can reveal the domain of an earlier rule; distinguish causal from following-context relations.


### D805 8.1.8
E=SentenceInitial AND Vocative AND Attitude∈{envy,approval,anger,disparagement,threat}; target=2 if threat else 1 (local commentary).
Pragmatic features determine repetition and occurrence-specific prosodic selection.


## D813
- 1.2.1: E=(GaṅSubstituteOfIṅ OR KuṭādiMember) AND NOT(Ñit OR Ṇit); E ⇒ effective Ṅit
- 2.3.1: Eligible(r,e)=CaseRule(r,e) AND NOT AlreadyExpressed(r,e,qualified mechanism); agreement handled separately
- 3.4.1: Rel(q,p) ⇒ contextualTime(q) constrained by time(p); time(p) not rewritten by q. Separate lexical tense from contextual interpretation.
- 4.4.1: ScopeAnchor=4.4.76; default effective before successor authority 4.4.75, subject to exceptions.
- 5.3.1: Vibhakti(x)=Affix(x) AND 5.3.1 < source(x) < 5.3.27; inherited वा retained independently.
- 6.3.9: E=Compound AND Locative AND (HalFinal OR ShortAFinal) AND NameUse; E ⇒ Block(supLuk)
- 7.4.1: When both locally eligible: Reduplicate(ShortenUpadha(s)); not a universal precedence algorithm.
- 8.2.1: Default Visible(j,i)=NOT(Tripadi(j) AND j>i), with qualified exceptions; model is directional, not actual complete evaluator.

## E3-3983-D821
- 1.3.1: RootDesignation(x)=ListedRootIdentity(x) AND ActionDenotingUse(x); provisional ordinary model, not exhaustive for all later root-extension rules.
- 2.3.2: Eligible(x,e)=Karman(x,e) AND NOT Expressed(x,e); not NOT Exists(e2,Expressed(x,e2)).
- 3.4.2: For each person p and number n, SpecialEnding(p,n,pada)=hi or sva; if p=2nd AND n=plural, allow ordinary ta/dhvam alternative. Temporal semantics remains with contextual expression.
- 4.4.2: E=Instrument(x,e) AND EventSense(e)∈{play,dig,win,won} AND ConventionalUsage(x,e); no fixed tense or number predicate.
- 5.4.1: Let D_explicit and D_suffix yield equal strings. Historical visibility to 6.4.130 differs in cited analysis: Sthānivad(D_explicit)=false, Sthānivad(D_suffix)=true. Local relation only.
- 6.3.10: E=Eastern AND LevyName AND ConsonantInitial(R) AND HalOrShortAEnd(L) AND Locative(L). Local restriction, not a global ban on all other retention.
- 7.4.2: BlockH=CandidateH AND (AglopiHistory OR RootŚās OR R̥tMarker). Pure vowel vs mixed replacement distinguished in cause record.
- 8.4.1: Base(i,j)=SameQualifiedPada(i,j) AND x[i]∈{r,ṣ} AND x[j]=n AND j=i+1; 8.4.2 extends permitted interveners; ṛ path separately evidenced.

E3-3983-D829 — 1.3.2: It_1.3.2(x)=Upadesha(x) AND Ac(x) AND AttestedNasal(x). If nasal status is unrecorded, eligibility unresolved, not false or automatically true. — Separate technical-input domain, phonological property and evidence provenance; इत् designation and later deletion are distinct.

E3-3983-D829 — 2.3.3: Cases(x,e)={2,3} if Vedic(e) AND Root(e)=hu AND Karman(x,e) AND NotExpressed(x,e); otherwise no added authorization. — Case assignment versus case substitution have different derivational consequences; case is not semantic-role identity.

E3-3983-D829 — 3.4.3: If CoordinatedActions(E), authorize {ordinary, SpecialLot(E)}; ParticipantCoordination alone is insufficient. The ta/dhvam option is a nested choice. — Inherited compound terms may be decomposed selectively; nested optional branches should not be flattened.

E3-3983-D829 — 4.4.3: Default(x,m)=Instrument(x,m) AND Prepared(m) -> ṭhak; 4.4.4 special lexical/phonological guard applies only inside Prepared domain. — Textual rule segmentation can encode a semantic scope boundary for the next exception.

E3-3983-D829 — 5.4.2: Eligible=QualifiedBase AND (Penalty OR Giving). Prior 5.4.1 independently applies if Distributive; overlap does not require twice applying the same correlated transformation. — Extension of eligibility can reuse the same coupled operations without inheriting every old condition.

E3-3983-D829 — 6.3.11: CoreRetain=Locative AND Compound AND Left=madhya AND Right=guru; supplementary branch Left=anta separately sourced. — Distinguish literal lexical core from traditionally authorized extension; alternative justifications need not alter master text.

E3-3983-D829 — 7.4.3: If listed AND Ni AND Caṅ, branch {ShortenUpadha, KeepUpadha}; root-marker witness disagreement is not resolved by silently deleting markers. — Root identity and witness-specific marker claims must be kept independent; branching precedes dependent reduplication.

E3-3983-D829 — 8.2.2: Hidden_nloss(observer)=DefaultHidden_8.2.1 AND (SupVidhi OR AccentVidhi OR SamjnaVidhi OR (TukVidhi AND KrtContext)). Other kinds of deletion not generalized. — Visibility is typed by producer effect, observing rule category and applicability of the inherited default, not chronological index alone.


### E3-3983-D837 / 1.2.2
E=RootVij ∧ BeginsWithAugmentIt(affix); E ⇒ attributed_ṅit(affix).

Distinguish technical homographs and attach virtual properties to the composite operand.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.2.2.htm. Provisional, not audited.


### E3-3983-D837 / 2.3.4
E(x,p)=Nipāta(p)∧DirectRelation(x,p)∧Dependent(x); E ⇒ Accusative(x).

Use typed semantic edges rather than proximity to a trigger token.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.4.htm. Provisional, not audited.


### E3-3983-D837 / 3.4.4
E=SpecialLoṭ(x)∧Root(y)=Root(x); linear position of y not constrained here.

Bind lexical root identity independently of token order and adjacency.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.4.4.htm. Provisional, not audited.


### E3-3983-D837 / 4.4.4
E=PreparedWith(x,b)∧(Lexeme(b)=kulattha∨Upadhā(b)=k); E ⇒ aṇ instead of ṭhak.

Combine lexical singleton and structural predicate as alternate guards under same semantic scope.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.4.4.htm. Provisional, not audited.


### E3-3983-D837 / 5.3.2
Eligible(b)=Kim(b)∨(Sarvanāma(b)∧¬Dvyādi(b))∨(Bahu(b)∧NumberSense(b)).

Explicit inclusion survives group exclusion; lexical sense distinguishes homographic bases.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.3.2.htm. Provisional, not audited.


### E3-3983-D837 / 6.3.12
E=Locative∧BodyPart∧HalOrShortA∧¬HeadException∧Right≠Kāma; E_name=E∧Naming for Bālamanoramā.

Separate alternate inherited guard sets with source provenance.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.12.htm. Provisional, not audited.


### E3-3983-D837 / 7.4.4
E ⇒ joint(DeleteUpadhā,SetAbhyāsaĪ); RedupView may retain pre-deletion vowel under qualified authority.

Correlated transformations target distinct spans; reduplication may consume a historical view.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.4.4.htm. Provisional, not audited.


### E3-3983-D837 / 8.4.2
E=Trigger(r/ṣ)∧Target(n)∧QualifiedDomain∧∀z∈Between:Allowed(z); Allowed=qualified aṭ/ku/pu/āṅ/anusvāra; exceptions separate.

Scan an allowed intervening language, not a fixed distance; distinguish actual phonological realization from augment provenance.
Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.4.2.htm. Provisional, not audited.

## E3-3983-D845 — local provisional refinements

- 1.3.3: It(t,i)=Instruction(t) ∧ i=EstablishedEnd(t) ∧ Consonant(t[i]); apply exceptions separately. Bootstrap terminal ल् by its explicit mention, not circular class lookup. — Typed instructional boundaries and noncircular initialization.
- 2.3.5: E(x,e)=MeasureDomain(x) ∈ {time,path} ∧ WholeExtentRelation(x,e); E ⇒ Acc(x). WholeExtentRelation is a semantic predicate, not a sampled physical test. — Typed extent and quantification over a complete interval, not an isolated event.
- 3.4.5: For coordinated events E={e1,…,en}, choose g such that ∀e∈E Meaning(g) subsumes Meaning(e); do not assert unique g. — Semantic generalization over events independent of lexical identity or compression heuristic.
- 4.4.5: E(b,e)=Instrument(b,e) ∧ Cross(e); E ⇒ default ṭhak unless applicable exception. — New semantic guard reuses inherited affix authority; exceptions scoped locally.
- 5.4.3: E(b,s)=QualifiedGaṇaEntry(b,s) ∧ TypeBearer(s); E ⇒ kan as local exception to jātīyar. — Lexical-list entries may carry semantic predicates, not merely word membership.
- 6.3.13: If E holds, LocalAlukOptions={retain,elide} independent of prior default state; preserve origin of prior authorization. — Optionality over previously authorized and previously prohibited cases; derivational identity qualifies homographs.
- 7.4.5: E=RootSthā ∧ QualifiedNiC_Caṅ ∧ ¬YaṅLuk; E ⇒ Replace(upadhā,i). — Inflected reference can select a derivational family; inherited target resets.
- 8.2.3: Visible(mu,NaObserver)=true. Alternative A: after Na, Sannipāta blocks destructive lengthening; B: visibility persists for downstream lengthening observer in qualified context. Keep competing mechanisms separate. — Visibility exception can be phase-dependent; alternative proofs of same result need separate provenance.

No implementation or benchmark changes.


## E3-3983-D853 — local formal models

- 1.2.3: If E=Urṇu(root) ∧ IṭInitial(affix), local attribution alternatives={true,false}; existing marker facts preserved. When attributed, 1.1.5 inhibits relevant guṇa; subsequent 6.4.77 may apply. — Optional metadata assignment, not arbitrary optional surface transformation.
- 2.3.6: E=TimeOrPath ∧ WholeExtent(action) ∧ End(action) ∧ AttainedGoal(action); if E, instrumental; cessation alone insufficient. — Completion and successful outcome are independent predicates; model result-sensitive case selection.
- 3.4.6: If Vedic ∧ DhātuRelation, AllowedLakāra=OrdinaryAllowed ∪ {luṅ,laṅ,liṭ} subject to other constraints. — Expand admissible alternatives without erasing ordinary temporal rules.
- 4.4.6: If E=Base(gopuccha) ∧ InstrumentOfCrossing, select ṭhañ; accent(first) rather than accent(last) in the cited comparison. — Unaccented string equality does not imply prosodic or derivational equality.
- 5.3.3: If E, Replace(span=whole(idam), value=i), preserving technical ś marker metadata as applicable. FinalOnly would not generally equal Whole. — Technical marker determines replacement span and preserves distinction between whole and final substitution.
- 6.3.14: For attested context c, policy(c)∈{{retain},{elide},{retain,elide},OTHER}; OTHER requires separately typed evidence. Unattested context UNKNOWN, not free optionality. — Bahulam is a contextual multivalued policy, not uniform optionality.
- 7.4.6: E=RootGhrā ∧ NiC_Caṅ ∧ QualifiedFamily; local alternatives={Replace(upadhā,i),OrdinaryShorten(upadhā)}. — Optional exception replaces one branch of a default transformation, not independent arbitrary edits.
- 8.2.4: E=YaṇSubstitute(y,v) ∧ OriginAccent(v)∈{U,S} ∧ NextVowelAccent=A; set next=S. Model A allows narrow visibility for yaṇ-generated svarita; model B uses transparent consonants and udātta provenance. Do not grant general visibility to 8.4.66. — Prosodic provenance and rule-specific visibility must be retained after segment substitution.

No implementation or benchmark changes.

## E3-3983-D861 — local mathematical abstractions (not audited)
- 1.3.4: If FinalItCandidate(x) ∧ Vibhakti(x) ∧ last∈{t,th,d,dh,n,s,m} ∧ not Exceptional(x), inhibit designation. Separate designation from subsequent deletion. — A prohibition against classification is not a prohibition against all surface deletion; type labels can have qualified downstream effects.
- 2.3.7: Given distinct role instances r1,r2 and an interval I between them, domain(I)∈{time,distance} ⇒ AllowedCases(I)={5,7}. Same bearer(r1)=bearer(r2) does not imply r1=r2. — Semantic role instances are distinct from physical participant identity; two enumerations of equal size need not be zipped.
- 3.4.7: If Vedic(c) ∧ LiṅMeaning(c), local alternatives=ordinary eligible lakāras ∪ {Leṭ}; realize through separate downstream rules. — Semantic eligibility and morphological realization are separate; option expansion does not erase default choices.
- 4.4.7: E=(Base=Nau ∨ vowelCount(Base)=2) ∧ InstrumentOfCrossing. If E choose ṭhan; technicalMarkers(ṭhan) excludes apparent ṣ. Count prescription and prescribed affix independently. — Distinguish phonetic boundary effects from lexical technical markers; count rule statements and affix alternatives separately.
- 5.4.4: Given relevant parts P(x), affected A(e,x)⊂P(x), kta-ending base and intended incomplete affectedness ⇒ local kan eligibility. Mere incomplete observation is not proof of partial affectedness. — A relation can be tested for coverage of a structured operand; unknown extent differs from a proven proper subset.
- 6.3.15: E=left∈L ∧ locative ∧ right=Ja(derived from Jan); branch A adds Naming. If E retain sup. Do not treat two distinct authorizations as two separate retention edits. — A listed specialization can make a previous context-sensitive policy explicit; lexical derivation and inherited guard alternatives must be preserved.
- 7.4.7: For eligible c, allowed={ordinary ir/ar/ār branch as independently applicable, shortṛ branch}; if input shortṛ, shortṛ branch is identity on segment but inhibits competing operations. — Identity transformation can be operationally meaningful when it prevents a different authorized edit; duration is separate from vowel class.
- 8.4.3: Let trigger/target spans refer to a constituent tree. A: prior eligible across compound; constrain relevant cross-member targets by Naming ∧ not g. B: prior same-member eligible; add named cross-member targets satisfying not g. Do not equate intermediate authorization sets. — Hierarchy of constituent boundaries must be explicit; a restriction and an extension may agree on examples while differing in intermediate eligibility.

Implementation gate unchanged; no engine changes or benchmarks.

## E3-3983-D869
- 1.2.4: Eligible(a)=Sārvadhātuka(a) ∧ ¬Pit(a); assign attributed Ṅit(a). Do not infer property of whole from arbitrary merged part. — Property ownership must survive composition; negation operates on typed objects.
- 2.3.8: E(x,p)=Karmapravacanīya(p)∧DirectRelation(x,p); special route Case(x)=2, not a claim for every lexical anu. — Contextual designation and purpose-sensitive precedence outweigh bare lexical match.
- 3.1.9: Eligible(desire) → {kyac,kāmyac, ordinary expression where optional}; carry(3.1.10)={kyac}, not both. Distinguish marker status from literal consonant. — An operation may be eligible locally but excluded from inherited scope; explicit origin type matters.
- 4.4.8: E=InstrumentalRelation ∧ Sense(car)∈{movement,eating}; output affix Ṭhak unless more specific authorization. — Lexical polysemy must be represented as explicitly qualified semantic alternatives.
- 5.4.5: Model A: block eligible svārthika kan when HalfMeaningUpapada; Model B: partial meaning already realized → no semantic need for kan; no independent prohibition required. Preserve both. — A redundant restriction can diagnose a latent authorization in one traditional theory and be rejected in another.
- 6.3.16: E=Left∈{varṣa,kṣara,śara,vara}∧LocativeEnding∧Right=ja; branches={Retain,Delete}. — Textual witness can omit a lexical set supplied by commentary; preserve distinct text and reconstructed guard.
- 7.3.9: Let P=prior prohibition and A=alternative operation; qualified context makes P optional, so branch P holds vs P released. Maintain correlated vṛddhi/augmentation choice. — A word used as a lexical suffix condition is not a technical boundary; negation option is correlated with available operations.
- 8.2.5: Merge(a,b) & unordered accents={U,A} → accent(result)=U, subject to 8.2.6. Evaluate input accent as visible to merger, not final display. — A merged segment requires provenance of both source accents and observer-relative temporal state.
Implementation remains suspended.


### E3-3983-D877 1.3.5
ItSpan(x,[0,2)) if instructional root begins with one of three phoneme pairs; annotate span before deleting.
Multi-phoneme markers are typed spans, not independent per-character flags.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.3.5.htm


### E3-3983-D877 2.3.9
If KP(upa,excess) select comparison standard; if KP(adhi,ownership) permit either participant as locative in respective constructions.
Selection of either endpoint does not make the underlying directed semantic relation symmetric.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.9.htm


### E3-3983-D877 3.4.8
Vedic ∧ (Bargain ∨ Apprehension) ⇒ AllowedLocal={Leṭ}; otherwise 3.4.7 policy if eligible.
Semantic specialization can change choice cardinality without creating a new morphological operation.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.4.8.htm


### E3-3983-D877 4.4.9
Select affix ṣṭhal with marker set {ṣ,l}; downstream accent and feminine decisions are separate typed functions.
Multiple markers on the same affix can control orthogonal grammatical outputs.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.4.9.htm


### E3-3983-D877 5.3.4
Mapping {r→eta, th→it}; requires domain and actual affix onset, not an arbitrary contained letter.
A pair of equal-cardinality lists may form an ordered mapping when commentary explicitly establishes it; compare 2.3.7 where it does not.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.3.4.htm


### E3-3983-D877 6.3.17
TimeStem ∧ EndingOK ∧ Right∈{ActualGhaAffix,TimeWord,ActualTanaAffix} ⇒ {retain,delete}. Do not close affix predicates under suffix containment.
Operator arguments have distinct matching semantics: actual affix identity versus semantic lexical class.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.17.htm


### E3-3983-D877 7.4.8
Eligible ∧ Vedic ⇒ {ṛ}; Eligible ∧ nonVedic ⇒ previous 7.4.7 alternatives, subject to other rules.
Explicit mandatory rule can provide evidence for inherited optionality in predecessor; inference separate from execution.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.4.8.htm


### E3-3983-D877 8.4.4
Local scope VanaTarget ∧ NamedCompound; qualifying left list licenses retroflexion with appropriate shape; exclusions are local, 8.4.5+ independently authorize further forms.
Enumerated exceptions require operand-specific scope and preservation of relevant surface shape.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.4.4.htm


### E3-3983-D885 1.3.6
It(a,0) iff Instruction(a) ∧ Affix(a) ∧ a[0]=ṣ; marker annotation separate from surface deletion.
Marker eligibility is a typed positional predicate; downstream effects are not identical to designation.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.3.6.htm


### E3-3983-D885 2.3.10
Ablative(x,p) iff Rel(x,p) ∧ KPV(p) ∧ ((p∈{apa,pari} ∧ Exclusion(p)) ∨ (p=āṅ ∧ Boundary(p))).
Lexical equality and technical designation are insufficient without sense-specific eligibility.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.10.htm


### E3-3983-D885 3.1.10
Eligible(n,e) iff Sup(n) ∧ Comparator(n,e) ∧ ObjectOfConduct(n,e); supplement separately adds LocationOfConduct(n,e).
Semantic roles may be evaluated relative to an action introduced by an affix, rather than an already explicit verb.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.1.10.htm


### E3-3983-D885 4.4.10
Member(x,G) ∧ InstrumentOf(x,Carati) ⇒ Affix(ṣṭhan); conditional lexical rewrite pāda→pad linked to affix selection in separate evidence layer.
Lexical classes can carry conditional transformations, not just membership flags.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.4.10.htm


### E3-3983-D885 5.4.6
Inherit(kan,5.4.6)=true; Inherit(prohibition,5.4.6)=false; Eligible(x)=Lexeme(x,bṛhatī)∧Sense(x,covering).
Inheritance is component-specific, and accent metadata can distinguish scope continuation.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.4.6.htm


### E3-3983-D885 6.3.18
G=Locative(x)∧StemEnd(x)∧¬TimeMeaning(x)∧RightMember∈{śaya,vāsa,vāsin}; G⇒{Retain,Delete}.
Negation must bind to a typed operand predicate, not indiscriminately to the operation.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.18.htm


### E3-3983-D885 7.3.10
For r in [7.3.11,7.3.32), default Target(r)=RightMember; provenance Tag(effect,authority=7.3.10) available to 6.2.105; explicit target overrides preserved.
Scope identity is a semantic property of the operation, not merely a textual grouping.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.3.10.htm


### E3-3983-D885 8.2.6
If Merge(a,b)∧Accent(a)=U∧Accent(b)=A∧PadaInitial(b), AllowedAccent(c)={U,S}; otherwise this exception does not apply.
Merge retains ordered source accent and boundary information; result alternatives can be prosodic only.
Provisional; https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.2.6.htm


### E3-3983-D893 1.2.5
Kit(a)←Liṭ(a) ∧ ¬Pit(a) ∧ ¬FinalCluster(root).

Transfer only selected inherited predicates; inspect the terminal phoneme span, not every internal cluster.


### E3-3983-D893 2.3.11
Abl(x)←∃y [PratiRel(y) ∧ (Representative(y,x) ∨ ReturnFor(y,x))].

Typed relation composition permits indirect linkage only when explicitly licensed; do not generalize transitive case assignment.


### E3-3983-D893 3.1.11
Affix(x) independent of DeleteS(x); DeleteS requires FinalS and lexical policy P(x).

Represent asymmetric co-prescription and context-dependent operation guards; a shared written argument can have distinct semantic roles.


### E3-3983-D893 4.4.11
Allowed(śvagaṇa,carati)={ṭhañ,ṣṭhan}; derivation branches retain affix identity.

Affix alternatives can differ in vowel, accent and feminine realization; separate branch history.


### E3-3983-D893 5.3.5
Path A: ReplaceAll(etad,aś)→a. Path B: ReplaceAll(etad,an)→Nominal/PadaDesignation→DeleteN→a.

Identical surface outputs may have different intermediate states; causal prerequisites can resolve apparent priority cycles without universal asiddha.


### E3-3983-D893 6.3.19
BlockRetain iff Locative(left) ∧ (EndsInAffix(right,in) ∨ Siddha(right) ∨ QualifiedBandh(right)).

Contextual impossibility can force structural containment reading; lexical homographs must retain derivational identity.


### E3-3983-D893 7.4.9
DirectLiṭ(root=r*)→Substitute(digi) ∧ Block(Redup); vowel-conditioned yaṇ remains independently eligible.

An exclusion can target one trigger class of operations while retaining another; root sense and affix adjacency are essential.


### E3-3983-D893 8.2.7
DeleteN(x) iff Nominal(x) ∧ Pada(x) ∧ Last(x)=n ∧ ¬Exception(x); visibility governed separately.

Deletion must respect grammatical boundary and typed visibility; eligibility may depend on earlier designation.

## E3-3983-D901 — provisional models, not implementation
- 1.3.7: It(a,0) if Instruction(a) and Affix(a) and first(a) in {c,ch,j,jh,ñ,ṭ,ṭh,ḍ,ḍh,ṇ} and not licensed_exception(a). — Class-based initial classification with explicit exception registry; surface substitute and designation differ.
- 2.3.12: E=Unexpressed(x) ∧ Object(e,x) ∧ MotionSense(e) ∧ Bodily(e) ∧ ¬(Road(x) ∧ Traversed(e,x)); E → cases {2,4}. Outside E no inference of universal case. — Role/state-dependent semantic eligibility; same road can be a traversed route or destination.
- 3.4.9: A={se,sen,ase,asen,kse,kasen,adhyai,adhyain,kadhyai,kadhyain,śadhyai,śadhyain,tavai,taveṅ,taven}; Eligible(domain,meaning) restricts candidates; realization and accent separate. — Enumerate suffix identity independently of surface string and semantic default; do not collapse accent-distinct affixes.
- 4.4.12: Group policy Expand(धनुर्दण्ड)={joint, धनुस्, दण्ड}; E=LicensedMember(x) ∧ LivelihoodBy(y,x); E→Ṭhak. — Group entries can carry structured expansion rules; membership is not just string equality.
- 5.4.7: E=(x in L4) ∨ RightMember(x)=adhi; E→ local obligatory kha according to Kāśikā. — Mixed lexical enumeration and structural predicate; later marked optionality may diagnose earlier mandatory policy.
- 6.3.20: E=Bhāṣā ∧ RightMember(stha) ∧ Locative; E→ inhibit Retain[source=6.3.14] under Bālamanoramā; other sources not automatically blocked. — Inhibit a specific authorization source rather than all identical operations.
- 7.3.11: E=PartOf(meaning(left),meaning(right)) ∧ Season(right) ∧ QualifiedTaddhita; target=FirstVowel(right), else ordinary rules remain separate. — Part-whole semantics selects a structural transformation target; identical components can yield distinct analyses.
- 8.4.5: E=PreviousMember∈L10 ∧ Target=vana; local result ṇ for Name∈{0,1}; mechanism conditional on prior theory. — Same local result can arise by new authorization, redundant authorization or overriding optional policy.


## D909 — local provisional models

- 1.2.6: Liṭ(a) ∧ root∈{indh,bhū} → KitLike(a), in Kāśikā model; alternative models recorded. — Explicit exceptions may remove different eligibility guards; preserve attribution separately from phonetic effects.
- 2.3.13: Base: Sampradāna(e,x) ∧ Unexpressed(e,x) → Case4(x). Supplementary predicates stored independently; same event can admit different construals. — Case realization is a function of semantic-role and expression state, not just physical identity.
- 3.1.12: E=Member(Bhṛśādi,x) ∧ ChangeOfState ∧ ¬Cvi(x). E→Kyaṅ; E∧FinalHal→DeleteFinal. — A negative qualifier can indicate a shared semantic domain while excluding an alternative realization; independent operations and typed inheritance.
- 4.4.13: L={vasna,kraya,vikraya,kraya-vikraya}; InstrumentalSupport(x) ∧ Livelihood(x) ∧ x∈L → Ṭhan. — Structured enumeration may be expanded by an explicit interpretive authority, not by blind splitting of all compounds.
- 5.3.6: E=Base(sarva) ∧ Prāgdiśīya(a) ∧ initial(a)=d. E→{sa,sarva}. — Surface equality cannot establish eligibility; matching uses affix class and initial element jointly.
- 6.3.21: GenitiveEnding(x) ∧ Compound(x,y) ∧ AbuseIntent → Retain(x); separate typed supplementary predicates. — Pragmatic intent can alter morphology; cannot infer it solely from lexical possession semantics.
- 7.3.12: Left∈{su,sarva,ardha} ∧ CountryDenoting(R) ∧ QualifiedTaddhita(a) → Vrddhi(firstVowel(R)). — Semantic category plus constituent coordinates; negative evidence in later text can diagnose intended class.
- 8.2.8: E=Eligible8.2.7 ∧ (ṄiContext∨SambuddhiContext) → BlockDeleteN; compound/ neuter extension modeled separately. — A deleted marker may leave context evidence, but its grammatical effect is observer- and operation-specific; avoid universal history visibility.
No engine implementation or execution tests.


## E3-3983-D917 — mathematical research (provisional)

- 1.3.8: E=Upadeśa(a) ∧ Affix(a) ∧ ¬Taddhita(a) ∧ Initial(a)∈{l,ś,k,kh,g,gh,ṅ}; E→It(initial). Type-restricted positional marker assignment. A negative type guard does not globally forbid classification by other rules.
- 2.3.14: E=Purpose(e,p) ∧ Qualified3.3.10(p) ∧ Implicit(p) ∧ Object(p,x) ∧ Anabhihita(x) → Case4(x). Represent semantically present but unspoken predicate, and bind case to its role; absence of a word is not absence of meaning.
- 3.4.10: E=Vedic ∧ Tumartha; E→Authorize({pra+yā→prayai,ruh→rohiṣyai,nañ+vyath→avyathiṣyai}) locally. Enumerated nipātana is a constrained authorization, not a productive unrestricted suffix rule.
- 4.4.14: E=Base(āyudha) ∧ InstrumentalLivelihood → AllowedAffixes={cha,ṭhan}. A conjunction imports an operation from an earlier rule, rather than requiring both affixes on one base.
- 5.4.8: E=EndsAñc(x) ∧ ¬(DirectionUse(x)∧FeminineUse(x)); E→OptionalKha. Negation over a conjunction differs from conjunction of two negations; preserve joint semantic and gender guard.
- 6.4.1: Scope(r)=6.4.1≤r≤7.4.97; InterpretAṅgaRelation(r,local operands); no direct rewrite. An adhikāra is a scoped parameter with locally resolved grammatical relation, not an operation or universal inherited predicate bundle.
- 7.4.10: E=Liṭ∧Aṅga∧FinalṚ∧InitialCluster; E→Guṇa unless independently applicable Vṛddhi priority; supplementary cluster-upadhā model separate. Exception to inhibition and competing strengthening priority are independent relations; structural matching may depend on ordering of prefix and augment.
- 8.4.6: E=Botanical(x)∧Trigger(x)∧Target(vana,n)∧Domain(model); supplementary Restrict=VowelNuclei(x)∈{2,3}∧¬Excluded(x); E∧Restrict→{n,ṇ}. Observer-relative visibility may alter whether a later optional rule can override earlier restriction; preserve competing models and supplementary predicates.


## D925 — provisional local abstractions
- 1.2.7: E=RootID∈G7 ∧ Affix=ktvā; E→KitBehavior; conflict with 1.2.18 and 1.2.26 localized — An earlier exception can constrain a later default; restriction has a comparison class, not global complement.
- 2.3.15: E=Nominal(x)∧AffixPurpose(x)∧AffixDenotesAction(x); E→Case4; relation to anabhihita requires qualified commentary account — Same purpose meaning can be expressed by different semantic types; case assignment tests the affix meaning, not merely sentence intent.
- 3.1.13: Model K: Eligible=Change∧¬Cvi∧(QualifiedOpenGroup(x)∨EndsWithḌāc(x)); Model M: base lohita or ḍāc in vārttika, other listed items reallocated. Do not collapse models. — A transmitted lexical group and its operative membership may differ; open membership is evidence-based, not unrestricted.
- 4.4.15: E=QualifiedGroup(x)∧Instrument(e,x)∧Convey(e); E→Ṭhak — Sense disambiguation and lexical membership are separate gates; preserve edition-specific group sets.
- 5.4.9: E=EndsWithLexeme(x, jāti)∧DenotesBearer(x,C); E→Cha — Type versus instance distinction is a grammatical semantic constraint, not a judgment about people or categories.
- 6.3.22: E=Genitive(x)∧RightMember(y,putra)∧AbuseIntent; E→{Retain,Delete}; otherwise no local authorization — Specialization changes mandatory retention to optional without removing semantic guard.
- 7.3.13: E=DirectionalSense(L)∧Country(R)∧¬Madra(R)∧QualifiedAffix; E→Vṛddhi(firstVowel(R)) — Semantic sense controls rewrite coordinates and selective forward inheritance.
- 8.2.9: E=Matup∧(Final(base)∈{m,a,ā}∨Penult(base)∈{m,a,ā})∧¬Yavādi(base) using observer-visible state; E→m→v — Open exception membership from independent attestations cannot be defined circularly by the engine’s own failure; visible derived features differ by observer.


## D933 local research (provisional)
- 1.3.9: ItSpan(s) => realize(s)=ε; retain evidence of marker classification for applicable downstream rules; not a claim of universal visibility. Deletion unit is the designated span, not necessarily one phoneme. Metalanguage marker use differs from object-language deletion.
- 2.3.16: QualifiedRelation(x,trigger,sense) AND no stronger kāraka conflict => Case4(x). Lexical case triggers need semantic sense and typed precedence.
- 3.4.11: Vedic ∧ purpose ∧ qualified root -> designated exceptional form; vikhye has alternative root analyses. A surface exceptional form may have more than one traditional underlying derivation.
- 4.4.16: Member(x,G131) ∧ Instrument(x,carry) -> ṣṭhan; preserve alternative internal compound forms. Group entry can encode distinct internally derived forms; group membership does not replace compound derivation.
- 5.3.7: Eligible(base,ablative) -> append tasil; Vibhakti(tasil) via 5.3.1 does not imply SupSubstitute(tasil). Affix designation and substitute provenance must remain separate; same semantic case does not entail same operational inheritance.
- 6.4.2: E=Sampr(v)∧Final(v,a)∧Prev(c,v)∧Hal(c)∧PartOf(c,a); E→Lengthen(v); aṇ guard disputed. A single inherited parameter can bind two positions; positional adjacency must be scoped to constituent ownership.
- 7.4.11: Liṭ ∧ (Root=ṛcch ∨ Root=ṛ ∨ FinalLongṝ) -> Guṇa; qualified Vṛddhi wins. Different failures of default eligibility (absence versus prohibition) can be repaired by one local prescription.
- 8.2.10: Matup ∧ Final(VisibleState(observer=8.2.10,base))∈Jhay -> m→v. Phoneme-class matching must read observer-relative state, not final output; classification affects boundary operations.


E3-3983-D941 1.2.8: E=QualifiedRoot(r) ∧ Affix∈{san,ktvā}; E→Kit; marginal effect depends on prior authorization state

Same predicate assignment may have three distinct causal roles: mandatory specialization, restoration, or new authorization. (provisional)


E3-3983-D941 2.2.9: G6(x,y) ∧ Member(y,G) → PermitTatpuruṣa; supplementary QualIndependent(y) separately sourced

Restoration targets a prior prohibition; independent quality noun vs attributive predicate must be distinguished. (provisional)


E3-3983-D941 3.1.14: E=Base(kaṣṭa) ∧ DativeSupport ∧ KramaṇaSense=Anārjava → Authorize(kyaṅ)

Accent-marked inheritance can skip a nearer affix; sense and support case jointly select operation. (provisional)


E3-3983-D941 4.3.1: B={yuṣmad,asmad}; A={khañ,cha,aṇ}; local authorization relation B×A subject to downstream conditions

Alternative selection is a relation, not automatically a positional zip; different authorities can license same branch. (provisional)


E3-3983-D941 5.4.10: EndsWith(sthāna) ∧ IntendedSense=SamePosition → Optional(cha)

Identical suffix-bearing string may need semantic disambiguation; metalinguistic iti marks interpretation, not a literal token in input. (provisional)


E3-3983-D941 6.3.23: E=RFinal(L)∧Genitive(L)∧RelType(L)∈{vidyā,yoni}∧RelType(R)∈{vidyā,yoni}; separate SameType guard candidate

A relation predicate can constrain both constituents; alternative same-type policy must remain separate. (provisional)


E3-3983-D941 7.3.14: E=East∧Direction(L)∧EligibleTaddhita∧(VillageName(Compound)∨CityName(R)); Target=FirstVowel(R) in unfused structural representation subject to fusion doctrine

Semantic denotation can span whole compound or right constituent while target coordinate remains structural. (provisional)


E3-3983-D941 8.4.7: E=Compound(L,R)∧Final(L)=short_a∧TriggerIn(L)∧R=ahna→n→ṇ

Operand identity and two boundary checks constrain a rewrite; alternative authorization vs restriction interpretations retained. (provisional)

## E3-3983-D949
- 1.3.10: If LicensedZip(L,R) and |L|=|R|, relation={(L_i,R_i)}; else do not infer zip.. Equal cardinality is necessary in the local model but does not establish positional correspondence by itself.
- 2.3.17: Base E=ManDivadi∧Object∧Contempt∧NonAnimate; supplementary E′ uses independently evidenced lexical exceptions and intensified contempt.. Do not collapse a default guard into a universal condition when a separate traditional exception policy changes its domain.
- 3.1.15: R={(romantha, varti),(tapas, cara)}; require appropriate sense; affix selection and voice separately authorized.. Distributive predication and semantic typing can constrain an ordered relation without changing its arity.
- 4.3.2: f(yusmad)=yuṣmāka; f(asmad)=asmāka; domain suffix∈{khaÑ,aṆ}.. Different axes of one rule may obey distinct correspondence policies.
- 5.2.9: R={(anupada,baddhā),(sarvānna,bhakṣayati),(ayānaya,neya)}; if (b,s)∈R and semantic subtype matches then kha.. Ordered pairing does not eliminate fine-grained semantic qualification within each branch.
- 6.4.3: Nuṭ(ām) ≺ Lengthen(aṅga); E=Suffix=nām ∧ FinalVowel ∧ ¬Exception.. A later-numbered operation may establish an eligibility condition for an earlier-numbered rule; premature mutation can invalidate prerequisites.
- 7.4.12: Authorized branches={Shorten(ॠ),Guṇa(ॠ)}; no unrestricted default branch.. Optionality can select between two explicit operations; absence of one is not identity transformation.
- 8.2.11: E=Matup∧NamingContext; E→m↦v, subject to specific exceptions.. Semantic naming authorization is independent of the phonological authorizations of the preceding rules.

## E3-3983-D957 — local provisional abstractions

- 1.1.9: S(x,y)=Place_oral(x)=Place_oral(y) AND Effort_internal(x)=Effort_internal(y), subject to 1.1.10 and separately licensed ṛ/ḷ; use stage-sensitive features. Not a claim of universal equivalence without reconciliation. — Separate oral place, internal effort, external features and procedural stage; partial feature overlap is insufficient.
- 2.3.18: E=Unexpressed(x) AND (Agent(e,x) OR Instrument(e,x)); e may be explicitly or implicitly present under justified interpretation. Supplement separate. — Semantic role, overt predicate and inferable predicate are distinct.
- 3.4.12: E=Vedic AND Gov(śak) AND Tumartha; options={ṇamul,kamul}; surface suffix am, distinct features. Root-specific productivity not inferred. — Affix identity and phonological/accents effects survive equal segmental realization.
- 4.4.17: If base ∈{vivadha,vīvadha} and ConveyBy then choose ṣṭhan or ṭhak; alternative textual authorities separately tracked. — Same operational domain can arise via original expanded rule or original short rule plus supplement; do not merge attribution.
- 5.3.8: TasiAuthorized→Tasi; if eligible base then Tasi→Tasil; Segment(Tasi)=Segment(Tasil), grammatical type differs. — A surface-preserving mutation can change downstream authorization and prosody.
- 6.3.24: For maternal/paternal sister: {(luk,ṣ),(aluk,ṣ),(aluk,s)}; not Cartesian product of independent binary options. — A branch changes the eligibility and cardinality of downstream branches.
- 7.3.15: E=QualifiedTaddhita AND (RightNumeral OR (LeftNumeral AND Right=saṃvatsara)); target=FirstVowel(R). Numeric meaning may separately be typed as Time. — A semantic quantity category can be narrowed by textual redundancy evidence; numeric surface and time denotation differ.
- 8.2.12: NamedForm∈six-item table; derivation is relation from lexical analysis to surface, not necessarily unique; alternative n-retention vs nuṭ paths. — Exception table must preserve derivational provenance and distinguish redundant listing from exceptional operation.


## E3-3983-D965

- 1.3.11: Scope(term,r) must be evidenced separately from Marked(term); neither last-write-wins nor unlimited carry is valid. — Scope activation, endpoint and local reuse are distinct; nonadjacent inheritance needs explicit evidence.
- 2.2.10: Genitive(x) AND SelectFromGroup(x,y,k) => inhibit Compound_2.2.8; supplementary restriction has independent authority. — Case form does not determine the semantic relation or compounding permission.
- 3.1.16: Base∈{bāṣpa,ūṣman} AND ObjectOfEmission => Kyaṅ; phena license separately sourced. — Semantic argument role and lexical set both constrain nominal verbalization.
- 4.3.3: ReferentCount(base)=1 AND Affix∈{khañ,aṇ} => positional substitution; alternative model uses specifically licensed historical singular. — Semantic number of possessor differs from number of derivative; historical suffix and semantic feature may be rival explanations.
- 5.4.11: GhDerived(base,type) AND DegreeTarget∈{action,quality} AND NOT AttributedToSubstance => Āmu. — Degree operator needs a typed semantic target, not just comparative morphology.
- 6.4.4: Under meaningfulness assumption: r-first => no eligible lengthening; explicit inhibition supplies evidence for nuṭ-first in local competition. — A prohibition may reveal a prerequisite state and precedence, not just block an operation.
- 7.4.13: KaFamily(affix) AND Vowel∈SavarnaClosure(a,i,u) AND NOT KapException => Shorten. — Repeated endpoint marker resolution and affix identity need independent textual evidence.
- 8.4.8: CargoRole(left,vehicle) AND Trigger(left) AND Right=vāhana => n→ṇ; already loaded not necessary. — Intended relation can be sufficient independently of physical state or tense.

Provisional, not implementation specifications.


## E3-3983-D973 provisional findings
- 1.2.9: A designation removes a conflict without replacing a competing transformation; inherited terms can terminate independently.
- 2.3.19: Represent semantic participation separately from grammatical prominence and agreement.
- 3.4.13: Distinguish context-specific suffix authorization from root-specific attestation.
- 4.4.18: Polysemous lexical entries may converge on one affix and one surface without collapsing their meanings.
- 5.2.10: Nipātana scope must be attached to its construction, not globally to a string.
- 6.4.5: Distinguish permission from attested corpus variation and recension constraints.
- 7.3.16: Semantic guards must identify their attachment level, not globally match sentence meaning.
- 8.1.9: Property-selective inheritance rather than wholesale type identity; preserve authorization provenance.

## E3-3983-D981 — Local textual research (not implementation)
- 1.3.12: A(r)=AnudāttaIt(r) ∨ Ṅit(r); A(r) ⇒ Eligible(Ātmanepada,r) in finite domain; no blanket ban on nonfinite suffixes.. A lexical instruction marker may restrict a single operation family without constraining the entire root.
- 2.3.20: Part(p,b) ∧ Altered(p) ∧ Indicates(p,AlteredBearer(b)) ⇒ Case3(p); not merely Altered(p).. Typed part–whole relation and direction of semantic predication are independent of token identity.
- 3.1.17: N∈{śabda,vaira,kalaha,abhra,kaṇva,megha} ∧ Make(e,N) ∧ Object(N,e) ⇒ Permit(Kyaṅ,N); supplementary list separately typed.. Lexical exception to a generic construction; semantic reading of a technical-looking word must be contextual.
- 4.3.4: Base=ardha ∧ Śaiṣika ⇒ Yat; PrefixArdha ⇒ Ṭhañ under supplementary 5449; DirectionPrefix ⇒ {Yat,Ṭhañ} under local discussion.. Base identity and structural prefix context can change default affix selection, preserving authority provenance.
- 5.3.9: (Lex=pari ∧ Sense=all_sides) ∨ (Lex=abhi ∧ Sense=both_sides) ⇒ Permit(Tasil); lexical form alone insufficient.. Scope extension can replace an operand domain while retaining the operation; semantic restrictions can have competing justifications.
- 6.3.25: Eligible=(Dvandva∧QualifiedṚPair)∨(Dvandva∧LeftEndsṚ∧Right=putra); replace terminal ṛ with ān; AtProposal(ā+non-aṇ segment) blocks r-addition; n deletion later.. Transient structural material can prevent an operation even when subsequently erased; evaluate at the specified stage.
- 7.3.17: Number(L)∧Measure(R)∧QualifiedTaddhita∧¬NameDomain∧R≠śāṇa ⇒ Vṛddhi(FirstVowel(R)); alternate witness adds R≠kulija.. A named exclusion supplies evidence about the breadth of a superclass; variant text alters precise domain.
- 8.2.13: Udaka(x)∧Matup∧(NameIntent∨DepositSense) ⇒ ExceptionalUdan; WaterPresent alone insufficient.. World-state truth is distinct from the intended semantic construal used to authorize a derivation.

## E3-3983-D989 — 1.1.10
S(x,y)=S₀(x,y)∧¬CrossInstructionalClass(x,y); distinguish base class from expanded class.
Prevent circular class expansion; exclusion must be evaluated against an explicitly justified class domain.

## E3-3983-D989 — 2.2.11
Block(route=genitive, operands∈D); other route may remain eligible.
Prohibit a derivational route rather than the entire surface construction; preserve marker identity and ordering consequences.

## E3-3983-D989 — 3.4.14
Vedic∧Role∈{Bhāva,Karman}⇒Authorize({tavai,ken,kenya,tvan}); root distribution not universally established.
Same affix can be licensed by distinct semantic scopes; separate authorization from realized form.

## E3-3983-D989 — 4.4.19
Member(x,G_w)∧InstrumentOfResult(x,y)⇒Ṭhak(x); w identifies witness.
Lexical list provenance and semantic relationship independently constrain rule eligibility.

## E3-3983-D989 — 5.4.12
A_Vedic=A_inherited∪{amu}; Avyaya consequence via Svarādi; no attestation inference from permission.
Add an alternative without replacing inherited authority; distinguish morphological authorization from textual occurrence.

## E3-3983-D989 — 6.4.6
Model A: nṛ∧nām⇒{ṛ,ṝ}; Model B: nṛ∧nām∧Vedic⇒{ṛ,ṝ}. Outside B default length per 6.4.3.
Competing scope interpretations must be retained; redundancy arguments depend on the assumed scope of another rule.

## E3-3983-D989 — 7.4.14
Block(7.4.13|Kap); ¬Eligible(1.2.48|compound not feminine-affix-final).
Explicit cancellation of one rule and failure of prerequisites of another are different causes of nonexecution.

## E3-3983-D989 — 8.4.9
Trigger(L)∧Right=pāna∧(RegionDenotation∨RegionByMetonymy)⇒n→ṇ.
Semantic reference can be inherited through metonymic relation, not just literal named entity.


## E3-3983-D997
- 1.2.10: E = RootMatches(Ik Hal+) ∧ San ∧ InitialVisibleAffix∈Jhal; E⇒Kit(San). Pattern is a local abstraction of the class analysis, not a proof for all clusters. — Class-level adjacency is not token-level adjacency; an explicit counterexample can falsify alternative structural patterns.
- 2.3.21: SignOf(s, AcquiredType(b,t)) ∧ ¬AlreadyExpressed(s,relation) ⇒ Case3(s). — Semantic relation must target a bearer in a particular state, with independent check for prior expression.
- 3.1.18: Member_w(x,Sukhādi) ∧ Experience(e,a,x) ∧ Bearer(x)=a ⇒ Permit(kyaṅ). — Semantic argument co-reference cannot be replaced by participation or causal connection.
- 4.3.5: Prefix∈{para,avara,adhama,uttama} ∧ Tail=ardha ⇒ Yat; local competition with Ṭhañ resolved in favor of this authority. — Explicit structural context can encode precedence even against a later overlapping rule.
- 5.2.11: Base∈{avārapāra,atyanta,anukāma} ∧ ProspectiveGoing ∧ AccusativeCompatible ⇒ Kha; extension set separately sourced. — Explicit morphology may signal a wider construction domain; keep canonical and supplementary operand sets separate.
- 6.3.26: E = Dvandva(x,y) ∧ Deity(x)∧Deity(y)∧EstablishedPair(x,y)∧¬VāyuInEither(x,y); E⇒Ānaṅ(first). — A relation over pairs cannot be reconstructed by merely testing independent lexical category membership.
- 7.3.18: StarNameOrTraditionalSynonym(x) ∧ BirthIn(x) ∧ QualifiedTaddhita(a) ⇒ Vṛddhi(FirstVowel(RightMember(x))). — Semantic relation selects rewrite coordinate; lexical synonym authorization needs explicit evidence.
- 8.2.14: Matup(rājan) ∧ GoodKingRelation(king,land) ⇒ SurfaceStem(rājanvat), with Provenance∈{retain n, augment n}; no selection asserted. — Denotation is not eligibility predicate; identical output can arise through different histories.


## E3-3983-D1005 — local provisional models

- 1.3.13: LaMeaning∈{Bhāva,Karman} ⇒ PadaFamily=Ā; karmakartṛ evaluated via 3.1.87 separately — Semantic voice and lexical pada class are not identical; restrict operation family rather than semantic domain

- 2.3.22: Finite∧SamJñā∧UnexpressedObject ⇒ {case2,case3}; recollection branch disputed; Kṛt ⇒ case6 subject to 2.3.65 — Case selection must preserve lexical identity, semantic subtype and construction scope

- 3.4.15: Vedic∧Kṛtya∧Root=Cakṣ∧Prefix=Ava ⇒ Eś; Śit(Eś)⇒Sārvadhātuka; ¬ĀrdhadhātukaCondition(2.4.54) — A marker changes downstream eligibility, even for an exceptional surface form

- 4.4.20: KtriDerived(b)∧CompletedBy(x,b)⇒Mandatory(Map(b)); scope of bare-base restriction recorded separately — Mandatory selection and standalone admissibility are different constraints; distinguish lexical number and affix identity

- 5.4.13: BaseIdentity=Anugādin∧Svārtha⇒Ṭhak; nitya status per later commentary, not literal sūtra — Input base may be derivationally necessary without independent surface usage

- 6.4.7: VisibleBeforeTripādī(Aṅga)=u V n ∧ Following=नाम् ⇒ V→Long(V); subsequent n deletion 8.2.7 — Observer-visible terminal structure and eventual surface structure differ; target can be penultimate

- 7.4.15: Kap∧ĀpFinal⇒{Short,KeepLong}; ¬Kap evaluated separately under 5.4.154 and applicable rules — Nested optionality: one choice conditions a later choice, not independent Boolean toggles

- 8.1.10: SpeakerDistress(s,u)∧ExpressesThroughRepetition(u)⇒ Repeat(u) + QualifiedBehavior(Bahuvrīhi) — Pragmatic speaker state is a distinct grammatical input; one authority can trigger two operations


## E3-3983-D1013 — provisional local abstractions

- 1.1.11: P(x)=DualEndingQualified(x) ∧ Final(x)∈{ī,ū,e}; not merely historical Dual(x). Preserve at qualifying boundary under 6.1.125. Pluta and exceptional particle parsing separately scoped. — Designation requires a qualified realized boundary and morphological provenance; one-element interval can count as initial and final.

- 2.2.12: Block(GenitiveCompound) iff KtaAuthority=3.2.188 ∧ GenitiveRelation; no global ban on kta. — An explicit semantic example may index a separate authority-defined class, not only literal lexical meaning.

- 3.1.19: R={(namas,worship),(varivas,service),(citra,wonder)}; if (base,sense)∈R then license kyac. Internal substring is not necessarily an independent case governor. — Lexical tokenhood and semantic case authority must be separate; two justifications can coexist.

- 4.3.6: If Direction(L) ∧ R=ardha ∧ Śaiṣika then {ṭhañ,yat}, except specific authority 4.3.5. — A term can specify a semantic class of a constituent rather than its literal spelling.

- 5.3.10: LocativeDomain(x) ∧ EligibleLexeme5.3.2(x) ⇒ Affix(tral); SubstituteForSup(tral)=false in this interpretation. — Case-domain meaning is distinct from replacement provenance.

- 6.3.27: If L=agni ∧ R∈{soma,varuṇa} ∧ DeityDvandva then Final(L)→ī; 8.3.82 separately licenses s→ṣ for Soma. — A shared exception can feed an additional branch-specific phonological operation.

- 7.3.19: Targets={FirstVowel(L),FirstVowel(R)}; apply both in principal qualified context; Vedic attested alternate target set {FirstVowel(L)}. — A rewrite may target multiple constituent-relative coordinates; preserve Vedic exceptions rather than forcing a global operation.

- 8.2.15: Vedic ∧ Matup ∧ Final∈IClass∪{r} ⇒ candidate V; Bahulam requires usage-specific licensing; do not assign unconditional binary optionality. — A coarse phonological class can overgenerate; corpus-distributed exceptions must remain explicit.

### 1.2.11 (E3-3983-D1021)
Local E=ik-adjacent root-final hal ∧ jhal-initial candidate ∧ {liṅ,sic} ∧ appropriate Ā-domain; E→kit. For liṅ retain alternative constituent scope, not literal following-ending test.

An affix name can refer to a constituent of that affix; argument binding can differ by branch.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.2.11.htm; editorial, not executable.

### 2.3.23 (E3-3983-D1021)
OrdinaryCause(x,y) ∧ IntendedCause(x,y) ∧ Unexpressed(x)→Case3(x); Purpose(x,y) permits distinct dative authority. CauseCapacity need not imply ActualProduction.

Separate causal capacity, realized causation, purpose and technical kāraka identity.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.23.htm; editorial, not executable.

### 3.1.20 (E3-3983-D1021)
E(x,a)=(x=puccha∧a∈{raise,move-around})∨(x=bhāṇḍa∧a=collect)∨(x=cīvara∧a∈{acquire,wear}); E→ṇiṅ.

A lexical action relation is a typed lookup, not a Cartesian product of bases and actions; markers authorize distinct downstream effects.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.1.20.htm; editorial, not executable.

### 4.4.21 (E3-3983-D1021)
Ordered lists A=(apamitya,yācita), B=(kak,kan), f(A_i)=B_i; semantic instrumental qualification not identical to overt case morphology.

Positional mapping and semantic case licensing are separate; surface affix similarity does not collapse identities.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.4.21.htm; editorial, not executable.

### 5.2.12 (E3-3983-D1021)
A: ∀year Gestation spans year → Acc; B: ∀year Birth occurs in year → Loc. Both may license kha with distinct morphologic histories.

Temporal extent vs event location and underlying segmentation must be retained; identical derivative need not imply identical interpretation.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.2.12.htm; editorial, not executable.

### 6.4.8 (E3-3983-D1021)
E=EndsN(aṅga)∧Sarvanāmasthāna(affix)∧¬Sambuddhi(affix)→Long(PenultimateVowel); not string-match on suffix.

Positive category membership plus independent negative contextual guard; inheritance rationale may be disputed.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.4.8.htm; editorial, not executable.

### 7.4.16 (E3-3983-D1021)
E=(FinalRoot∈{ṛ,ṝ}∨Root=dṛś)∧Affix=aṅ; E→Guṇa(ik target), local exception to kṅit inhibition.

A named operation carries target typing and can locally override a generic inhibition; raw replacement literal is insufficient.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.4.16.htm; editorial, not executable.

### 8.4.10 (E3-3983-D1021)
E=RightLexeme(pāna)∧Role∈{Action,Instrument}∧QualifiedTrigger(Left); E→{n,ṇ}; supplement separate.

Same lexical surface form with different semantic role can share an optional transformation; scope is cross-constituent, not global replacement.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.4.10.htm; editorial, not executable.

### 1.3.14 (E3-3983-D1029)
Kartari ∧ ActionExchangeIntent ∧ ¬LocalExclusion → Ā; object exchange alone does not imply action exchange.

Represent action-role assignment separately from object ownership; distinguish ordinary and technical sense of a rule term.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/1/1.3.14.htm; provisional.

### 2.3.24 (E3-3983-D1029)
Unexpressed ∧ Debt ∧ Cause ∧ ¬Kartṛ → Case5; Kartṛ branch retains independent Case3 authority.

A single referent can bear both a lexical debt property and an independently assigned agency role. Case selection tests both.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/2/2.3.24.htm; provisional.

### 3.4.16 (E3-3983-D1029)
Vedic ∧ Root∈{sthā,iṇ,kṛ,vad,car,hu,tam,jan} ∧ Tumartha ∧ Marks(e1,e2) → Tosun; temporal subtype Before/Until tracked.

Event-to-event relation can constrain nonfinite affix selection; semantic relation attaches to root meaning.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/3/3.4.16.htm; provisional.

### 4.3.7 (E3-3983-D1029)
Directional(L) ∧ R=ardha ∧ PartOf(Referent,VillageOrTerritory) → Allowed={añ,ṭhañ}; Block(yat,local).

A constituent can require an external semantic argument while participating in a compound; inherited candidates may be overridden.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/4/4.3.7.htm; provisional.

### 5.4.14 (E3-3983-D1029)
End(base,ṇac) ∧ FeminineDomain ∧ Svārtha → añ; MeaningRelation=svārtha does not force GenderNumber(out)=GenderNumber(base).

Meaning preservation and grammatical feature preservation are independent; apparently redundant restriction can be evidence of non-invariance.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/5/5.4.14.htm; provisional.

### 6.3.28 (E3-3983-D1029)
DeityDvandva(agni,y) ∧ VrddhiRight(y) ∧ y≠Viṣṇu → i; local precedence over ānaṅ/ī.

A transformation may be conditioned by a downstream operation; model a guarded plan or dependency, not merely linear rule order.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/6/6.3.28.htm; provisional.

### 7.3.20 (E3-3983-D1029)
Member_w(base,G) ∧ LocalMemberGuard(base,affix) ∧ Taddhita ∧ Marker∈{ñ,ṇ,k} → Vrddhi(FirstVowel(L),FirstVowel(R)); k disputed metadata, membership open only by evidence.

A lexical group may be open by pattern but still require member-specific guards and witness-specific membership; do not flatten into closed enumeration or unlimited wildcard.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/7/7.3.20.htm; provisional.

### 8.1.11 (E3-3983-D1029)
For qualified repeated x, TransferEffect(8.1.11,x,{SupLopa,Pumvad,FinalUdatta}); priority provenance of effect = 8.1.11, not source 6.1.223 (समासस्य).

Transfer of an effect has its own authority and precedence, unlike importing the original rule with its original priority.

Source: https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/8/8.1.11.htm; provisional.


## E3-3983-D1037 — provisional local research

- 1.1.12: P(x)=AdasOrigin(x) ∧ AfterOwnM(x,v) ∧ v∈{ī,ū,e}; for boundary effects separately record visibility of 8.2.80/81. — Identity of a grammatical component and observer-specific visibility are independent.
- 2.2.13: Block(GenitiveCompound,g,h) iff Genitive(g) ∧ Kta(h) ∧ Denotes(h,Locus). — Inhibition targets a semantic role of a derived constituent, not suffix identity alone.
- 3.1.21: Authorize Ṇic(base,sense); for hali/kali use prescribed a-final representation. Record LopaClass based on deleted historical material; 7.4.93 requires non-ag-lopa. — Identical broad derivational permission does not make explicit lexical specialization redundant; deletion provenance can determine later eligibility.
- 4.4.22: Mixture(x,y) ∧ InstrumentalSemantic(x) ⇒ Allow(Ṭhak,x), subject to lexical exceptions. — Explicit semantic relation is distinct from physical coexistence or generic possession.
- 5.3.11: Idam(x) ∧ LocativeSense(x) ⇒ Select(ha); Pragdiśīya(ha) ⇒ ReplaceWhole(x,iś); strip marker ś ⇒ i+ha. — A specialized suffix selection can trigger an independently scoped base allomorph.
- 6.4.9: Vedic ∧ Stem=…ṣVn ∧ Sarvanāmasthāna ∧ ¬Vocative ⇒ {keep(V),long(V)}. — Agreement in metalinguistic wording identifies the precise target of an inherited condition.
- 7.4.17: RootId=Divādi-as-throw ∧ Aṅ(a) ⇒ AugmentEnd(root,th). — Root identity, affix authorization and marker-defined insertion coordinate are separate.
- 8.2.16: Vedic ∧ EndsAn(stem) ∧ Matup(a) ⇒ InsertStart(a,n); Visible(8.2.9,nuṭ)=false; later ṇatva targets inserted n if eligible. — Exception relation requires competing operations on relevant domain; coexistence of insertion and substitution under asymmetric visibility.

No implementation or full derivational audit.


## E3-3983-D1045 — local research abstractions (not implementation)

- 1.3.15: Semantic provenance and authority-specific inhibition. Model: Block(1.3.14) := ReciprocalAction ∧ (InherentMotion ∨ InherentInjury ∨ SupplementHasadi) ∧ ¬QualifiedExemption; other authorities not globally blocked.
- 2.3.25: Separate lexical gender, ontological relation, and licensed inference. Model: Base: Cause ∧ Quality ∧ ¬Feminine ⇒ Cases={3,5}; extensions separately indexed by interpretation, not unrestricted union.
- 3.4.17: Event relation and affix identity separate from resulting indeclinable designation. Model: Vedic ∧ Root∈{sṛp,tṛd} ∧ EventIndicator ∧ Tumartha ⇒ Kasun; Avyaya follows independently.
- 4.3.8: Homonymous lexical senses can select different derivation authorities. Model: Base=madhya ∧ ResidualSense ∧ ¬EarthMiddleSense ⇒ ma; supplementary mappings separate.
- 5.2.13: Explicit alternative inheritance changes semantic scope; preserve competing readings. Model: Model A: Imminent(e)∧Delivery(e); Model B: Imminent(e); authorized set indexed by tradition. Today/tomorrow gloss not a numerical universal threshold.
- 6.4.10: Relative target selection and attachment level matter more than flat token offset. Model: Match(suffix boundary, cluster) ∧ n∈QualifiedClusterOrMahat ∧ Sarvanamasthana ∧ ¬Vocative ⇒ Long(PrevVowel(n)); limited optionality indexed separately.
- 7.3.21: Relation-qualified class, multiple relative targets, prospective exception coordination. Model: Eligible:=DeityDvandva ∧ (HymnLink∨OfferingLink) ∧ Marker∈TraditionSet; targets={InitialVowel(L),InitialVowel(R)} minus exceptions.
- 8.4.11: An identical token can belong to different structural objects; operation must track origin and ownership. Model: Eligible(n)=PrevMemberTrigger ∧ Origin(n)∈{RightStemEnd,WholeCompoundNum,Inflection} ∧ ¬Excluded; Output∈{n,ṇ}.

## E3-3983-D1053 — local mathematical abstractions
- 1.2.12: Metalanguage notation distinguishes a sound class from a particular lexical root. Model: Final(r)∈ṚClass ∧ Affix∈{Liṅ,Sic} ∧ JhalInitial(a) ∧ Ātmanepada ⇒ Kit(a)
- 2.2.14: Case provenance and overt argument expression can determine subsequent compounding. Model: Block(GenitiveCompound,x) iff CaseAuthorityDomain(x)=2.3.66 (qualified niyama domain); not all object genitives.
- 3.1.22: Event frequency and intensity are distinct semantic guards; structural match alone insufficient. Model: Eligible=Root∧VowelCount=1∧ConsonantInitial∧(Repeated∨Intensive)∧UsageLicense; supplementary inclusion separately tagged.
- 4.3.9: A semantic predicate can represent a context-dependent normative interval, not a literal numeric midpoint. Model: Base=madhya ∧ AppropriateBalance(context) ⇒ Affix=a; default m overridden.
- 5.4.15: Instructional affix identity survives deletion of distinguishing markers. Model: OriginalAffix(base)=Inuṇ_3.3.44 ∧ QualifiedContext ⇒ Aṇ; SurfaceAffixMatch alone insufficient.
- 6.3.29: Whole-member replacement is constrained by the enclosing construction, not merely neighboring sounds. Model: FirstMember=Div ∧ DeityDvandva ∧ FollowingMember ⇒ Replace(Div,Dyāvā)
- 7.3.22: A prohibition can be evidence of ordering even when prior transformations might otherwise erase its target. Model: Targets={InitVowel(L),InitVowel(R)}; if R=Indra then Targets:=Targets∖{InitVowel(R)}; local dependency MemberWork≺Ekādeśa per jñāpaka.
- 8.2.17: A rule can target an affix class and insertion coordinate independently of the left context. Model: Vedic ∧ Final(base)=n ∧ Gha(a) ⇒ InsertAtStart(a,n); special supplements separately selected.

### 1.1.13 (E3-3983-D1061)
E(x)=Origin(x,VedicSupSubstituteŚe); E⇒Pragṛhya(x).
Instructional identity rather than substring recognition; quotation and primary usage distinguishable.

### 2.3.26 (E3-3983-D1061)
E(x,c)=Cause(x,c)∧OccursLexeme(hetu,c)∧UnexpressedRole(x); E⇒Case6(x).
Semantic equivalence does not imply lexical trigger equivalence.

### 3.4.18 (E3-3983-D1061)
E=Root∧Upapada∈{alam,khalu}∧Prohibition; E⇒License(ktvā); keep alternate optionality explanations.
A lexical trigger requires the correct sense; inherited domains can terminate explicitly.

### 4.4.23 (E3-3983-D1061)
E=Base(cūrṇa)∧MixtureIntent; E⇒Ini; PossessionIntent selects independent authority.
Same output can arise from different semantic and grammatical authorities.

### 5.3.12 (E3-3983-D1061)
E=Base(kim)∧Locative; license at; if backward-vā interpretation active, license tral as alternative.
Inheritance may be backward and interpretation-specific, not only forward.

### 6.4.11 (E3-3983-D1061)
E=(ListedBase∨QualifiedDerivedBase)∧Sarvanāmasthāna∧¬Vocative; apply Lengthen(Upadhā); retain lexical-analysis-dependent scope.
One enumeration can authorize or restrict depending on lexical derivability; same surface can conceal different affix identities.

### 7.4.18 (E3-3983-D1061)
E=RootID(śvi)∧Affix(aṅ); E⇒Replace(Final(i),a).
Specific lexical reference and context determine a typed substitution; subsequent fusion is separate.

### 8.1.12 (E3-3983-D1061)
E=QualityWordBeforeComparison(x)∧SimilarityIntent; E⇒Duplicate(x); alternative jātīyar separately licensed.
Contextual coercion does not rewrite lexical eligibility; resemblance and literal quality distinct.
