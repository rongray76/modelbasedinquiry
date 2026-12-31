from common import *

DQ = "Why can emperor penguins survive a winter on the Antarctic ice when most other animals can’t?"
TITLE = "Remarkable Adaptations: Why Emperor Penguins Can Survive the Antarctic Winter"

LS4C = "For any particular environment, some kinds of organisms survive well, some survive less well, and some cannot survive at all. (3-LS4-3)"
LS2D = "Being part of a group helps animals obtain food, defend themselves, and cope with changes. Groups may serve different functions and vary dramatically in size. (3-LS2-1)"

TARGET = """Winter on the Antarctic sea ice averages about -17°C (1°F), about as cold as a kitchen freezer. Storms are far colder and windier. A father stays there for about four months. He has no food because the sea, where he hunts, is far away and he can’t leave the egg. Heat always moves from warm things to colder things, so his warm body is always losing heat to the cold air and ice. To survive, and to keep the egg alive, he has to lose heat slowly and make his fuel last.
His body slows the heat loss. Fluffy down feathers trap still air next to his skin, and heat moves through still air slowly. Stiff outer feathers overlap and keep the wind and water out. In his legs, warm blood going down passes its heat to cold blood coming back up. His feet stay cool, just warm enough not to freeze, and little heat reaches the ice. The egg rests on top of his feet, off the ice, under a warm fold of skin.
His behavior slows it even more. Fathers pack together in a huddle, so less of each bird faces the cold wind. The air inside can warm up above 20°C (68°F). The birds keep moving, so no father stays on the cold outside for the whole winter.
His fuel lasts just long enough. He ate a lot before winter and stored the energy as fat. He uses it a little at a time. Alone, he would burn through it about twice as fast and run out before the egg hatched. In the huddle, it lasts until the mother comes back with food.
These body parts and behaviors work together, and they fit this place. Other animals have body parts and behaviors that fit other places. A Galápagos penguin could not do what this father does, and he would overheat where it lives.
_This is the teacher’s version, and parts of it go past grade 3. Student explanations will be shorter and in their own words. See the example in Stage 5, Part B._"""

EXAMPLE = """**Part 1.** It is as cold as a freezer there, and a father’s warm body is always losing heat. His fluffy feathers trap air, and his stiff feathers block the wind. In our jacket test, the bottle with both layers lost the least heat. He also stands in a huddle with other fathers. In our bottle huddle, the bottle in the middle stayed the warmest. The fathers move, so nobody is stuck on the cold side. He can’t eat, so he lives on fat he stored before winter. The huddle helps the fat last until the mother comes back.
**Part 2.** A Galápagos penguin could not survive there at all. It is small, and it has bare skin that lets heat out. That is good on a warm island, but not on the ice. An emperor penguin has thick feathers and stores a lot of fat."""

spec = dict(
    kind="full", slug="elem-penguin-adaptations", title=TITLE, footer="Emperor penguins",
    authorsPlain="Robyn Yewell and Ron Gray", byline="Robyn Yewell and Ron Gray",
    focusLine="Grade 3 Life Science  ·  LS4.C Adaptation  ·  LS2.D Social Interactions and Group Behavior",
    adapted="Revised by the MBI team in December 2026 from Robyn Yewell’s original unit and Yewell and Gray (2024), Science and Children, 61(5), 51-55, with new hands-on tests and games.",
    glance=dict(
        authors="Robyn Yewell and Ron Gray", title=TITLE, focus="Elementary Life Science", grade="Grade 3",
        length="16 lessons of 60 minutes",
        pes="3-LS4-3 (target); 3-LS2-1 (second standard)",
        phenomenon="Emperor penguin fathers stand on the Antarctic sea ice all winter, in the cold and the dark, each holding an egg on top of his feet, with nothing to eat for about four months. When the mothers come back, the fathers are still there.",
        dq=DQ, justice="Not included in this unit."),
    s1=dict(
        A1="**LS4.C: Adaptation**\n- " + LS4C + "\n**LS2.D: Social Interactions and Group Behavior**\n- " + LS2D,
        A2=dict(
            prev="Grades K-2\n**LS1.A: Structure and Function**\n- All organisms have external parts. Different animals use their body parts in different ways to see, hear, grasp objects, protect themselves, move from place to place, and seek, find, and take in food, water and air. (1-LS1-1)\n**LS4.D: Biodiversity and Humans**\n- There are many different kinds of living things in any area, and they exist in different places on land and in water. (2-LS4-1)",
            target="Elementary School (Grades 3-5), taught in grade 3\n**LS4.C: Adaptation**\n- " + LS4C + "\n**LS2.D: Social Interactions and Group Behavior**\n- " + LS2D,
            next="Middle School (Grades 6-8)\n**LS4.C: Adaptation**\n- Adaptation by natural selection acting over generations is one important process by which species change over time in response to changes in environmental conditions. Traits that support successful survival and reproduction in the new environment become more common; those that do not become less common. Thus, the distribution of traits in a population changes. (MS-LS4-6)"),
        A3="Living things survive when their body parts and behaviors fit the place where they live. That idea explains why different animals live in different places, and it prepares students to learn about natural selection in middle school. In grade 3, students need to see that the same place can suit one animal and not another, and to say how a body part or behavior helps, not only name it. They also need to see that living in a group is one of the ways some animals survive. One caution about words: a single penguin does not adapt on purpose. An adaptation is a body part or behavior that helps a living thing survive where it lives.",
        A4="**3-LS4-3 (target, assessed on Days 12 and 15).** Construct an argument with evidence that in a particular habitat some organisms can survive well, some survive less well, and some cannot survive at all.\n"
           "**3-LS2-1 (second standard, assessed on Days 9 and 14).** Construct an argument that some animals form groups that help members survive.\n"
           "_A few ideas in the unit belong to other grades: how heat is shared inside the leg (4-LS1-1), heat as energy moving from place to place (4-PS3-2), and food as energy for warmth (5-PS3-1). Students meet them because they help the story make sense, but they aren’t scored._",
        Bacc="Students talk, draw, test, and act things out before they write. They don’t need to write an answer to every question, and pages can be read aloud. Sentence starters are offered, and students can draw and label, dictate, record, or write in any language they know. Score the science, not the spelling.",
        Bid="Scientists who study emperor penguins, including the team that counted feathers and found soft down that earlier reports had missed. Students do the same kinds of work: they run fair tests, read the scientists’ data, and become the class experts on a question of their own.",
        B1="The unit starts with what students already know about very cold places from home, travel, books, or movies, and with their own see, think, and wonder notes. Their first ideas go on the wall in their own words and stay there all unit. On Day 11, each group researches a question from the class’s own Wonder poster and teaches it to everyone. On Day 12, students bring in places they know: they move the emperor penguin to a nearby desert or their own schoolyard in August and argue about what would happen.",
        B2="",
        C1="In fall, emperor penguins walk out onto the frozen sea. The mother lays one egg, gives it to the father, and goes back to the ocean to eat. He holds the egg on top of his feet all winter, in the cold and the dark, with nothing to eat. An average winter day there is about -17°C (1°F), as cold as a kitchen freezer, and storms are much colder. The mother comes back about two months later, and the fathers are still there. Most other animals could not live through that winter. To explain why emperor penguins can, students need ideas about how heat leaves a warm body, what feathers and feet do, how a group helps its members, how stored fat lasts, and why body parts and behaviors that work in one habitat don’t work in another. The driving question asks about all emperor penguins. The class follows a father because he is the one on the ice all winter.",
        C2="- Yewell, R., and Gray, R. E. (2024). [Remarkable adaptations: A model-based inquiry into emperor penguins](https://doi.org/10.1080/00368148.2024.2385944). _Science and Children_, 61(5), 51-55\n"
           "- [Emperor penguins](https://www.antarctica.gov.au/about-antarctica/animals/penguins/emperor-penguin/) and their [breeding cycle](https://www.antarctica.gov.au/about-antarctica/animals/penguins/emperor-penguin/breeding-cycle/) (Australian Antarctic Program)\n"
           "- Winter temperatures at [Dumont d’Urville station](https://climatestotravel.com/climate/antarctica/dumont-durville), beside a colony\n"
           "- Feathers: [Williams, Hagelin, and Kooyman (2015)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4633883), and a [summary from Scripps](https://scripps.ucsd.edu/news/research-highlight-birds-feather)\n"
           "- Feet: [BBC Wildlife](https://www.discoverwildlife.com/animal-facts/birds/penguins-feet-freeze)\n"
           "- Huddles: [temperatures inside](https://arxiv.org/pdf/q-bio/0701051) (Gilbert and others, 2006) and [how the birds move](https://pmc.ncbi.nlm.nih.gov/articles/PMC3106014) (Zitterbart and others, 2011)\n"
           "- Fuel: [body mass during the winter fast](https://www.open.edu/openlearn/nature-environment/natural-history/animals-the-extremes-polar-biology/content-section-3.2) (Open University)",
        C3=DQ,
        D=TARGET,
        E=[{"img": "pg-model.png", "w": 450, "h": 318, "alt": "Example final model: a penguin father with an egg on his feet, zoom-ins on his feathers and legs, a huddle in the wind, and jars showing his fuel going down from April to August"}]
          + para("_Example final model drawn by the MBI team (not student work). Red marks body parts, blue marks behaviors, and the circles zoom in on what we can’t see._\nA strong final model shows:\n- **The place:** cold air, wind, ice, and where the heat goes\n- **Zoom-in, feathers:** fluffy down with trapped air, and stiff feathers on the outside\n- **Zoom-in, leg:** warm blood going down, cool blood coming up, and heat crossing over\n- **The huddle:** many birds close together, and arrows that show them moving\n- **Fuel:** fat that shrinks over the winter\n- **Labels that say how,** not only names of parts"),
        F=[dict(idea="Heat moves from warm things to colder things. A father’s warm body is always losing heat, and there is no food for him to eat.", task="Task 1: What makes winter so hard? (temperature chart, winter calendar)"),
           dict(idea="Feathers don’t make heat. Fluffy feathers trap air, and stiff outer feathers block the wind, so he loses heat more slowly.", task="Task 2: The penguin jacket test (warm bottles in jackets)"),
           dict(idea="A little warm blood keeps his feet from freezing. Most of the heat goes back to his body before the ice can take it.", task="Task 3: Feet on the ice (heat-sharing game)"),
           dict(idea="Being in a group helps each father stay warm. Standing close blocks the wind and keeps body heat in the group.", task="Task 4: Better together? (bottle huddle and real huddle data)"),
           dict(idea="Because the penguins keep moving, no father is stuck on the cold side all winter.", task="Task 5: Taking turns (huddle game)"),
           dict(idea="He can’t eat all winter, so he lives on fat he stored before winter. The huddle helps that fuel last.", task="Task 6: Running on empty (body mass graph and fuel cubes)"),
           dict(idea="Some facts about penguins help explain how he survives the winter, and some are just interesting.", task="Task 7: Classroom experts (student research)"),
           dict(idea="In one habitat, some animals survive well, some survive less well, and some can’t survive at all. Their body parts and behaviors make the difference.", task="Task 8: Who could live here? (animal cards)")]),
    s2=dict(
        A="**Day 1**\n"
          "- Show a photo of a huddle with no caption. Ask what students see and where they think it is, then what they know about very cold places.\n"
          "- Play a short part of [Expedition Emperor Penguin](https://www.youtube.com/watch?v=zZFHDFq_axk) (7:52 to 12:12, or a shorter clip, 10:36 to 11:46). Watch once with pencils down. Watch again and fill in a See, Think, Wonder page.\n"
          "- Students copy their best idea from each column onto a sticky note and add it to three class posters, next to notes that are like theirs. Ask, “Why did you put these together?”\n"
          "- Tell the story of the father’s winter in four sentences, then post the driving question and read it together: " + DQ,
        B="**Day 1 (last 12 minutes)**\n"
          "- Students draw or write their first ideas alone, then tell a partner.\n"
          "- Record ideas on a class list titled “Our first ideas,” in students’ words. This is the unit’s Initial Hypotheses List. Don’t correct ideas yet.\n"
          "- Prompts: What makes you think that? How would that help him? Does anyone have a different idea?\n"
          "- Listen for whether students name a body part, a behavior, or both, and whether they say how it helps or only that it “keeps him warm.”",
        C="**Day 2**\n"
          "- Explain that a science model is a drawing that shows how something works, not a perfect picture of a penguin. Agree on a few class signs, such as arrows for things that move and a question mark for things we aren’t sure about. Don’t suggest what to show yet.\n"
          "- Each group makes one model on chart paper. An outline of a penguin is there for groups that get stuck on drawing. Press for how and why: What helps him survive, and how does it help? What might be going on that we can’t see? What part are you least sure about?\n"
          "- Pair up the groups. Each group shows its model for about four minutes. Listeners name one idea that is like theirs and one that is different. Then hear two or three quick examples with the whole class.\n"
          "- Students sketch their group’s model and write one question they still have."),
    s3=dict(
        tasks=[
            task(1, "What makes winter so hard?", "3", "3-LS4-3 (LS4.C)", "Analyzing and Interpreting Data", "Cause and Effect",
                 "- Pass around a cold thermometer, or show the number on a freezer. What would happen to you if you stood in here for an hour? For a day?",
                 "- Pairs read a temperature chart: an average winter day on the ice, a freezer, a storm, and a penguin’s body.\n- Read a calendar of the father’s winter together, and underline anything that would make it hard to survive.",
                 "- Build a class cause and effect chart: “Because it is very cold, his body loses heat.” Look for cold air, wind, ice under his feet, no food, darkness, and the egg. Leave space beside each problem to add what helps with it as the unit goes on.\n- Back-pocket questions: Heat moves from warm things to colder things. Where does his heat go? How much sun is there in June?",
                 "- Do the first row of the Summary Table together, so students see how short an entry can be."),
            task(2, "The penguin jacket test", "4-5", "3-LS4-3 (LS4.C)", "Planning and Carrying Out Investigations; Analyzing and Interpreting Data", "Cause and Effect; Structure and Function",
                 "- Show a picture of soft, fluffy down near the skin and stiff outer feathers that overlap on top. Why have two kinds? What could each one do?",
                 "- Day 4: each bottle of warm tap water stands for a penguin’s warm body. Bottle A has no jacket, B has cotton balls (down), and C has cotton balls and a bag on the outside (down and stiff feathers). Decide together what has to stay the same, and predict.\n- Each group reads one bottle in front of a fan every 5 minutes for 20 minutes and shares its numbers with two other groups.\n- Day 5: draw a bar for how many degrees each bottle lost.",
                 "- Back-pocket questions: Which bottle lost the least heat? What is in between the cotton? (Air.) What did the bag stop? (Wind.) Did the cotton make any heat? How do you know?\n- Read how scientists counted penguin feathers and found soft down that earlier reports had missed. Scientists check, and change what they say when the evidence changes.\n- Start a two-color class list, with body parts in red. Introduce the word adaptation now that students have two good examples.",
                 "- Add the Task 2 row at the end of Day 5.",
                 "- An adult fills the bottles with warm tap water, never hot (no more than 43°C, or 110°F). Use plastic bottles and non-mercury thermometers."),
            task(3, "Feet on the ice (heat-sharing game)", "6", "3-LS4-3 (LS4.C)", "Developing and Using Models", "Structure and Function; Systems and System Models",
                 "- His feet have no feathers, and they stand on ice for months. If he sends lots of warm blood to his feet, what happens to his heat? If he sends none, what happens to his feet?",
                 "- Groups move 10 cubes of heat on a game mat, from the body down to the foot and back. The ice takes half of whatever reaches the foot.\n- Trip 1, no sharing: 10 cubes go down, and the ice takes 5. Trip 2, sharing: 6 cubes cross over to the blood going up, 4 reach the foot, and the ice takes 2.",
                 "- Back-pocket questions: Is the foot warm or cool in Trip 2? Is that a problem? Why isn’t zero cubes to the foot a good plan? Where is the egg, and why there?\n- Look at how a father rocks back on his heels and tail, so less of his foot touches the ice.\n- What happens inside the leg goes past grade 3. Play for the big idea, and don’t grade students on how the heat crosses over.",
                 "- Add the Task 3 row. Add legs and feet, tail, and the warm skin fold over the egg to the body parts list."),
            dict(mid=True, days="7",
                 hyp="- Read the Summary Table and the “Our first ideas” list together. Which ideas do we have evidence for now?\n- Cross out or edit ideas, and say what evidence led to each change.",
                 models="- Groups plan what to keep, change, and add before they touch their model.\n- They redraw, or add to their first model with sticky notes and a new color. Press for arrows that show heat moving, the word “because” in at least two labels, and a zoom-in if it helps. Today is a good day to teach zoom-ins.\n- Each student sketches the revised model and writes what changed and why. Share quickly, one change per group.\n- Ask the question that opens the next part of the unit: “Our father has great feathers and clever feet. Is that enough to get him through a whole winter alone?” Take a vote, and write the count on the board."),
            task(4, "Better together? (bottle huddle)", "8", "3-LS2-1 (LS2.D)", "Planning and Carrying Out Investigations; Analyzing and Interpreting Data", "Cause and Effect; Systems and System Models",
                 "- Return to the huddle photo and the Day 7 vote. What might standing in a group do? How could we test it with our bottles?",
                 "- Run this as a class. Tape seven bottles together, with one in the middle, and set one bottle alone. Fill all eight with warm water and point a fan at both.\n- Read the bottle alone, one on the edge, and the one in the middle every 5 minutes for 20 minutes.",
                 "- Pairs read real data. Scientists put tiny thermometers on eight penguins and found that the air around a bird in a tight huddle could get warmer than 20°C.\n- Back-pocket questions: How much warmer is it inside than outside? How could it be that warm with no heater? (Each body gives off heat, and the group traps it.) What about the birds on the outside?",
                 "- Add the Task 4 row. Start the behaviors side of the class list, in blue."),
            task(5, "Taking turns (huddle game)", "9", "3-LS2-1 (LS2.D)", "Developing and Using Models; Engaging in Argument from Evidence", "Cause and Effect; Systems and System Models",
                 "- The middle is warm. The outside is cold. Is a huddle fair?",
                 "- Students stand in four rows and hold up 10 fingers. Each finger is one bit of heat. Each round, the front row pays the wind 3 and everyone else pays 1.\n- Play four rounds as a stuck huddle, where nobody moves, then four rounds as a moving huddle, where the front row walks to the back after each round.",
                 "- Compare. In the stuck huddle, the front row runs out in round 4. In the moving huddle, everyone has 4 left. Both huddles paid the wind the same amount, so how did moving help? (It spread the cost, so nobody ran out.)\n- Tell students what real huddles do: every 30 to 60 seconds the birds take tiny steps, and nobody is in charge.\n- Students write a claim, evidence with a number, and a reason: does being in a group help each father survive? This is the check on 3-LS2-1.",
                 "- Add the Task 5 row. Add moving through the huddle to the behaviors list."),
            task(6, "Running on empty", "10", "3-LS4-3 (LS4.C)", "Analyzing and Interpreting Data; Developing and Using Models", "Cause and Effect; Systems and System Models",
                 "- It has been four months since his last meal. So what has he been running on?",
                 "- Students read a bar graph and subtract: a father starts winter at about 38 kilograms and ends at about 23.\n- Groups play out the winter with 16 cubes of fuel. In the huddle he uses 4 cubes a month. Alone, he uses 8.",
                 "- Back-pocket questions: Where did the 15 kilograms go? When does the egg hatch, and which father is still there? What if the mother came back a month late?\n- Return to the Day 7 vote. What does the evidence say now?\n- Teach this with care. Some students don’t always have enough to eat, so keep the talk on how penguins’ bodies work.",
                 "- Add the Task 6 row. Add stored fat to body parts, and eating a lot before winter and trading jobs to behaviors."),
            task(7, "Classroom experts", "11", "3-LS4-3 (LS4.C)", "Obtaining, Evaluating, and Communicating Information", "Cause and Effect",
                 "- Return to the Wonder poster from Day 1. Celebrate the questions the class has already answered, and sort the rest into groups, such as food, predators, chicks, and finding each other.",
                 "- Each group picks one question. They start with an expert card, then use books or websites you have checked, and write what they found and where they found it.",
                 "- Each group teaches the class for two minutes. For the rest of the unit, send questions on that topic to those experts.\n- If a group copies sentences, ask them to close the card and tell you what it said.",
                 "- Ask which facts help answer our driving question, and which are interesting but don’t help explain the winter."),
            task(8, "Who could live here?", "12", "3-LS4-3 (LS4.C)", "Engaging in Argument from Evidence", "Cause and Effect; Structure and Function",
                 "- Are emperor penguins the best at surviving? Or are they the best at surviving here?",
                 "- Groups read five animal cards (emperor penguin, Adélie penguin, Weddell seal, Galápagos penguin, black-tailed jackrabbit) and decide whether each could live on the Antarctic sea ice in winter well, less well, or not at all. For each, they name a body part or behavior that matters.",
                 "- Expect arguments about the Adélie penguin and the Weddell seal. Those are the good ones.\n- Switch the habitat: put the emperor penguin on a warm beach in the Galápagos, a desert near you, or your own schoolyard in August.\n- Students choose one animal and write a claim, evidence, and a reason. This is the check on 3-LS4-3.\n- If a student says, “It could just adapt,” ask, “Could one jackrabbit grow down feathers this winter?”",
                 "- Add the Task 8 row: a body part or behavior helps an animal survive in a certain place."),
        ],
        note="Optional extension, after Day 12 or Day 16 (one or two lessons): When the ice changes. Emperor penguins need sea ice that stays frozen for most of the year, and in April 2026 they were listed as Endangered. Students ask which parts of their model depend on the ice. It connects to 3-LS4-4. Teach it with care, and share what people are doing to help.",
        summary=[
            dict(task="1. What makes winter so hard?", learned="It is as cold as a freezer, windy, and dark. There is no food, and he can’t put the egg down.", helps="These are the problems he has to solve. His warm body is always losing heat."),
            dict(task="2. The penguin jacket", learned="Fluffy layers trap air. An outer layer stops the wind. Together they work best.", helps="Down and stiff outer feathers slow down how fast he loses heat."),
            dict(task="3. Feet on the ice", learned="Warm blood going down shares heat with cold blood coming up.", helps="His feet don’t freeze, and most of the heat goes back to his body."),
            dict(task="4. Better together?", learned="A bottle in a group cools more slowly than one alone. It can be warmer than 20°C in a huddle.", helps="Standing close keeps heat in the group."),
            dict(task="5. Taking turns", learned="If nobody moves, the outside birds run out of heat. If they take turns, everyone has enough.", helps="Moving spreads out the cold, so more fathers make it."),
            dict(task="6. Running on empty", learned="He uses about 15 kilograms of his body as fuel. Alone, it runs out twice as fast.", helps="Stored fat and the huddle make his fuel last until the mother comes back."),
            dict(task="7. Classroom experts", learned="Answers vary.", helps="Sort facts that help explain the winter from facts that are just interesting."),
            dict(task="8. Who could live here?", learned="Some animals could live on the winter ice, some would struggle, and some couldn’t.", helps="His body parts and behaviors fit this place."),
        ]),
    s4=dict(
        A="**Day 13 (30 minutes)**\n- Groups look back at their Summary Table and their Day 7 plan, and choose what must be in the final model.\n- They start a new sheet, with red for body parts and blue for behaviors. Each label should say what it is and how it helps. Students can give their penguin a name, a hat, or a bow tie after the science is on the page.",
        B="**Day 13 (20 minutes)**\n- Gallery walk: groups visit two or three other models and leave a sticky note on each, with one thing that is clear and one question or idea. Groups then read their notes and make one change.\n- Each student sketches the final model and tells how it is different from the first one. Return to the “Our first ideas” list one last time.",
        C="**Day 13 (10 minutes)**\n- Ask, “What must every good explanation include?” Build the list from students’ words, and ask which task gives evidence for each idea. A complete list includes:\n  - What makes winter hard (at least two problems)\n  - At least two body parts, and the huddle, and how each one helps\n  - How he lasts all winter without eating\n  - One animal that would survive less well there, or not at all, and why\n  - Evidence from at least two of our tasks"),
    s5=dict(
        A="The writing is split over two days.\n"
          "**Day 14, part 1: How the father survives**\n- Read the student rubric together. Compare two sentences: “Feathers keep him warm” and “Fluffy feathers trap air, so his heat gets out slowly.” Which one tells how?\n- Partners take turns telling how the father survives, using the group model. The listener asks, “How does that help?” Then students plan with a problem, helper, and how-it-helps chart, and write alone. Expect about 60 to 100 words.\n"
          "**Day 15, part 2: Why another animal can’t**\n- Bring back the animal cards from Day 12. Each student picks one animal to compare with the father. Partners finish this sentence out loud: “A ... could not live there because ..., but an emperor penguin can because ....”\n- Students plan and write alone. Expect about 30 to 60 words. Then they read both parts to themselves and fix one thing.\n"
          "**Supports.** Offer sentence starters. Let students draw and label, dictate, or record their explanation, or write in any language they know.",
        B=EXAMPLE + "\n_Example explanation written by the MBI team at about a grade 3 level. Share it after students have drafted their own._",
        C="**Day 16 (15 minutes)**\n- Writers read their explanation aloud to a partner. Partners talk about four questions: Does it tell how things help, not just name them? Are the science ideas right? Does it use evidence from our tasks? Could someone in another class understand it?\n- Partners share one thing they like and one thing to add or fix.",
        D="**Day 16 (45 minutes)**\n- Writers choose one thing to add or fix, and revise. Then students share with another class, families, or each other, standing by their group’s model and explaining one part of it.\n- Put the Day 2 models beside the Day 13 models. What can you explain now that you couldn’t before? What evidence changed your mind?",
        E=para("The rubric uses the four criteria from the MBI [explanation rubric](" + CM + ").")
          + [table([
              ["Criterion", "1: Not yet", "2: Approaches", "3: Meets (target)", "4: Advanced"],
              ["**Explains the phenomenon**", "Names penguin facts, or says only that he survives", "Lists body parts or behaviors that help, without saying how", "Explains how body parts and the huddle help him survive the winter", "Also explains how they work together, such as how the huddle makes his fuel last"],
              ["**Builds on science ideas**", "Few or incorrect ideas", "Says he fits this habitat, but doesn’t compare him with another animal or give a reason", "Explains why he survives well there and another animal survives less well, or not at all", "Also explains what would happen to him in a different habitat"],
              ["**Fits with evidence**", "No evidence", "Mentions a task, but not what it showed", "Uses evidence from two tasks and links it to an idea", "Also uses numbers from a test or from the scientists’ data"],
              ["**Clarity**", "Hard to follow", "Mostly clear; some steps missing", "A reader outside class could follow it", "Also uses a labeled drawing to make a hard idea clear"],
          ], [17, 18, 22, 22, 21])]),
)

short = dict(
    kind="short", slug="elem-penguin-adaptations-short", title=TITLE,
    footer="Emperor penguins (short version)", authorsPlain="Robyn Yewell and Ron Gray",
    short=dict(
        breakStage3=True, fullLink=SITE + "/units-phenomena/example-units/",
        title=TITLE, authors="Robyn Yewell and Ron Gray", focus="Grade 3 Life Science",
        standards="LS4.C, LS2.D. **3-LS4-3:** argue from evidence that in one habitat some organisms survive well, some less well, and some not at all. **3-LS2-1:** argue that some animals form groups that help members survive.",
        phenomenon="Emperor penguin fathers stand on the Antarctic sea ice all winter, each holding an egg on his feet, with nothing to eat for about four months. When the mothers come back, the fathers are still there.",
        dq=DQ, justice="Not included in this unit.",
        target="Heat moves from warm things to colder things, so a father’s warm body is **always losing heat** to the cold air and ice. **Fluffy down feathers trap air** and stiff outer feathers block the wind, so he loses heat slowly. In his legs, most of the heat goes back to his body, so his feet stay just warm enough not to freeze. **Standing in a huddle** keeps heat in the group, and the birds keep moving, so no father is stuck on the cold side. He can’t eat, so he lives on **fat he stored before winter**, and the huddle helps it last until the mother returns. These body parts and behaviors **fit this habitat**. A Galápagos penguin, with less fat and patches of bare skin, could not survive there.",
        s2when="Days 1-2",
        s2notes="- Watch a short clip of [Expedition Emperor Penguin](https://www.youtube.com/watch?v=zZFHDFq_axk) (10:36 to 11:46) and record what we see, think, and wonder\n- Tell the story of the father’s winter, post the driving question, and list “Our first ideas”\n- Groups draw first models and share them with a partner group",
        tasks=[
            dict(num=1, days="3", desc="**What makes winter so hard?** Read a temperature chart and a calendar of the father’s winter. Build a cause and effect chart of the problems he faces."),
            dict(num=2, days="4-5", desc="**The penguin jacket test.** Compare how fast warm bottles cool with no jacket, a fluffy layer, and a fluffy layer with a bag on the outside. Graph the results. Feathers trap air and block wind."),
            dict(num=3, days="6", desc="**Feet on the ice.** Move cubes of heat down a leg and back on a game mat, with and without heat sharing."),
            dict(mid=True, days="7", desc="Update “Our first ideas” and group models with evidence so far. Vote: could he make it through the winter alone?"),
            dict(num=4, days="8", desc="**Better together?** Test one bottle alone against seven in a group, then read real huddle temperatures."),
            dict(num=5, days="9", desc="**Taking turns.** Act out a stuck huddle and a moving huddle. Argue from evidence that a group helps its members survive."),
            dict(num=6, days="10", desc="**Running on empty.** Use a body mass graph and 16 cubes of fuel to compare a father in a huddle with a father alone."),
            dict(num=7, days="11", desc="**Classroom experts.** Groups research a question from the Wonder poster and teach it to the class."),
            dict(num=8, days="12", desc="**Who could live here?** Sort five animals by how well they could live on the winter ice, and argue from evidence about one."),
        ],
        s4when="Day 13",
        s4notes="- Groups draw final models in two colors: red for body parts, blue for behaviors. Every label says how it helps\n- Gallery walk, then the class builds the Gotta-Have checklist",
        s5when="Days 14-16",
        s5notes="- Part 1: how the father survives. Part 2: why another animal can’t. Sentence starters: “In our ... test, we saw ...” and “A ... could not live there because ...”\n- Partner talk with four questions, one revision, and a share with another class or families"))

if __name__ == "__main__":
    save(spec)
    save(short)
