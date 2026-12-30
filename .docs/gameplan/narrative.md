# Narrative and World

Story, characters and authored world context strengthen the promise: every restored page should feel like a person or place being remembered. All beats are skippable except the final authored choice, are at most two short lines, and use localization keys (`story.stb_###.line1`, `.line2`). Gameplay carries the story through visible world changes; no cutscene exceeds two lines without an input.

## 1. Premise, tone and world rules

- **Premise:** Noah, 11, inherits his grandmother Mara's bookshop, *The Marginalia*. Its back room holds unfinished books whose missing pages have come loose. When Noah binds those pages and steps through a completed book, he enters the story's miniature world and repairs the places where the story has gone blank.
- **Player role:** Noah, the new apprentice Storykeeper. He is not a chosen one by bloodline; he chooses the work of turning the next page.
- **Tone:** warm, curious, gently funny, never frightening or guilt-inducing. Even the antagonist speaks kindly and has a reasonable fear.
- **World rules:** (1) A completed book is a door. (2) Merged pages are the only things that can fill a Story Weave gap. (3) The Silence is not a monster; it is what remains when a story is unfinished and no one remembers it. (4) Characters who escape their books are refugees, not invaders. (5) The blank book contains no words because its ending has not yet been chosen.
- **Narrative delivery:** The Bindery explains the goal; world scenery and characters carry the situation; the 28 story beats provide short lines at arrival, mid-book and restoration. Beats never appear during active drags or weave checks.

## 2. Cast

### 2.1 Main cast

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CH-01` | Noah | Player character and new Storykeeper | Wants to keep Grandma's shop alive / fears spoiling stories by choosing wrong / learns that writing is choosing the next line, not being perfect | Earnest, observant, dryly funny when nervous | 11 years old, chestnut hair, mustard scarf, teal satchel with ink stain, brown boots, rolled sleeves | Touches satchel strap when thinking; leans in to read | `SFX-CHAR-001` hum, `SFX-CHAR-002` gasp, `SFX-CHAR-003` laugh |
| `CH-02` | Scribble | Companion, comic voice and diegetic hint giver | Wants to be a "real character" / talks over silence when worried / learns that margin notes are part of the story | Chatty, loyal, dramatic, kind | Palm-sized indigo ink blot, two gold eyes, comma-shaped tail, paper-white edge highlight, tiny inky footprints | Loops in the air when excited; points with whole body | `SFX-CHAR-004` chirp, `SFX-CHAR-005` sigh, `SFX-CHAR-006` cheer |
| `CH-03` | Grandma Mara | Off-stage mentor, the Last Storykeeper | Wants Noah to choose his own ending / hid the blank book to protect him / learns to trust him with the truth | Warm, wry, practical, private | 60s, silver-streaked dark bun, round glasses, rust cardigan, ink-stained fingers, seen in letters and photographs | Underlines words twice; leaves notes tucked in books | `SFX-UI-012` page turn for letters |
| `CH-04` | Captain Wren Marlow | First rescued character, hub regular, crew-minded ally | Wants her crew and every lost character remembered / refuses help / learns to accept Noah as crew | Brisk, dry, protective, secretly sentimental | 30s sea captain, broad navy coat, red scarf, brass compass, curly dark hair, weathered boots | Taps compass twice; stands with arms folded until she trusts someone | `SFX-CHAR-007` hum |
| `CH-05` | Mr. Fenwick Quill | Friendly antagonist, former Last Editor | Wants to end unfinished stories so no character feels abandoned / equates unfinished with unloved / agrees to wait for the next page | Courteous, tidy, tired, sincere, never cruel | Tall, neat grey coat, red editor's pen, ink-black gloves, kind tired eyes, raven-feather collar | Caps and uncaps red pen; never raises his voice | `SFX-CHAR-008` soft note |

### 2.2 World characters

| Character ID | Name | World | Want / flaw / change | Visual anchor | Signature sound |
|---|---|---|---|---|---|
| `CH-06` | Tock | `WLD-02` | Wants its chime back / winds itself too tight when anxious / learns that time is shared, not owned | Small brass sparrow, one blue glass wing, wind-up key on back | `SFX-CHAR-009` tick |
| `CH-07` | Lumi | `WLD-03` | Wants the kingdom's dreams to return / stays awake so she will not face her own / trusts others with the morning | Young lantern-keeper, yellow hooded cape, star freckles, unlit brass lantern | `SFX-CHAR-010` glow-chime |
| `CH-08` | Orin | `WLD-04` | Wants his sister's lullaby back / refuses to sing without her / sings for himself and lets the orchard answer | Orchard boy, moss-green apron, leaf crown, branch flute | `SFX-CHAR-011` whistle |
| `CH-09` | Vale | `WLD-05` | Wants to deliver one last promise / keeps running from loss / stops long enough to thaw the city | Glass-city courier, cropped silver hair, amber visor, satchel of glass letters | `SFX-CHAR-012` ping |
| `CH-10` | Nima | `WLD-06` | Wants her own name back / gives names away to feel useful / accepts the name she chose | Night-market mender, plum headscarf, brass name tags, round spectacles | `SFX-CHAR-013` ring |
| `CH-11` | The Stray | `WLD-07` | Wants a place to belong / hides in margins / becomes keeper of the refuge | Patchwork figure stitched from six story scraps, mismatched sleeves, paper crown | `SFX-CHAR-014` rustle |
| `CH-12` | The First Line | `WLD-08` | Wants a beginning / waits for perfect words / begins with one honest line | Slender figure drawn from one flowing gold ink line, blank paper face, two dot eyes | `SFX-CHAR-015` breath |

## 3. Story arc

| Story ID | Beat | Level range / chapter | What changes in the game world | Emotional purpose |
|---|---|---|---|---|
| `STB-001` | Hook: the blank book and Scribble | Hub, first launch | The blank book is visible on the Storykeeper's desk at 0%; the first damaged book glows | Mystery, warmth, invitation |
| `STB-002`–`STB-004` | Book 1: The Tidewright's Map | CH-01, Book 1 | Fog lifts; shelves gain the first restored book; Wren appears in the hub; a new shop door is noticed | Wonder and first competence |
| `STB-005`–`STB-007` | Book 2: The Clockwork Sparrow | CH-01, Book 2 | Clocktower city turns; second book on shelf; the new door grows | Confidence, first chapter closure |
| `STB-008`–`STB-010` | Book 3: The Kingdom That Forgot Dreaming | CH-02, Book 3 | Castle and town light up; dreams drift overhead; third book on shelf | Curiosity about the shop and the escaping characters |
| `STB-011`–`STB-013` | Book 4: The Orchard of Echoes | CH-02, Book 4 | Orchard blooms; the new door becomes a visible Margin door | Warmth before the midpoint turn |
| `STB-014` | Midpoint twist: refugees and Mr. Quill | Hub, end CH-02 | Rescued characters gather openly; Quill appears as a courteous grey figure at the door; the Margin door glows | Reframes escape as refuge and introduces a sympathetic antagonist |
| `STB-015`–`STB-017` | Book 5: The City Under Glass | CH-03, Book 5 | Frozen city thaws and moves; fifth book on shelf | Awe, renewed stakes |
| `STB-018`–`STB-020` | Book 6: The Night Market of Lost Names | CH-03, Book 6 | Lanterns bloom; Nima joins the hub; sixth book on shelf | Identity, kindness, relief after a hard book |
| `STB-021`–`STB-023` | Book 7: The Margin | CH-04, Book 7 | The Margin refuge becomes a warm hub extension with doors to all rescued worlds; the blank book glows | Belonging and rising climax |
| `STB-024`–`STB-027` | Book 8: The Book of Noah | CH-04, Book 8 | Blank book opens into a dawn-lit page world; Quill confronts Noah kindly; Noah writes the first and last line | Climax, autonomy, emotional honesty |
| `STB-028` | Epilogue: the library opens | `SCR-RESULT-02` and post-game hub | The shop becomes the Library of Unwritten Worlds; Quill reads at the window seat; the bookplate shows Noah's chosen line | Closure, pride, warmth |

### 3.1 Beat-to-chapter placement

| Story ID | Beat type | Location | Difficulty pairing |
|---|---|---|---|
| `STB-001` | Opening hook | `SCR-HUB-01` after New Game | None; calm first launch |
| `STB-002` | Book 1 arrival | `LVL-01-01` world start | Before any puzzle; tutorial continues |
| `STB-003` | Book 1 midpoint | `LVL-01-01` after `WEAVE-01-B` | After first two gentle gates |
| `STB-004` | Book 1 restored | `LVL-01-01` Book Restored | After full tutorial payoff |
| `STB-005` | Book 2 arrival | `LVL-01-02` world start | Before first decoy thread challenge |
| `STB-006` | Book 2 midpoint | `LVL-01-02` after `WEAVE-02-B` | Mid-book, after one decoy is visible |
| `STB-007` | Book 2 restored | `LVL-01-02` Book Restored | Chapter-end quiet beat |
| `STB-008` | Book 3 arrival | `LVL-02-01` world start | Before first tier-3 page |
| `STB-009` | Book 3 midpoint | `LVL-02-01` after `WEAVE-03-B` | After the hardest bind, before final weave |
| `STB-010` | Book 3 restored | `LVL-02-01` Book Restored | Light humour after Medium book |
| `STB-011` | Book 4 arrival | `LVL-02-02` world start | Relief book opening |
| `STB-012` | Book 4 midpoint | `LVL-02-02` after `WEAVE-04-B` | Mid-relief; emotional beat |
| `STB-013` | Book 4 restored | `LVL-02-02` Book Restored | Before the midpoint twist |
| `STB-014` | Midpoint twist | `SCR-HUB-01` after Book 4 restored | Quiet hub beat after relief book |
| `STB-015` | Book 5 arrival | `LVL-03-01` world start | Before Hard book |
| `STB-016` | Book 5 midpoint | `LVL-03-01` after `WEAVE-05-B` | After two tier-3 pages are on the card |
| `STB-017` | Book 5 restored | `LVL-03-01` Book Restored | After Hard payoff; quiet threat line |
| `STB-018` | Book 6 arrival | `LVL-03-02` world start | Relief book opening |
| `STB-019` | Book 6 midpoint | `LVL-03-02` after `WEAVE-06-B` | Mid-relief character beat |
| `STB-020` | Book 6 restored | `LVL-03-02` Book Restored | Chapter-end warmth |
| `STB-021` | Book 7 arrival | `LVL-04-01` world start | Before penultimate Hard book |
| `STB-022` | Book 7 midpoint | `LVL-04-01` after `WEAVE-07-B` | Mid-book belonging beat |
| `STB-023` | Book 7 restored | `LVL-04-01` Book Restored | Before finale; blank book glows |
| `STB-024` | Book 8 arrival | `LVL-04-02` world start | Before Expert finale |
| `STB-025` | Antagonist turn | `LVL-04-02` after `WEAVE-08-A` | After first finale gate |
| `STB-026` | Final Weave setup | `LVL-04-02` gate C before/after solve | At the final weave |
| `STB-027` | Ending choice | `SCR-WORLD-02` final choice overlay | Immediately after Heart Page; no timer |
| `STB-028` | Epilogue | `SCR-RESULT-02` and post-game hub | After all challenge is complete |

## 4. Story delivery table

Every line is at most two short lines and skippable except `STB-027`, which is a required authored choice. Exact text is the English source string; translations use the same keys and keep two-line structure.

| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |
|---|---|---|---|---|---|---|
| `STB-001` | `SCR-HUB-01` first launch | Noah / Scribble | "Grandma left me a bookshop... and one book with no words." / "It isn't empty, Noah. It's waiting." | Yes | Hook; introduce mystery and companion | None; before Book 1 |
| `STB-002` | `LVL-01-01` arrival | Wren / Noah | "My crew vanished with the wind. Other characters too." / "Then we'll bind the missing pages." | Yes | Plant CH-01 mystery; state the task | Before tutorial press |
| `STB-003` | `LVL-01-01` after `WEAVE-01-B` | Wren / Noah | "I don't need a rescue. I need someone to remember my crew." / "Stories are better with a crew." | Yes | Wren's flaw and relatedness | After two gentle gates |
| `STB-004` | `LVL-01-01` Book Restored | Wren / Scribble | "The tide remembers us. Thank you, Storykeeper." / "She called you Storykeeper! Did you hear that?" | Yes | First identity payoff and pride | After tutorial payoff |
| `STB-005` | `LVL-01-02` arrival | Tock / Noah | "Tick... I've lost my tock." / "We'll find the hour that fits." | Yes | Light humour; introduce decoy thread | Before first decoy puzzle |
| `STB-006` | `LVL-01-02` after `WEAVE-02-B` | Tock / Noah | "Everyone stopped when I stopped. I didn't mean to hold them." / "A clock is allowed to need winding." | Yes | Tock's flaw: carrying too much alone | Mid-book |
| `STB-007` | `LVL-01-02` Book Restored | Tock / Scribble | "Listen! The whole city is ticking again." / "The shop grew a new door last night!" | Yes | Chapter closure; plant CH-02 mystery | After chapter-end win |
| `STB-008` | `LVL-02-01` arrival | Lumi / Noah | "I keep everyone's dreams safe. I forgot to have one." / "Maybe tonight we start with yours." | Yes | Lumi's flaw; first tier-3 hint | Before Medium book |
| `STB-009` | `LVL-02-01` after `WEAVE-03-B` | Lumi / Noah | "If I sleep, who will light the morning?" / "The morning bell can wake us both." | Yes | Trust and rest | Mid-book, before final weave |
| `STB-010` | `LVL-02-01` Book Restored | Lumi / Scribble | "I dreamed a bell, and the whole kingdom woke." / "You snore in dreams. It's very cute." | Yes | Warm humour after tension | After Medium book |
| `STB-011` | `LVL-02-02` arrival | Orin / Noah | "The trees keep my sister's voice. I can't sing it back." / "You don't have to sing it alone." | Yes | Grief handled gently; relief opening | Before Relax book |
| `STB-012` | `LVL-02-02` after `WEAVE-04-B` | Orin / Noah | "If I sing, it means she's really gone." / "It means she taught you something that lasts." | Yes | Emotional midpoint; memory as gift | Mid-relief |
| `STB-013` | `LVL-02-02` Book Restored | Orin / Scribble | "The orchard is singing. I think I am too." / "Look! That door again—it's getting bigger!" | Yes | Joy; recall CH-02 mystery | Before midpoint twist |
| `STB-014` | `SCR-HUB-01` after Book 4 | Wren / Quill | "We're not escaping our books. We're hiding from the Silence." / "Unfinished stories hurt. Let me close them gently." | Yes | Midpoint twist; reframe refugees; introduce Quill | Quiet hub beat |
| `STB-015` | `LVL-03-01` arrival | Vale / Noah | "I was one step from delivering a promise. Then winter stopped me." / "Let's thaw the next step." | Yes | Stakes and forward motion | Before Hard book |
| `STB-016` | `LVL-03-01` after `WEAVE-05-B` | Vale / Noah | "If I stop running, I'll feel how much time I lost." / "The city waited with you. You're not late." | Yes | Reassurance; no shame | Mid-Hard book |
| `STB-017` | `LVL-03-01` Book Restored | Vale / Quill | "The lights are moving. Everyone is moving." / "One more closed book. One less ache." | Yes | Payoff plus quiet antagonist pressure | After Hard book |
| `STB-018` | `LVL-03-02` arrival | Nima / Noah | "I mended everyone's names. I gave mine away for a bargain." / "Then let's make a kinder bargain." | Yes | Relief opening; identity theme | Before Relief book |
| `STB-019` | `LVL-03-02` after `WEAVE-06-B` | Nima / Noah | "A name is a promise you keep to yourself." / "And sometimes to a friend who reminds you." | Yes | Belonging and self-worth | Mid-relief |
| `STB-020` | `LVL-03-02` Book Restored | Nima / Wren | "Nima. That is my name. I chose it." / "Welcome home, Nima. There's room at the Margin." | Yes | Chapter-end warmth; seed Book 7 | After Relief book |
| `STB-021` | `LVL-04-01` arrival | Stray / Noah | "I'm only the characters who didn't make the final draft." / "You're the ones who made it here." | Yes | Belonging; penultimate book | Before Hard book |
| `STB-022` | `LVL-04-01` after `WEAVE-07-B` | Stray / Noah | "If I keep this place, I stop being a stray." / "A keeper doesn't have to be perfect. Just present." | Yes | Stray's change; plant refuge explanation | Mid-book |
| `STB-023` | `LVL-04-01` Book Restored | Stray / Scribble | "The refuge is real. Every rescued door opens here." / "Even the blank book is glowing, Noah." | Yes | Belonging payoff; recall CH-04 mystery | Before finale |
| `STB-024` | `LVL-04-02` arrival | First Line / Noah | "I'm the first line. I was waiting for words worthy of you." / "I don't know the perfect words." | Yes | Finale premise; Noah's fear | Before Expert book |
| `STB-025` | `LVL-04-02` after `WEAVE-08-A` | Quill / Noah | "Finish it, and it becomes a story that can be hurt. Leave it blank, and it stays safe." / "Safe isn't the same as alive." | Yes | Antagonist's true fear; answer CH-03 mystery | Mid-finale |
| `STB-026` | `LVL-04-02` gate C | First Line / Noah | "Write the first line, Noah. Then turn the next page." / "Grandma said endings are just doors I haven't opened." | Yes | Mara's lesson; answer CH-04 mystery | At final weave |
| `STB-027` | `SCR-WORLD-02` final choice overlay | First Line (UI prompt) | "What will your last line be?" / Options: "To be continued by me." · "The end is a door." · "Let's read it again." | No — required authored choice | Autonomy, ownership, expression | After Heart Page; no timer |
| `STB-028` | `SCR-RESULT-02` epilogue | Quill / Noah | "I'll wait for the next page. I think I'd like to read it." / "The shop is open. Every unfinished story is welcome." | Yes | Reconciliation and closure | After all challenge complete |

### 4.1 Ending lines

| Ending ID | Last line | Epilogue sentence added | Bookplate title |
|---|---|---|---|
| `ENDING-01` | "To be continued by me." | "Noah closed the book gently, then opened it again." | `bookplate.ending_01` — "The Next Page" |
| `ENDING-02` | "The end is a door." | "The shop had many doors now, and Noah knew each one." | `bookplate.ending_02` — "Keeper of Doors" |
| `ENDING-03` | "Let's read it again." | "Scribble cheered. Some stories are best when shared twice." | `bookplate.ending_03` — "Read It Again" |

All three choices lead to the same restored shop, all books and all rooms. The choice changes only the final epilogue sentence, bookplate title and a 4-second Quill reaction pose; no ending is "better", and no choice is hidden behind stars or payment.

## 5. Mystery boxes per chapter

| Chapter | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| `CH-01` | Why do characters leave their books? | `STB-002`: Wren says her crew and other characters vanished | `STB-007`: Wren is in the shop; Scribble notices the new door | `STB-014`: Wren explains they are hiding from the Silence |
| `CH-02` | What is the shop becoming at night? | `STB-007`: Scribble: "The shop grew a new door last night!" | `STB-013`: the door is getting bigger | `STB-014` and `STB-023`: it is the Margin, a refuge for rescued characters |
| `CH-03` | Who is closing the stories? | `STB-014`: Quill says "Let me close them gently." | `STB-017`: Quill's distant line "One more closed book" | `STB-025`: Quill explains he wants to spare characters from unfinished pain |
| `CH-04` | Whose story is the blank book? | `STB-001`: "one book with no words" | `STB-023`: "Even the blank book is glowing, Noah." | `STB-024`, `STB-026`, `STB-027`: it is Noah's own story, waiting for his first and last line |

## 6. Visible world change at milestones

| Milestone | Hub change | World change | Shelf / desk change |
|---|---|---|---|
| Before Book 1 | Dim shop, blank book at 0%, empty shelf, bare rooms | N/A | Blank book silhouette, 0/8 progress |
| Book restored | One shelf book gains colour; a rescued character appears in their room | Target continues to be selectable for replay | Restored cover, best stars, first-clear mark |
| Gate A solved | N/A | First third of world regains colour; first path segment and NPC idle appear | World shown as 33% restored on the card |
| Gate B solved | N/A | Second third regains colour; NPC mid-beat and second restoration overlay appear | World shown as 66% restored |
| Gate C + Heart Page | N/A | Full restored overlay: sky, particles, NPC thank-you pose, adaptive Heart Stem joins the theme | World shown as 100% restored |
| Chapter complete | Chapter ribbon unfurls in the Story Atlas; next chapter door warms | After CH-02, the Margin door visibly grows | Chapter card shows 2/2 |
| Room restored | The chosen room changes from faded sketch to full candlelit paint; no gameplay advantage | N/A | A small repaired shape appears on the front-window silhouette |
| Book 7 restored | The Margin corridor joins the hub and every rescued door glows | Margin fully restored | Blank book glows and shows "Ready" |
| Book 8 restored | Shop becomes the Library of Unwritten Worlds; Quill sits reading by the window seat | Dawn light fills `WLD-08` | Bookplate shows `ENDING-01..03` title; all eight covers colour |

## 7. Dialogue format, state and continuity

- **Localization keys:** `story.stb_001.line1` and `.line2`; speaker names use `character.noah`, `character.scribble`, `character.mara`, `character.wren`, `character.quill`, `character.tock`, `character.lumi`, `character.orin`, `character.vale`, `character.nima`, `character.stray`, `character.first_line`; UI clue keys use `weave.weave_01_a.clue`.
- **Beat record:** `beats_seen` is a bitmask of `STB-001..STB-028`; `ending_line` is `ENDING-01`, `ENDING-02` or `ENDING-03`; both are stored in the local save.
- **Choice consequences:** only `STB-027` changes persistent narrative state: one epilogue sentence, one bookplate key and one Quill reaction pose. No choice locks content, currency or rooms.
- **Continuity rules:** A rescued character may appear in the hub only after their book is `RESTORED`. Wren appears after Book 1; Tock after Book 2; Lumi after Book 3; Orin after Book 4; Vale after Book 5; Nima after Book 6; the Stray after Book 7; the First Line and Quill's reading pose only after Book 8. Quill's silhouette/voice is allowed from `STB-014` onward without being a hub resident until `STB-028`.
- **Validation:** every `STB` ID in the delivery table resolves to a key; `tools/validate_package.py` checks 28 delivery rows, max two lines, no guilt/shame/scolding terms and that every chapter mystery has planted, recalled and answered entries. Every speaker maps to a `CH` or `CH` world-char ID.
- **Review gate:** narrative QA reads all 28 beats at 150% text, in sound-off mode and with a child reader aged 8-12; any beat over 12 words per line or above age-8 reading level is rewritten before content lock.

## 8. Narrative acceptance criteria

- [x] Every character has a want, flaw and change: five main cast and seven world characters.
- [x] Every beat maps to a level or screen, is skippable (except the required authored final choice) and is at most two short lines.
- [x] Each chapter's mystery box is planted, recalled and answered.
- [x] Story text uses localization keys; no story text is baked into generated art.
- [x] Characters that appear in worlds have portraits (`AST-CHAR-*`), animation sheets (`ANM-CHAR-*`) and sounds (`SFX-CHAR-*`) where used.
- [x] No guilt, shame, panic, gore or content beyond the intended family rating; the Silence is absence and Quill is courteous.
- [x] The midpoint twist reframes escaping characters as refugees and introduces a sympathetic antagonist.
- [x] The climax uses all four world mechanics and ends with a bounded, prewritten choice.
- [x] All three endings deliver the same content and are described honestly before selection.
