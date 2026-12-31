from common import *
import grand_staircase as G, little_boy as B
UNITS = SITE + "/units-phenomena/example-units/"
gs = dict(kind="short", slug="ms-grand-staircase-short", title=G.spec["title"], footer="The Grand Staircase (short version)",
  authorsPlain=G.spec["authorsPlain"], short=dict(
  breakStage3=True, fullLink=UNITS, title=G.spec["title"], authors=G.spec["byline"], focus="Middle School (6-8) Earth Science",
  standards="ESS1.C, ESS2.A, ESS2.C. **MS-ESS1-4:** explain from rock strata how the geologic time scale organizes Earth’s history. **MS-ESS2-2:** explain how geoscience processes have changed Earth’s surface.",
  phenomenon="The Grand Staircase steps up in colorful cliffs from the Grand Canyon through Zion to Bryce Canyon. The bottom rocks are about 1,750 million years old and the top rocks about 50 million. Rock from a sea floor now sits up to 9,000 feet above sea level.",
  dq=G.DQ, justice="Not included in this unit.",
  target="Sediment piled up in layers over a very long time. **Each layer formed in a particular environment** (sea, desert, river, or lake), and its rock and fossils are the clues. **Lower layers are older**, and **index fossils and shared layers** let geologists match the three canyons into one stack: the Grand Canyon oldest, Zion in the middle, Bryce youngest. Plate movements **lifted** the region thousands of feet, which is why sea fossils sit at the canyon rims. The layers **tilt gently north**, so **erosion** left older layers showing in the south and younger ones in the north, and the Colorado River cut down into the high land. **Hard layers form cliffs and soft layers form slopes**. Because of the tilt, each hard layer makes its own step.",
  s2notes="- Share what we know about these places, see photos and a side view, and record what we notice and wonder\n- Groups write a hypothesis for the Initial Hypotheses List and start a chart of what we know and what we’re not sure about yet\n- Groups draw first models: a side view from south to north that shows what happened and when",
  tasks=[
   dict(num=1, days="2", desc="**How long is deep time?** Order 18 event cards, then place them on a scaled class timeline. The rocks are far older than the canyon cut into them."),
   dict(num=2, days="3-4", desc="**Reading rocks and Postcards from the past.** Watch sediment settle in jars, build a key of rock clues, then use it to draw the past environment of real layers and build a wall column."),
   dict(num=3, days="5", desc="**Who’s older?** Put seven made-up layers in order using only their fossils. Decide which fossils make good index fossils."),
   dict(num=4, days="6", desc="**Stacking the canyons.** Match layers shared by three rock columns and tape them into one record."),
   dict(mid=True, days="7", desc="Update the Initial Hypotheses List and revise group models in a new color, using evidence from Tasks 1 to 4."),
   dict(num=5, days="8", desc="**Lift and tilt.** Read evidence cards, then stack, lift, tilt, and slice a clay layer model. Which layers show in the south? In the north?"),
   dict(num=6, days="9", desc="**Cliffs and slopes.** Spray water on a block of sand with thin clay layers. Soft layers wash out, hard ledges break off, and the cliff moves back."),
  ],
  s4when="Day 10", s4notes="- Groups finish their models, visit others in a gallery walk, and settle disagreements with evidence\n- The class builds the Gotta-Have Checklist and names the task that supports each idea",
  s5when="Days 11-12", s5notes="- Students plan and write: the phenomenon, how the layers formed, how we know their order, why we can see them as steps, and a conclusion\n- Peer review with four questions, then revise"))
lb = dict(kind="short", slug="hs-little-boy-short", title=B.TITLE, footer="The Science of Little Boy (short version)",
  authorsPlain=B.spec["authorsPlain"], short=dict(
  breakStage3=True, fullLink=UNITS, title=B.TITLE, authors=B.spec["byline"], focus="High School Chemistry",
  standards="PS1.C. **HS-PS1-8:** develop models of the changes in the nucleus and the energy released during fission, fusion, and radioactive decay.",
  phenomenon="On August 6, 1945, the United States dropped a bomb called Little Boy on Hiroshima, Japan. An estimated 90,000 to 166,000 people died within two to four months, and survivors kept getting sick and dying from its effects for decades.",
  dq=B.DQ, justice="Optional extension: downwinders and uranium miners in the American Southwest.",
  target="Earlier bombs ran on chemical reactions, which leave each nucleus unchanged. Little Boy ran on **fission**: a uranium-235 nucleus absorbs a neutron and splits. **Protons plus neutrons are conserved**, and a small loss of mass leaves as energy. The freed neutrons split more nuclei in a **chain reaction**. Heat and blast caused most deaths that day. **Gamma rays and neutrons** also passed through people and **broke DNA** in their cells. Very high doses killed within days to months. At lower doses, wrong repairs led to some cancers years later. The bomb left **radioactive material** behind, but much of it had a **short half-life** and faded fast, so most of the cancers the bomb caused came from the first seconds.",
  s2when="Days 1-2",
  s2notes="- **Teach with care.** Tell students and families ahead of time, offer a private way to step out, and skip photos of the injured or dead\n- Introduce the event with photos, a short video, and a survivor’s account you have previewed\n- List first ideas for each half of the question. Groups draw models with three panels (before, the first minute, years later) and zoom-ins",
  tasks=[
   dict(num=1, days="3", desc="**Same kind of reaction?** Sort six reaction cards by whether the elements change, and compare the energy released."),
   dict(num=2, days="4", desc="**Split or join?** Model fusion and fission with beads and equations, then find the missing mass."),
   dict(num=3, days="5", desc="**One becomes many.** Act out a chain reaction, compare three cases, and try the PhET Nuclear Fission simulation."),
   dict(mid=True, days="6", desc="Revise the first half of the model. Choose a claim about the later cancers: leftover material, or the first seconds?"),
   dict(num=4, days="7", desc="**What gets through?** Use shielding data and a light test to see how distance and concrete lower a dose."),
   dict(num=5, days="8", desc="**What does a dose do?** Break and repair paper DNA strips, then read doses off a distance graph."),
   dict(num=6, days="9", desc="**Following the leftovers.** Build decay chains from barium-141 and krypton-92."),
   dict(num=7, days="10", desc="**How long does it last?** Model half-life with 100 coins and compare which leftovers fade fast."),
   dict(num=8, days="11", desc="**One kilometer away.** Use the model to predict what happened in four places, then check 1945 records."),
   dict(num=9, days="12", desc="**Decades later.** Compare first-seconds and leftover doses with cancer data, and decide which claim fits."),
  ],
  s4when="Day 13", s4notes="- Groups finish their models and do a gallery walk. The class builds the Gotta-Have checklist, with evidence from at least three tasks",
  s5when="Days 14-15", s5notes="- Students write claim, evidence, and reasoning for both halves of the question, then do peer review and revise\n- Return to the survivor’s account: what can we explain now, and what can chemistry not explain?"))
if __name__ == "__main__":
    save(gs); save(lb)
