# MBI social media kit

Images in `assets/img/social/` are hosted for Buffer posts (LinkedIn, Facebook, Instagram).
Buffer reads them from `https://raw.githubusercontent.com/rongray76/modelbasedinquiry/main/assets/img/social/<file>.jpg`
(the www.modelbasedinquiry.com address was not readable by Buffer at first).

Ron approved (Dec 7, 2026) pushing new post images and kit files to this folder only, without asking each time.

## Templates (1080x1080)
- `phenomenon.html`: Phenomenon of the week. Fill `{{PHOTO}}` (local path to a 1280px photo), `{{TITLE}}`, `{{DCI}}`, `{{QUESTION}}`.
- `announcement.html`: text card (logo, colored chip, big Fraunces headline, lead line, four colored items). Copy and edit for books, tools, units, events.
- `base.css`: fonts (Fraunces, Public Sans via `npm i @fontsource/fraunces @fontsource/public-sans`, copy the `files/` woff2s into `fonts/` next to the template), five-color stripe, footer.
- Render: `google-chrome --headless=new --no-sandbox --hide-scrollbars --allow-file-access-from-files --virtual-time-budget=3000 --window-size=1080,1080 --screenshot=out.png file://.../x.html`, then save as JPG quality 90. Always look at the result before posting.
- Stage colors: blue #0b6fc2, magenta #d81159, purple #9f7ce5, yellow #ffb100, green #49ba78. Social justice: magenta on #fdf0f4.

## Schedule and rules
- Two posts a week, Tuesday and Thursday at 3:30 pm Arizona time, on all three channels.
- Slot 1 each week: Phenomenon of the week (from Phenomena ideas, CC0/CC BY photos with credit in caption if required).
- Slot 2 rotates: teaching tool, example unit, a book, Designing with AI, unit template, social justice connection, NSTA Boston (March 17 to 20, 2027; push harder from February).
- No em dashes in any caption or graphic.
- Instagram is a personal profile: posts use schedulingType "notification" (Buffer reminds Ron to post). Captions say "link in bio" instead of a URL.
- Facebook: metadata.facebook.type = "post". Instagram: metadata.instagram {type: "post", shouldShareToFeed: true}.
- Free Buffer plan: max 10 scheduled posts at a time.
- New weekly posts are created as Buffer drafts (saveToDraft) for Ron to approve.
- Skip Dec 24, Dec 25, Dec 31, Jan 1.

## Posted log (file, date, topic)
- 2026-12-10-site-launch.jpg: Thu Dec 10, 2026, new website announcement
- 2026-12-15-wood-frogs.jpg: Tue Dec 15, 2026, Phenomenon of the week: Frozen wood frogs (LS1)
