"""Formation-matchup lab: published principles, board data, and page HTML."""
import html
import json

CHECKED = "23 December 2026"
PATH = "/tactics-lab/formation-matchups/"

PRINCIPLES = [
    {
        "id": "p-low-block",
        "name": "A low block is a deep spell spent on the penalty area",
        "text": "Coaches’ Voice, writing for the Premier League on 24 February 2025, described Liverpool spending much of the second half at Manchester City in a low block: covering spaces, protecting the penalty area, and limiting City even while City had the ball in Liverpool’s half. The same analysis has the full-backs defending narrow, with the wide forwards working back.",
        "source": "Analysis: How Liverpool’s low block nullified Man City",
        "url": "https://www.premierleague.com/en/news/4255951",
        "date": "24 February 2025",
    },
    {
        "id": "p-high-press",
        "name": "A high press has a first defender, not just a high line",
        "text": "The 4-2-3-1 guide says the centre-forward often starts the high press. The No 10 either pushes up to make a flat two, or stays underneath and marks the opposition pivot. Out of possession the same teamsheet can look like a 4-4-2 or a 4-4-1-1.",
        "source": "The 4-2-3-1: football tactics explained",
        "url": "https://www.premierleague.com/en/news/4243785",
        "date": "8 February 2025",
    },
    {
        "id": "p-tuck",
        "name": "The far-side wide player tucks in",
        "text": "In a mid-block, a low block or a high press, the 4-2-3-1 guide says the far-side wide midfielder moves narrow to add a body in the centre. The height of the block changes. The habit of guarding the middle does not.",
        "source": "The 4-2-3-1: football tactics explained",
        "url": "https://www.premierleague.com/en/news/4243785",
        "date": "8 February 2025",
    },
    {
        "id": "p-pivot",
        "name": "A double pivot covers the space in front of the back line",
        "text": "Two deeper central midfielders link the defence to the attack, cover the space ahead of the centre-backs, and give the full-backs licence to go forward. One of the pair can slide across to help a full-back. The other is then alone, and a switch of play can miss both.",
        "source": "The 4-2-3-1: football tactics explained",
        "url": "https://www.premierleague.com/en/news/4243785",
        "date": "8 February 2025",
    },
    {
        "id": "p-isolated-nine",
        "name": "A lone centre-forward can be left short of support",
        "text": "The 4-2-3-1 guide lists isolation as a cost of the single striker: the No 9 is underloaded against two centre-backs, and a double pivot can mean it takes longer for others to arrive. The 4-3-3 notes make the same point when the wide forwards and advanced midfielders do not join.",
        "source": "The 4-2-3-1: football tactics explained",
        "url": "https://www.premierleague.com/en/news/4243785",
        "date": "8 February 2025",
    },
    {
        "id": "p-442",
        "name": "A 4-4-2 is compact, and a midfield three can still overload it",
        "text": "The 4-4-2 guide says the shape can stay compact in a high press, a mid-block or a low block, and that the two centre-forwards occupy both opposing centre-backs. The cost is central: a midfield three can overload the two central midfielders, and one line-breaking pass can take out a flat four.",
        "source": "The 4-4-2: football tactics explained",
        "url": "https://www.premierleague.com/en/news/4243787",
        "date": "20 June 2025",
    },
    {
        "id": "p-451",
        "name": "A 4-5-1 or 4-1-4-1 is a compact block that can still jump",
        "text": "The 4-5-1 guide calls that shape a very effective low or mid-block because of the numbers in central areas, and says it can still press higher. The 4-5-1 is described as a defensive variation of the 4-3-3: the wide players sit closer to the midfield, and the deepest central midfielder is higher than a single pivot. England under Gareth Southgate are named using a 4-1-4-1 or a flatter 4-5-1 without the ball.",
        "source": "The 4-5-1 formation: football tactics explained",
        "url": "https://www.premierleague.com/en/news/4244158",
        "date": "20 June 2025",
    },
    {
        "id": "p-343",
        "name": "A 3-4-3 becomes a back five, and the wing-backs can jump",
        "text": "Out of possession the 3-4-3 guide has the wing-backs dropping into a 5-2-3 or a 5-4-1. When the team presses high, those wing-backs may go as high as the opposition full-backs. The front three try to force play towards the touchline and then crowd it there. The back three covers less width than a back four, so counters can target the wide spaces.",
        "source": "The 3-4-3: football tactics explained",
        "url": "https://www.premierleague.com/en/news/4244194",
        "date": "22 June 2025",
    },
    {
        "id": "p-false-nine",
        "name": "A false nine drops to drag a centre-back out",
        "text": "The 3-4-3 guide describes a striker dropping into midfield to try to drag the opposing centre-backs out of position. If the centre-back follows, a runner can use the space left behind. If the centre-back stays, the dropped forward is an extra body between the lines. The drop needs a runner, or the last line can simply hold.",
        "source": "The 3-4-3: football tactics explained",
        "url": "https://www.premierleague.com/en/news/4244194",
        "date": "22 June 2025",
    },
    {
        "id": "p-433",
        "name": "A 4-3-3 can press with the front three, or drop into a 4-1-4-1",
        "text": "Coaches’ Voice’s 4-3-3 note says three attackers make the shape a natural high press: wingers can start narrow and then force the ball wide, or sit in line with the outer central midfielders to form a 4-1-4-1. The Premier League’s five-point 4-3-3 note adds that the front three must press the build-up, and that inverted wingers leave the full-back room to overlap, at the cost of protection if the ball is lost.",
        "source": "The 4-3-3: football tactics explained / The 4-3-3 formation: five key points",
        "url": "https://www.premierleague.com/en/news/4243812",
        "date": "16 December 2022 / 22 June 2025",
    },
    {
        "id": "p-352",
        "name": "Wing-back height decides whether a 3-5-2 attacks or sits",
        "text": "The 3-5-2 guide draws a line between an attacking version, with high wing-backs who play almost as wingers, and a defensive version, with wing-backs deep in a line of five. High wing-backs can push the opponent back and open space beside the opposing midfield. Deep wing-backs give the opponent room in front of that five. The wing-backs also have to recover when the ball is on the far side.",
        "source": "The 3-5-2: football tactics explained",
        "url": "https://www.premierleague.com/en/news/4244123",
        "date": "11 February 2022",
    },
    {
        "id": "p-counterpress",
        "name": "The moments after a loss are a separate job from the high press",
        "text": "The 3-4-3 guide says a pair of narrow No 10s can counter-press after the ball is lost. The box-midfield guide says the box gives numbers for that same central regain. The 4-3-3 five-point note asks the midfield three to stay close to the ball on a defensive transition and try to win it back quickly. None of those pages treat counter-pressing as another name for standing high.",
        "source": "The 3-4-3, box midfield, and 4-3-3 notes",
        "url": "https://www.premierleague.com/en/news/4244274",
        "date": "22 June 2025",
    },
]

# Our team attacks towards the top of the board (smaller y).
FORMATIONS = {
    "4-3-3": {
        "label": "4-3-3",
        "note": "Back four, a single pivot, two No 8s, two wide forwards and a centre-forward.",
        "players": [
            (1, 50, 128, "GK"), (2, 84, 110, "RB"), (5, 62, 114, "CB"), (4, 38, 114, "CB"), (3, 16, 110, "LB"),
            (6, 50, 92, "DM"), (8, 34, 76, "CM"), (10, 66, 76, "CM"),
            (7, 16, 52, "RW"), (9, 50, 42, "CF"), (11, 84, 52, "LW"),
        ],
    },
    "4-2-3-1": {
        "label": "4-2-3-1",
        "note": "Back four, a double pivot, an attacking three and a lone centre-forward.",
        "players": [
            (1, 50, 128, "GK"), (2, 84, 110, "RB"), (5, 62, 114, "CB"), (4, 38, 114, "CB"), (3, 16, 110, "LB"),
            (6, 38, 92, "DM"), (8, 62, 92, "DM"),
            (7, 16, 66, "RW"), (10, 50, 62, "AM"), (11, 84, 66, "LW"),
            (9, 50, 42, "CF"),
        ],
    },
    "4-4-2": {
        "label": "4-4-2",
        "note": "Three flat lines: four defenders, four midfielders, two centre-forwards.",
        "players": [
            (1, 50, 128, "GK"), (2, 84, 110, "RB"), (5, 62, 114, "CB"), (4, 38, 114, "CB"), (3, 16, 110, "LB"),
            (7, 16, 80, "RM"), (8, 38, 84, "CM"), (6, 62, 84, "CM"), (11, 84, 80, "LM"),
            (9, 38, 48, "CF"), (10, 62, 48, "CF"),
        ],
    },
    "3-5-2": {
        "label": "3-5-2",
        "note": "Three centre-backs, two wing-backs, three central midfielders, two strikers.",
        "players": [
            (1, 50, 128, "GK"), (4, 32, 114, "CB"), (5, 50, 116, "CB"), (6, 68, 114, "CB"),
            (2, 88, 86, "RWB"), (3, 12, 86, "LWB"),
            (8, 34, 76, "CM"), (10, 50, 70, "CM"), (7, 66, 76, "CM"),
            (9, 38, 46, "CF"), (11, 62, 46, "CF"),
        ],
    },
    "3-4-3": {
        "label": "3-4-3",
        "note": "Three centre-backs, a double pivot, two wing-backs and a front three.",
        "players": [
            (1, 50, 128, "GK"), (4, 32, 114, "CB"), (5, 50, 116, "CB"), (6, 68, 114, "CB"),
            (2, 88, 84, "RWB"), (3, 12, 84, "LWB"),
            (8, 40, 78, "DM"), (10, 60, 78, "DM"),
            (7, 22, 50, "RW"), (9, 50, 40, "CF"), (11, 78, 50, "LW"),
        ],
    },
    "4-1-4-1": {
        "label": "4-1-4-1",
        "note": "Back four, one pivot, a midfield four and a lone centre-forward.",
        "players": [
            (1, 50, 128, "GK"), (2, 84, 110, "RB"), (5, 62, 114, "CB"), (4, 38, 114, "CB"), (3, 16, 110, "LB"),
            (6, 50, 96, "DM"),
            (7, 16, 76, "RM"), (8, 38, 78, "CM"), (10, 62, 78, "CM"), (11, 84, 76, "LM"),
            (9, 50, 46, "CF"),
        ],
    },
}

SITUATIONS = {
    "protect": {
        "label": "Protect a lead",
        "slug": "protect-a-lead",
        "note": "Your side is ahead. The other team is likely to push players forward. The first job is the space around your own box, not a prettier attacking shape.",
        "opponent": "4-3-3",
        "opp_shift": 8,
        "our_shift": 6,
    },
    "chase": {
        "label": "Chase a goal",
        "slug": "chase-a-goal",
        "note": "Your side is behind. You need more bodies nearer their goal, and you have to decide how many players stay behind the ball.",
        "opponent": "4-5-1",
        "opp_shift": -10,
        "our_shift": -6,
    },
    "low-block": {
        "label": "Face a low block",
        "slug": "face-a-low-block",
        "note": "The other team is defending deep and close to its own box. Circulating the ball in front of that block is not the same as creating a chance.",
        "opponent": "4-5-1",
        "opp_shift": -14,
        "our_shift": -4,
    },
    "high-press": {
        "label": "Face a high press",
        "slug": "face-a-high-press",
        "note": "The other team is trying to win the ball near your goal. The first passes, and the player who receives them, decide whether you play through or go long.",
        "opponent": "4-3-3",
        "opp_shift": 12,
        "our_shift": 4,
    },
}

# Opponent shapes use the same numbering, then mirrored onto the top half.
OPP_SHAPES = {
    "4-3-3": FORMATIONS["4-3-3"]["players"],
    "4-5-1": [
        (1, 50, 128, "GK"), (2, 84, 110, "RB"), (5, 62, 114, "CB"), (4, 38, 114, "CB"), (3, 16, 110, "LB"),
        (6, 50, 88, "CM"), (8, 36, 86, "CM"), (10, 64, 86, "CM"),
        (7, 18, 84, "RM"), (11, 82, 84, "LM"),
        (9, 50, 58, "CF"),
    ],
}


def _opt(oid, title, why, tradeoff, principle, moves):
    return {
        "id": oid,
        "title": title,
        "why": why,
        "tradeoff": tradeoff,
        "principle": principle,
        "moves": {str(k): v for k, v in moves.items()},
    }


# Situation-specific movements. Coordinates are on the same 100×140 board as FORMATIONS.
MATCHUPS = {
    "4-3-3|protect": [
        _opt("drop-wingers", "Drop the wide forwards into a 4-1-4-1",
             "The 4-3-3 note says the wingers can sit in line with the outer central midfielders and make a 4-1-4-1. That puts two extra bodies in the midfield line while you are protecting a lead.",
             "The lone striker is left higher, and the 4-5-1 guide warns that a single forward can be isolated on the counter. You keep the lead more easily than you keep a threat.",
             "p-433", {7: [18, 78], 11: [82, 78], 9: [50, 50]}),
        _opt("narrow-fullbacks", "Keep the full-backs narrow in front of the box",
             "In the Liverpool low-block analysis the full-backs defended narrow, with the wide forwards working back. The same idea fits a 4-3-3 that has just gone ahead: protect the penalty area first.",
             "You give up the wide grass. If the other team switches play quickly, the far full-back has more ground to cover, which is the space the 4-3-3 notes already flag between full-back and winger.",
             "p-low-block", {2: [74, 112], 3: [26, 112], 7: [22, 70], 11: [78, 70]}),
        _opt("leave-outlet", "Leave one wide forward higher as the outlet",
             "Klopp’s compact 4-5-1, in the 4-5-1 guide, still used the wingers as the counter-attacking outlet once the ball was won. One wide forward can stay higher while the rest of the 4-3-3 sits.",
             "That wide player is not helping the full-back. The far side of the block is thinner, and a switch can find the space the compact shape was meant to close.",
             "p-451", {11: [86, 48], 7: [20, 76], 8: [36, 82]}),
    ],
    "4-3-3|chase": [
        _opt("fullbacks-high", "Send both full-backs on, with the wingers inside",
             "The 4-3-3 notes describe inverted wingers leaving the outside for the full-backs, and a front line that can become five. Chasing a goal is the moment that trade is most tempting.",
             "The five-point 4-3-3 note is clear about the cost: less protection when the ball is lost. A clearance can become a counter into the space the full-backs have left.",
             "p-433", {2: [88, 62], 3: [12, 62], 7: [28, 48], 11: [72, 48], 8: [38, 64], 10: [62, 64]}),
        _opt("eight-runs", "Let the No 8s run beyond the centre-forward",
             "The 4-3-3 note puts the two more advanced midfielders in the inside channels, arriving in crossing positions. If the wide forwards stay wide, those runs are how a 4-3-3 fills the box.",
             "Someone has to stay with the pivot. If both No 8s go, the single holder is the only screen in front of the centre-backs.",
             "p-433", {8: [36, 50], 10: [64, 50], 9: [50, 38]}),
        _opt("false-nine", "Drop the centre-forward and run a wide forward beyond",
             "A false nine, in the 3-4-3 guide, drops to drag a centre-back out. From a 4-3-3 the same movement can open a lane for a winger if the centre-back follows.",
             "If the centre-back stays, you have taken your highest player out of the box. The drop only works if someone else attacks the space.",
             "p-false-nine", {9: [50, 62], 7: [22, 38], 11: [78, 40]}),
    ],
    "4-3-3|low-block": [
        _opt("pin-width", "Keep the wingers wide to stretch the last line",
             "The 4-3-3 notes treat width as the way to force a deep full-back to stay home. Against a low block, a winger who holds the touchline can stop the back line becoming a small crowd.",
             "Width without a runner into the box leaves the centre-forward underloaded, which both the 4-3-3 and 4-2-3-1 notes list as a cost of a lone striker.",
             "p-433", {7: [10, 40], 11: [90, 40], 2: [86, 78], 3: [14, 78]}),
        _opt("overlap", "Invert a winger and overlap the full-back",
             "An inverted winger, in the five-point 4-3-3 note, leaves the outside for the full-back and can make a 2v1. Against a packed last line that extra wide runner is a way into the box.",
             "The same note says the lost-ball protection is thinner. A low block that wins the ball can play into the channel the full-back has left.",
             "p-433", {7: [30, 46], 2: [90, 48], 8: [40, 68]}),
        _opt("third-man", "Use the No 8s between the lines, not only in front of the block",
             "A low block is trying to keep bodies in front of the penalty area. The 4-3-3 midfield three can stand at different heights, which the five-point note treats as a way of finding space to progress.",
             "If the No 8s receive with their back to a crowd, you still have to play the next pass. Occupation of the pocket is not a shot.",
             "p-low-block", {8: [36, 58], 10: [64, 58], 6: [50, 80]}),
    ],
    "4-3-3|high-press": [
        _opt("stagger-midfield", "Keep the three midfielders at different heights",
             "The five-point 4-3-3 note asks the goalkeeper and defenders to be patient, draw the press, and find midfielders standing at different heights. The pivot can drop towards the centre-backs to make a spare passing angle.",
             "Patience is not the same as circulating in your own box. If the press locks the near side, someone still has to play the longer ball.",
             "p-433", {6: [50, 104], 8: [32, 86], 10: [68, 80], 4: [34, 116], 5: [66, 116]}),
        _opt("front-three-press", "Meet their press with your own front three",
             "A 4-3-3 is described as a good high-pressing shape because three attackers can jump on the back line. If they press you, you can press them on the next regain rather than only playing out.",
             "The same notes say the first line of a 4-3-3 press can be bypassed. If the jump fails, the midfield three have to shuffle across a wide pitch.",
             "p-433", {7: [22, 36], 9: [50, 28], 11: [78, 36], 8: [36, 62], 10: [64, 62]}),
        _opt("go-long-nine", "Play longer into the centre-forward and run beyond",
             "When the short pass is the one the press wants, a longer ball into the No 9 is a way out. The 4-3-3 note has the centre-forward pinning a centre-back and runners attacking the space that creates.",
             "A lone striker contesting two centre-backs is the isolation both formation notes describe. The second ball only helps if a No 8 or a winger is close enough to arrive.",
             "p-isolated-nine", {9: [50, 34], 7: [24, 44], 11: [76, 44], 8: [40, 58]}),
    ],
    "4-2-3-1|protect": [
        _opt("screen-middle", "Narrow the attacking three and screen the middle",
             "The 4-2-3-1 guide says the attacking midfield three and the centre-forward narrow and screen central spaces in a mid or low block. Protecting a lead is a reason to use that habit.",
             "The wide areas are then the full-backs’ problem. A switch of play can arrive before the far wide player has recovered.",
             "p-tuck", {7: [28, 74], 11: [72, 74], 10: [50, 70], 9: [50, 52]}),
        _opt("pivot-holds", "Keep both pivots in front of the centre-backs",
             "The double pivot is there to cover the space ahead of the back four and to survive defensive transitions. Ahead in the match, that cover is the point of picking two holders.",
             "The 4-2-3-1 guide also says the pair can slow the counter, because it takes longer for others to join the attack. You may keep the ball less often in their half.",
             "p-pivot", {6: [40, 96], 8: [60, 96], 2: [78, 112], 3: [22, 112]}),
        _opt("one-jumps", "Let one pivot jump, and leave the other screening",
             "The same guide allows one of the double pivot to step forward in a transition or to support a press. Protecting a lead does not require both holders to stand on the same line all afternoon.",
             "When one slides across, the other is alone. A switch can bypass both, which is the hole the guide already names.",
             "p-pivot", {6: [34, 84], 8: [62, 98], 7: [24, 70]}),
    ],
    "4-2-3-1|chase": [
        _opt("both-fullbacks", "Push both full-backs, and trust the double pivot",
             "The 4-2-3-1 guide says the pair behind the ball are what allow both full-backs to go forward together. Chasing a goal is the situation that asks for that width.",
             "If both full-backs are high, a counter can target the wide spaces. One pivot covering one side still leaves the far side open to a switch.",
             "p-pivot", {2: [90, 58], 3: [10, 58], 7: [22, 50], 11: [78, 50]}),
        _opt("ten-beyond", "Send the No 10 beyond the centre-forward",
             "The guide has the No 9 and No 10 rotating to drag defenders and open central space. A No 10 running beyond is a second body in the box when one goal is not enough.",
             "If the No 10 stays high after the ball is lost, an opposing midfield three can overload the double pivot. The guide lists that as a defensive cost.",
             "p-high-press", {10: [50, 40], 9: [42, 36], 7: [18, 48]}),
        _opt("wide-inside", "Bring the wide attackers inside, onto their stronger foot",
             "Wrong-footed wide players, in the 4-2-3-1 guide, cut inside to threaten the goal more directly. When you need a goal, that is a more central threat than another cross from a standing start.",
             "Someone still has to hold the width, usually a full-back. If the full-back also comes inside, the last line has no reason to stretch.",
             "p-pivot", {7: [32, 50], 11: [68, 50], 2: [88, 64], 3: [12, 64]}),
    ],
    "4-2-3-1|low-block": [
        _opt("overload-pivot", "Use the No 10 between their lines, in front of a packed block",
             "A 4-2-3-1 can overload a midfield two because the No 10 receives between the lines. Against a low block the useful question is whether that No 10 is receiving facing forward or only showing for a bounce pass.",
             "A packed defence can crowd the centre, which is the same warning the box-midfield note gives. Extra players between the lines do not help if the last line never has to turn.",
             "p-low-block", {10: [50, 54], 7: [20, 48], 11: [80, 48], 9: [50, 36]}),
        _opt("switch-far", "Work the near side, then switch to the far wide player",
             "The far-side wide player tucking in is a defensive habit. In possession, the opposite movement is available: keep a wide player high on the far side so a switch has a target.",
             "The switch only works if the double pivot can play it. If both holders are marked, the ball stays on the crowded side.",
             "p-tuck", {11: [88, 46], 7: [22, 58], 6: [36, 86], 8: [58, 88]}),
        _opt("false-nine-4231", "Drop the centre-forward off the last line",
             "The 4-2-3-1 guide records Manchester City using a false nine in 2020/21. Against a low block the drop can pull a centre-back, or it can simply add another passer in a crowd.",
             "Adrian Clarke’s title column, already cited on this site, showed the cost in crosses: a side without a striker attacking the box crossed less. The drop is a swap, not a free extra.",
             "p-false-nine", {9: [50, 58], 10: [42, 46], 7: [18, 38]}),
    ],
    "4-2-3-1|high-press": [
        _opt("nine-starts", "Let the centre-forward start the press, and choose the No 10’s job",
             "The high press in the 4-2-3-1 guide begins with the No 9. The No 10 either joins as a flat two or stays to mark the pivot. Facing a high press, you still have to decide that split on your own first line if you want the ball back quickly.",
             "If the No 10 jumps and the pivot is free, the first press has been played through. If the No 10 stays, the first line is one player short.",
             "p-high-press", {9: [50, 30], 10: [50, 48], 7: [24, 40], 11: [76, 40]}),
        _opt("pivot-show", "Show for the ball with one pivot, and keep the other connected",
             "The double pivot supports underneath the ball and can drift wide to help a switch. Against a high press, one holder showing while the other stays is a way of offering a pass without emptying the screen.",
             "The holder who shows can be pressed from behind. If the centre-backs will not play into that pressure, the shape has not actually helped.",
             "p-pivot", {6: [32, 100], 8: [58, 94], 4: [36, 116], 5: [64, 116]}),
        _opt("fullback-outlet", "Use a full-back as the free player outside the press",
             "The 4-2-3-1 can become a 4-4-2 or 4-4-1-1 out of possession, with the far wide player tucking in. In possession against a press, a full-back who is not jumped can be the spare man.",
             "A full-back receiving near the touchline can be locked there. The 3-4-3 guide describes that trap from the pressing side: force play wide, then crowd it.",
             "p-343", {2: [90, 100], 7: [78, 78], 8: [64, 90]}),
    ],
    "4-4-2|protect": [
        _opt("flat-compact", "Keep the two banks compact and close together",
             "The 4-4-2 guide says compactness, balance and cover are easy to set in a high press, a mid-block or a low block. Protecting a lead is a reason to keep the distances short.",
             "The same guide says a flat four is vulnerable to one line-breaking pass. Compact is not the same as staggered.",
             "p-442", {7: [20, 86], 8: [38, 88], 6: [62, 88], 11: [80, 86], 9: [40, 62], 10: [60, 62]}),
        _opt("forwards-screen", "Ask the two strikers to screen the pivot, not only the centre-backs",
             "Out of possession the two centre-forwards screen access into the pivot and then press the back line, usually outwards. Ahead in the match, screening first can stop the pass that breaks the midfield.",
             "If both strikers drop onto the pivot, nobody is left high for the clearance. The counter-attacking balance the 4-4-2 is praised for gets thinner.",
             "p-442", {9: [42, 68], 10: [58, 68], 8: [40, 90]}),
        _opt("wide-recover", "Make the wide midfielders recover beside the full-backs",
             "The 4-4-2 guide says deeper wide midfielders are better placed to recover than wide attackers in a 4-3-3, so full-backs are rarely left underloaded. That is useful when a lead makes the wide counter the danger.",
             "Wide midfielders who spend the spell running back are less available as the outlet. The next attack starts later.",
             "p-442", {7: [18, 96], 11: [82, 96], 2: [80, 112], 3: [20, 112]}),
    ],
    "4-4-2|chase": [
        _opt("two-in-box", "Keep both centre-forwards occupying the centre-backs",
             "The attacking point of a 4-4-2, in the guide, is two forwards occupying both centre-backs and attacking crosses. Chasing a goal is a reason to keep that pair high.",
             "Two strikers do not fix a midfield two. If the other team has three central midfielders, you can still see little of the ball.",
             "p-442", {9: [38, 36], 10: [62, 36], 7: [14, 52], 11: [86, 52]}),
        _opt("wide-cross", "Get the wide midfielders to the byline",
             "Wide players in a 4-4-2 attack around the back line to cross, or cut inside. When you need a goal, the byline run is the direct version of that job.",
             "A cross still needs someone attacking it. If one striker has dropped off, the box is thinner than the formation promised.",
             "p-442", {7: [10, 40], 11: [90, 40], 2: [84, 70], 3: [16, 70]}),
        _opt("mid-arrive", "Let one central midfielder arrive as the third runner",
             "The two central midfielders can play deep or as box-to-box runners, and can arrive under the wide players. A late runner is a way of adding a body without taking a striker out of the last line.",
             "If that midfielder goes and the other is left alone, the centre is open. The 4-4-2 is already easy to overload in that zone.",
             "p-442", {8: [42, 52], 6: [60, 86], 9: [36, 40]}),
    ],
    "4-4-2|low-block": [
        _opt("cross-pair", "Cross towards two centre-forwards, not one",
             "Against a deep block the 4-4-2 still has the feature the guide starts with: two forwards who can attack a cross. That is a different problem for a packed box than a lone No 9.",
             "Crossing for the sake of it is not a plan. If the wide midfielder is forced backwards, the two strikers are waiting for a ball that never arrives.",
             "p-442", {7: [12, 44], 11: [88, 44], 9: [40, 34], 10: [60, 34]}),
        _opt("one-drops", "Drop one striker off the last line and run the other beyond",
             "The guide allows a centre-forward to drift or drop to create space for a midfield runner. Against a low block that drop can pull a marker, if the other striker still occupies the line.",
             "If both strikers come short, the last line can step up together. You then have the ball in front of the block and nobody pinning it.",
             "p-442", {9: [44, 56], 10: [62, 36], 8: [38, 64]}),
        _opt("fullback-delay", "Use delayed full-back runs once the midfield is set",
             "Ferguson’s 4-4-2, in the guide, sent full-backs forward mostly on delayed overlaps, after the midfield was covering. Against a low block that delay keeps a rest defence if the cross is cleared.",
             "A delayed run can arrive after the chance has gone. The wide midfielder may have to cross early, with fewer bodies in the box.",
             "p-442", {2: [86, 62], 3: [22, 100], 7: [16, 50]}),
    ],
    "4-4-2|high-press": [
        _opt("curve-press", "Curve the two strikers’ press outwards",
             "The two centre-forwards press the centre-backs and force play away from the middle. Hasenhüttl’s Southampton, in the guide, used that curve with the nearest wide midfielder jumping.",
             "If the ball is switched behind the first jump, the flat midfield has to travel. The 4-4-2’s lack of stagger shows up on that second pass.",
             "p-442", {9: [40, 32], 10: [60, 32], 7: [22, 48], 11: [78, 56]}),
        _opt("mid-set", "Keep the midfield four set before the full-backs jump",
             "The back four stay compact, and full-backs jump to press wide only with cover. Against a high press you are often the side playing out, so the same rule applies in reverse: do not send a full-back until the midfield can cover the space.",
             "A cautious full-back can leave the wide midfielder receiving with a marker tight. Playing out then depends on the two central midfielders finding a free foot.",
             "p-442", {2: [82, 108], 3: [18, 108], 8: [36, 90], 6: [64, 90]}),
        _opt("direct-nine", "Go longer into a striker who can hold the ball",
             "The two forwards can hold the ball and link runners. Against a high press that hold-up is a way of getting the team up the pitch without playing through the first line.",
             "A contested header is not control. If the second ball falls to their midfield three, the 4-4-2 is back in the overload the guide describes.",
             "p-442", {9: [46, 50], 10: [58, 46], 7: [20, 62], 8: [40, 72]}),
    ],
    "3-5-2|protect": [
        _opt("wingbacks-deep", "Drop the wing-backs into a line of five",
             "The 3-5-2 guide says deep wing-backs make a defensive line of five with the centre-backs. Protecting a lead is the situation that line is for.",
             "Deep wing-backs give the opponent room in front of the five. You may defend the box and still spend long spells without the ball.",
             "p-352", {2: [84, 108], 3: [16, 108], 8: [36, 88], 7: [64, 88]}),
        _opt("two-screen", "Keep two midfielders in front of the three centre-backs",
             "The guide says one or two midfielders screening in front of the back three add protection against counters. Ahead in the match, that screen matters more than an extra runner.",
             "If two midfielders sit, the third and the strikers have more ground to cover when the ball is won. The counter starts later.",
             "p-352", {8: [40, 96], 10: [60, 96], 7: [50, 78]}),
        _opt("far-wingback", "Make the far wing-back recover when the ball is switched",
             "A wing-back must regain position when the ball is on the opposite side. In a lead, the goal often comes from the switch that finds the unrecovered wing-back.",
             "A wing-back sprinting back is not providing width for the next attack. The 3-5-2 already asks those two players for the longest distances.",
             "p-352", {2: [80, 100], 3: [18, 92], 6: [66, 114]}),
    ],
    "3-5-2|chase": [
        _opt("wingbacks-high", "Push both wing-backs high, almost as wingers",
             "High wing-backs give the 3-5-2 an attacking character and can force the opponent deeper, opening space beside the opposing midfield. Chasing a goal is the moment to use that height.",
             "The back three then covers less width. The 3-4-3 guide, a cousin of this shape, says counters can target the wide spaces a back three leaves.",
             "p-352", {2: [90, 48], 3: [10, 48], 9: [40, 36], 11: [60, 36]}),
        _opt("inside-numbers", "Keep three midfielders between the lines",
             "Three central midfielders, with the wing-backs and two strikers, can put numbers between the lines. Movement there forces defenders to decide whether to track or hold the zone.",
             "If those midfielders stand on the same line as the markers, the extra bodies do not create a free player. Occupation without movement is easy to mark.",
             "p-352", {8: [34, 58], 10: [50, 52], 7: [66, 58]}),
        _opt("two-strikers", "Keep both strikers high for the second ball",
             "Two strikers can contest a direct ball or attack the space, with midfielders arriving for knockdowns. When you need a goal, that pair is the 3-5-2’s most direct route.",
             "Direct play without support becomes a duel. The guide wants wing-backs and midfielders close enough to take the lay-off.",
             "p-352", {9: [40, 34], 11: [60, 34], 10: [50, 50], 2: [86, 56]}),
    ],
    "3-5-2|low-block": [
        _opt("stretch-five", "Use high wing-backs to stretch a deep back line",
             "High wing-backs can push a defence back and create space on the sides of the opposing midfield. Against a low block that stretch is more useful than another pass in front of the crowd.",
             "If the wing-backs cross into a box with only two strikers and no arriving midfielder, the low block can clear the first ball and reset.",
             "p-352", {2: [92, 42], 3: [8, 42], 8: [32, 60], 7: [68, 60]}),
        _opt("attract-markers", "Move the inside players to pull markers off the ball carrier",
             "The 3-5-2 guide asks players to take positions that attract markers away from the carrier, so the receiver has time. Against a low block that is how a spare player appears.",
             "If the marker refuses to follow, the runner has moved and the carrier is still crowded. The movement has to be believed.",
             "p-352", {10: [50, 48], 8: [30, 56], 7: [70, 62], 9: [42, 38]}),
        _opt("wide-cb", "Let a wide centre-back carry into midfield",
             "With wing-backs high, a back three can step forward. The 3-4-3 guide, describing a related back three, has the wider centre-backs driving inside the wing-backs. The same carry can break a first line that is set for midfielders.",
             "A centre-back who carries and loses the ball has left the back line. Against a low block that is less dangerous than against a high press, but the space behind the carry is still real.",
             "p-343", {4: [28, 96], 5: [50, 112], 6: [70, 100], 3: [12, 70]}),
    ],
    "3-5-2|high-press": [
        _opt("plus-keeper", "Use the back three, and the goalkeeper, to outnumber the first press",
             "The 3-5-2 guide says a back three is hard to press with three opponents, and the goalkeeper can make it four against three. Facing a high press, that spare player is the point of the shape.",
             "A spare centre-back still has to pass. If the wing-backs are marked and the midfield is screened, the spare player only has a longer ball.",
             "p-352", {4: [28, 116], 5: [50, 118], 6: [72, 116], 1: [50, 130], 10: [50, 86]}),
        _opt("wingback-press", "Ask the near wing-back to jump if they build outside",
             "When defending, the 3-5-2 wing-back must be first to press if the opponent builds on the outside. The same player is your outlet if you win it.",
             "A wing-back who jumps and misses leaves the wide centre-back exposed. The other two centre-backs have to shuffle across, which the guide treats as a condition of the aggressive step.",
             "p-352", {2: [86, 70], 6: [70, 108], 5: [52, 114]}),
        _opt("funnel-wide", "Funnel their build-up towards a flank",
             "With two strikers and three midfielders the guide describes a funnel that forces play outside, where a wing-back can jump. Facing a high press, you can use the same idea on the next regain.",
             "If the funnel is late, the opponent plays through the middle and your wing-backs are still wide. The trap needs the inside players set first.",
             "p-352", {9: [42, 40], 11: [58, 40], 8: [36, 64], 7: [64, 64], 3: [16, 78]}),
    ],
    "3-4-3|protect": [
        _opt("back-five", "Drop the wing-backs and defend as a five",
             "The 3-4-3 guide is explicit: out of possession the shape becomes a 5-2-3 or a 5-4-1. Protecting a lead is a reason to make that change early, not after the first wide overload.",
             "A back five can still be stretched by a switch. The wing-back who has just attacked is the player most likely to be late.",
             "p-343", {2: [84, 108], 3: [16, 108], 8: [42, 90], 10: [58, 90]}),
        _opt("pivot-cover", "Keep the double pivot connected while the wing-backs recover",
             "The pair in front of the back three have to stay connected to the defence, especially while the wing-backs are running back. That is the cover if the first press or the first counter is beaten.",
             "Two holders who never leave that screen will not support the next attack. You protect the lead and offer little threat.",
             "p-343", {8: [40, 96], 10: [60, 96], 7: [24, 64], 11: [76, 64]}),
        _opt("front-screen", "Ask the front three to screen passes into midfield",
             "The front three can screen passes into midfield rather than always pressing the goalkeeper. Ahead in the match, screening can be enough if the block behind is set.",
             "A screen that is too passive lets the opponent pick the pass. The guide’s high press is the more aggressive choice, and it costs more running.",
             "p-343", {7: [28, 58], 9: [50, 52], 11: [72, 58]}),
    ],
    "3-4-3|chase": [
        _opt("front-five", "Make a front five with the wing-backs",
             "Wing-backs joining the attack create a wide front five that stretches the last line and can open central space. Chasing a goal is the situation that front five is built for.",
             "The physical demand on the wing-backs is already listed as a disadvantage. Asking them to attack and then recover, repeatedly, is the cost of the extra width.",
             "p-343", {2: [90, 46], 3: [10, 46], 7: [28, 40], 11: [72, 40], 9: [50, 32]}),
        _opt("narrow-tens", "Use two No 10s close to the centre-forward",
             "A narrow front three, sometimes called a 3-4-2-1, puts two No 10s near the striker. Those two can combine in the box and counter-press if the ball is lost.",
             "Width then depends entirely on the wing-backs. If a wing-back is doubled, the narrow three can be marked in a small central space.",
             "p-343", {7: [36, 48], 11: [64, 48], 9: [50, 36], 2: [88, 58]}),
        _opt("false-nine-343", "Drop the centre-forward and send the wide forwards inside",
             "The 3-4-3 guide’s third front-line option is a false nine, with the wide players attacking centrally. That can drag a centre-back and free a runner.",
             "If nobody runs beyond the drop, the last line holds and the false nine is just another midfielder. The movement needs a runner.",
             "p-false-nine", {9: [50, 58], 7: [30, 38], 11: [70, 38]}),
    ],
    "3-4-3|low-block": [
        _opt("stretch-last", "Stretch the last line with wing-backs and wide forwards",
             "Wide forwards can pin full-backs deep, and wing-backs can overlap or underlap. Against a low block that stretch is how a 3-4-3 stops the defence becoming a crowd.",
             "A stretched last line still has to be attacked. Crosses into two narrow No 10s can work; crosses into an empty box do not.",
             "p-343", {2: [92, 44], 3: [8, 44], 7: [22, 38], 11: [78, 38]}),
        _opt("underlap", "Underlap from wing-back while the wide forward holds the width",
             "The guide has wing-backs making delayed underlapping runs to support the centre-forward and take defenders away from the wide player. Against a set block that run can arrive unmarked.",
             "An underlap leaves the touchline empty for a moment. If the ball is lost, the wide recovery is longer.",
             "p-343", {2: [74, 46], 7: [12, 42], 9: [48, 36], 10: [58, 64]}),
        _opt("cb-carry", "Let a wide centre-back carry, because the pivot pair leaves room",
             "With only two central midfielders, the wider centre-backs often have space to dribble and can be the players who find the front three. Against a low block that carry can break the first line of the block.",
             "The back three already covers less width. A centre-back who carries and is tackled has left a hole a counter can use.",
             "p-343", {4: [26, 94], 6: [72, 108], 3: [14, 72], 8: [42, 80]}),
    ],
    "3-4-3|high-press": [
        _opt("wb-jump", "Jump the wing-backs as high as their full-backs",
             "When a 3-4-3 presses high, the wing-backs may go as high as the opposition full-backs. Facing a high press, you can use the same jump on the regain, or you can keep them deeper to help play out.",
             "A wing-back who jumps and is beaten leaves the wide centre-back in a large space. The back three has to slide, and it covers less ground than a four.",
             "p-343", {2: [88, 58], 3: [12, 58], 7: [26, 36], 11: [74, 36], 9: [50, 28]}),
        _opt("lock-touchline", "Force their first pass wide, then crowd the touchline",
             "The front three often press to force play wide and then lock it by the touchline. That is a way of winning the ball back without playing through their press first.",
             "If the lock fails, the ball is already wide and your far wing-back has to travel. The 3-4-3 is vulnerable in those wide recovery runs.",
             "p-343", {7: [18, 34], 9: [40, 30], 11: [70, 42], 2: [84, 62]}),
        _opt("pivot-out", "Play into a pivot who has dropped beside the centre-backs",
             "The double pivot connects the back three to the wing-backs and the front three. Against a high press, one pivot dropping can offer a free foot if the front three are jumped.",
             "A pivot who drops into the back line is not screening the space in front of it. The other holder is then alone if the first pass is intercepted.",
             "p-pivot", {8: [36, 104], 10: [60, 88], 5: [50, 118], 4: [30, 114]}),
    ],
    "4-1-4-1|protect": [
        _opt("stay-flat", "Keep the midfield four flat and close to the pivot",
             "The 4-5-1 guide describes a flatter midfield five, with the deepest central midfielder higher than a 4-3-3 pivot. A 4-1-4-1 keeps that pivot deeper and still uses the four in front as a screen. Protecting a lead suits that screen.",
             "A flat four can be played through with one vertical pass, the same weakness the 4-4-2 guide names. The pivot is the player who has to clean that up.",
             "p-451", {7: [18, 82], 8: [38, 84], 10: [62, 84], 11: [82, 82], 6: [50, 98]}),
        _opt("wide-recover", "Make the wide midfielders recover to help the full-backs",
             "Howe’s 4-5-1, in the guide, used the wide midfielders to stop the full-backs being overloaded. A 4-1-4-1 protecting a lead needs the same recovery, especially against a fast winger.",
             "Wide midfielders who recover all the way become less useful as counter outlets. The lone striker is then even more isolated.",
             "p-451", {7: [16, 96], 11: [84, 96], 2: [80, 112], 3: [20, 112]}),
        _opt("nine-screens", "Drop the centre-forward to screen the pivot, not to chase centre-backs",
             "The 4-5-1 centre-forward can drop and screen access into the opposition pivot, letting the midfield form a zonal block. Ahead in the match, that screen can matter more than a high press.",
             "A striker who screens is not stretching the last line. If you win the ball, the first pass forward has no high target.",
             "p-451", {9: [50, 64], 8: [40, 80], 10: [60, 80]}),
    ],
    "4-1-4-1|chase": [
        _opt("eights-up", "Push the two central midfielders up around the striker",
             "Southgate’s England, in the 4-5-1 guide, could send the No 8s up around Kane once the pivot jumped. Chasing a goal, those two runs are how a 4-1-4-1 becomes a front three.",
             "If both No 8s go, the pivot and the wide midfielders are the rest of the midfield. A lost ball leaves the centre thin.",
             "p-451", {8: [38, 52], 10: [62, 52], 9: [50, 38], 6: [50, 88]}),
        _opt("wide-high", "Send the wide midfielders high as the first outlets",
             "The wide players in a 4-5-1 are often the main counter-attacking outlet, running in behind or carrying the ball. When you need a goal they can start higher, closer to a 4-3-3.",
             "High wide players recover more slowly. The full-backs then face the 1v1 the compact shape was meant to avoid.",
             "p-451", {7: [14, 48], 11: [86, 48], 2: [82, 78], 3: [18, 78]}),
        _opt("pivot-jumps", "Let the pivot jump, and ask a No 8 to cover",
             "Rice, as England’s pivot, often jumped, and the No 8s pushed on. A 4-1-4-1 chasing a goal can use that jump to arrive in the box with an extra midfielder.",
             "The jump only works if someone fills the pivot space. If nobody does, the pass into the hole in front of the centre-backs is on.",
             "p-451", {6: [50, 70], 8: [36, 86], 10: [64, 54], 9: [48, 36]}),
    ],
    "4-1-4-1|low-block": [
        _opt("between-lines", "Get a central midfielder between their midfield and defence",
             "A 4-1-4-1 can struggle to dominate the ball because the midfield is relatively flat. Against a low block, one central midfielder stepping between the lines is a way of staggering the shape.",
             "The player who steps up leaves a gap beside the pivot. If the ball is lost, the low block’s first pass can find that gap.",
             "p-451", {8: [40, 58], 10: [60, 78], 9: [50, 40], 7: [16, 50]}),
        _opt("fullback-width", "Use a full-back for width if the wide midfielder comes inside",
             "Full-backs can support outside when the wide midfielder drives infield, or move inside themselves to free a No 8. Against a low block the outside full-back is a way of stretching a packed last line.",
             "A full-back high against a low block is usually safe until the clearance. The danger is the first counter into the space behind that full-back.",
             "p-451", {7: [28, 52], 2: [90, 56], 11: [84, 60], 3: [16, 100]}),
        _opt("switch-and-cross", "Switch to the far wide midfielder and cross",
             "The 4-5-1 wide players provide crosses for the centre-forward and for midfield runners. Against a low block a switch can find the far wide player before the block has shuffled across.",
             "The lone striker attacking a cross is often outnumbered. A No 8 has to arrive, which is the support run the guide says a counter needs.",
             "p-isolated-nine", {11: [88, 44], 7: [20, 62], 9: [50, 36], 10: [62, 50]}),
    ],
    "4-1-4-1|high-press": [
        _opt("pivot-draws", "Let the pivot receive in front of the centre-backs and draw a presser",
             "A 4-1-4-1 already has a spare central midfielder compared with a flat 4-4-2. Facing a high press, that pivot can show between or beside the centre-backs and offer a first pass.",
             "If the pivot is marked from behind, showing for the ball is an invitation to lose it in a dangerous place. The centre-backs need a second option.",
             "p-451", {6: [50, 108], 4: [36, 116], 5: [64, 116], 8: [34, 88]}),
        _opt("jump-together", "Jump the midfield four with the striker, as a press",
             "The 4-5-1 can quickly become a higher press. Howe’s side jumped with the wide players and the midfield supporting wide regains. Facing a high press, you can answer by pressing the next build-up rather than only surviving yours.",
             "A jump that is not together leaves a free player between the lines. The 4-1-4-1’s cover depends on the four and the pivot moving as a unit.",
             "p-451", {9: [50, 32], 7: [20, 44], 11: [80, 44], 8: [38, 58], 10: [62, 58], 6: [50, 78]}),
        _opt("fullback-free", "Find the full-back outside the first line of the press",
             "Full-backs in this shape can be the short option, or they can step inside. Against a high press the unmarked full-back is often the free player, if the wide midfielder has pulled a marker inside.",
             "A full-back on the touchline can be locked there. Playing out then needs a bounce pass back inside, which the press is waiting for.",
             "p-tuck", {2: [90, 104], 7: [74, 80], 5: [64, 114], 6: [52, 96]}),
    ],
}


def principle_map():
    return {p["id"]: p for p in PRINCIPLES}


def payload():
    formations = {}
    for key, val in FORMATIONS.items():
        formations[key] = {
            "label": val["label"],
            "note": val["note"],
            "players": [{"n": n, "x": x, "y": y, "role": role} for n, x, y, role in val["players"]],
        }
    situations = {}
    for key, val in SITUATIONS.items():
        situations[key] = {
            "label": val["label"],
            "slug": val["slug"],
            "note": val["note"],
            "opponent": val["opponent"],
            "oppShift": val["opp_shift"],
            "ourShift": val["our_shift"],
        }
    opp = {}
    for key, players in OPP_SHAPES.items():
        opp[key] = [{"n": n, "x": x, "y": y, "role": role} for n, x, y, role in players]
    matchups = {}
    for key, options in MATCHUPS.items():
        matchups[key] = options
    return {
        "checked": CHECKED,
        "formations": formations,
        "situations": situations,
        "opponents": opp,
        "matchups": matchups,
        "principles": {p["id"]: p for p in PRINCIPLES},
        "order": {
            "formations": list(FORMATIONS),
            "situations": list(SITUATIONS),
        },
    }


def _principle_html():
    items = []
    for i, p in enumerate(PRINCIPLES, 1):
        items.append(
            f'<li id="{html.escape(p["id"])}"><strong>{html.escape(p["name"])}.</strong> '
            f'{html.escape(p["text"])} '
            f'<a href="{html.escape(p["url"])}" rel="noopener">{html.escape(p["source"])}</a>'
            f' ({html.escape(p["date"])}).</li>'
        )
    return "<ol class=\"principles\">" + "".join(items) + "</ol>"


def _noscript_matchups():
    pmap = principle_map()
    blocks = []
    for fkey, fval in FORMATIONS.items():
        for skey, sval in SITUATIONS.items():
            opts = MATCHUPS[f"{fkey}|{skey}"]
            lis = []
            for opt in opts:
                pr = pmap[opt["principle"]]
                lis.append(
                    f'<li><strong>{html.escape(opt["title"])}.</strong> '
                    f'{html.escape(opt["why"])} '
                    f'<em>Tradeoff:</em> {html.escape(opt["tradeoff"])} '
                    f'Principle: <a href="#{html.escape(pr["id"])}">{html.escape(pr["name"])}</a>.</li>'
                )
            blocks.append(
                f'<section class="ns-match" id="ns-{html.escape(fkey)}-{html.escape(skey)}">'
                f'<h3>{html.escape(fval["label"])}, {html.escape(sval["label"].lower())}</h3>'
                f'<p>{html.escape(sval["note"])}</p>'
                f'<ol>{"".join(lis)}</ol></section>'
            )
    return "".join(blocks)


def page_body():
    data = json.dumps(payload(), ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    formation_opts = "".join(
        f'<option value="{html.escape(k)}">{html.escape(v["label"])}</option>' for k, v in FORMATIONS.items()
    )
    situation_opts = "".join(
        f'<option value="{html.escape(k)}">{html.escape(v["label"])}</option>' for k, v in SITUATIONS.items()
    )
    return f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/category/tactics/">Tactics</a> · Formation matchups</nav>
<article class="lab">
<h1>Formation matchups: a tactics board for four match situations</h1>
<p class="meta">By Decide Football · <time datetime="2026-12-23">23 December 2026</time> · Sources checked: {html.escape(CHECKED)}</p>
<p>This is a tactics board for a manager’s next choice, not a preview of Saturday’s teamsheet. Pick one of six formations and one of four match situations. The numbered counters are roles. Drag them, or move the selected counter with the arrow keys. Each situation comes with two or three movements drawn from published coaching notes, and each movement has a cost written next to it.</p>
<p>The notes are the Premier League’s Coaches’ Voice formation guides, one Coaches’ Voice 4-3-3 page, and the league’s February 2025 analysis of Liverpool’s low block at Manchester City. They were opened again on {html.escape(CHECKED)}. Nothing on this board is taken from imagined match footage, and the drawings are not a picture of a real player or a filmed move. Labels used here are also defined in the <a href="/tactics-glossary/">tactics glossary</a>.</p>
<p>The four situations are the ones a head coach actually has to name out loud: <a href="#situations">protect a lead, chase a goal, face a low block, face a high press</a>. The six shapes are 4-3-3, 4-2-3-1, 4-4-2, 3-5-2, 3-4-3 and 4-1-4-1. A teamsheet number is only a starting place. The 4-2-3-1 guide, for example, already has that shape becoming a 4-4-2 or a 4-4-1-1 without the ball.</p>

<section class="lab-board" aria-labelledby="board-h">
<h2 id="board-h">The board</h2>
<p>Navy counters are your side, attacking towards the top. The other side is shown in rust. Choose a movement to see the suggested shift and the tradeoff. You can still drag any counter afterwards. Click or tab to a counter, then use the arrow keys to nudge it. The address bar updates so the same formation, situation and movement can be shared.</p>
<noscript><p>The counters need JavaScript to drag. The written movements further down this page still cover every formation and situation.</p></noscript>
<form class="lab-controls" id="lab-form">
<p><label for="lab-formation">Formation</label>
<select id="lab-formation" name="formation">{formation_opts}</select></p>
<p><label for="lab-situation">Match situation</label>
<select id="lab-situation" name="situation">{situation_opts}</select></p>
<p><label for="lab-option">Movement</label>
<select id="lab-option" name="option"></select></p>
<p class="lab-actions">
<button type="button" id="lab-reset">Reset counters</button>
<button type="button" id="lab-copy">Copy link</button>
<button type="button" id="lab-svg">Download SVG</button>
<button type="button" id="lab-png">Download PNG</button>
</p>
</form>
<p id="lab-status" class="lab-status" role="status" aria-live="polite"></p>
<div class="lab-stage">
<svg id="lab-pitch" class="lab-pitch" viewBox="0 0 100 140" role="img" aria-labelledby="pitch-title pitch-desc" tabindex="0">
<title id="pitch-title">Interactive formation board</title>
<desc id="pitch-desc">A vertical football pitch with numbered counters for both teams. Drag a counter, or select it and use the arrow keys.</desc>
<defs><marker id="lab-arrowhead" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#1a7f37"/></marker></defs>
<rect x="2" y="2" width="96" height="136" fill="#dcead6" stroke="#1b1f24" stroke-width="0.6"/>
<line x1="2" y1="70" x2="98" y2="70" stroke="#1b1f24" stroke-width="0.4"/>
<circle cx="50" cy="70" r="9" fill="none" stroke="#1b1f24" stroke-width="0.4"/>
<rect x="28" y="2" width="44" height="16" fill="none" stroke="#1b1f24" stroke-width="0.4"/>
<rect x="38" y="2" width="24" height="7" fill="none" stroke="#1b1f24" stroke-width="0.4"/>
<rect x="28" y="122" width="44" height="16" fill="none" stroke="#1b1f24" stroke-width="0.4"/>
<rect x="38" y="131" width="24" height="7" fill="none" stroke="#1b1f24" stroke-width="0.4"/>
<g id="lab-opp"></g>
<g id="lab-our"></g>
<g id="lab-arrows"></g>
</svg>
<div class="lab-copy">
<p id="lab-situation-note"></p>
<div id="lab-options"></div>
</div>
</div>
</section>

<section id="situations">
<h2>The four situations</h2>
<p><strong>Protect a lead.</strong> The other team is likely to push players forward. The useful question is which spaces around your box you will not give away, and whether you still leave one player high enough to be a threat.</p>
<p><strong>Chase a goal.</strong> You need more bodies nearer their goal. Every extra runner is one fewer player behind the ball, which is the trade the 4-3-3 and 4-2-3-1 notes both describe when full-backs go on.</p>
<p><strong>Face a low block.</strong> The other team is defending deep, close to its own penalty area. The <a href="/tactics-glossary/#low-block">low block</a> entry on this site uses the league’s Liverpool analysis for that picture. Circulating the ball in front of the block is not the same as making the last line turn.</p>
<p><strong>Face a high press.</strong> The other team wants the ball near your goal. The <a href="/tactics-glossary/#high-press">high press</a> entry records the 4-2-3-1 version: the centre-forward starts it, and the No 10 either joins or marks the pivot. Your first pass has to beat that first line, or go past it.</p>
</section>

<section id="principles">
<h2>Twelve published principles used on this board</h2>
<p>Each movement on the board points at one of these notes. The wording below is a reading of the linked page, not a new claim about a match we did not see.</p>
{_principle_html()}
</section>

<section id="without-javascript">
<h2>The same choices, without the board</h2>
<p>If the interactive board does not run, the movements are still listed here. Each heading is one formation and one situation. The suggested shifts are the same ones the counters use.</p>
{_noscript_matchups()}
</section>

<aside class="compare">
<h2>Compare with</h2>
<p>A <a href="/news/double-pivot-explained/">double pivot</a> is the pair in front of the defence. A <a href="/news/what-is-a-false-nine/">false nine</a> is a forward leaving the last line. This board is where those two choices sit inside a formation and a match situation.</p>
<p>Check another: the <a href="/tactics-glossary/">tactics glossary</a> · <a href="/category/tactics/">tactics decisions</a> · <a href="/news/arteta-demands-more-chaotic-arsenal-attacks/">Arteta on attacking low blocks</a>.</p>
</aside>

<div class="sources">
<h2>Sources</h2>
<p>These pages were opened on {html.escape(CHECKED)}. Dates are the dates printed on the pages.</p>
<ul>
<li><a href="https://www.premierleague.com/en/news/4255951" rel="noopener">Analysis: How Liverpool’s low block nullified Man City</a> (Premier League / Coaches’ Voice, 24 February 2025)</li>
<li><a href="https://www.premierleague.com/en/news/4243785" rel="noopener">The 4-2-3-1: football tactics explained</a> (Premier League / Coaches’ Voice, 8 February 2025)</li>
<li><a href="https://www.premierleague.com/en/news/4243787" rel="noopener">The 4-4-2: football tactics explained</a> (Premier League / Coaches’ Voice, 20 June 2025)</li>
<li><a href="https://www.premierleague.com/en/news/4244158" rel="noopener">The 4-5-1 formation: football tactics explained</a> (Premier League / Coaches’ Voice, 20 June 2025)</li>
<li><a href="https://www.premierleague.com/en/news/4244194" rel="noopener">The 3-4-3: football tactics explained</a> (Premier League / Coaches’ Voice, 22 June 2025)</li>
<li><a href="https://www.premierleague.com/en/news/4244123" rel="noopener">The 3-5-2: football tactics explained</a> (Premier League / Coaches’ Voice, 11 February 2022)</li>
<li><a href="https://www.premierleague.com/en/news/4243812" rel="noopener">The 4-3-3 formation: five key points</a> (Premier League / Coaches’ Voice, 22 June 2025)</li>
<li><a href="https://learning.coachesvoice.com/cv/4-3-3-football-tactics-explained-formation-liverpool-klopp-barcelona-guardiola/" rel="noopener">The 4-3-3: football tactics explained</a> (Coaches’ Voice, 16 December 2022)</li>
<li><a href="https://www.premierleague.com/en/news/4244274" rel="noopener">Box midfield: football tactics explained</a> (Premier League / Coaches’ Voice, 22 June 2025)</li>
<li><a href="https://www.premierleague.com/en/news/2152504" rel="noopener">How Man City became champions: Changing formations</a> (Adrian Clarke, Premier League, 28 May 2021), cited for the false-nine cost already covered on this site</li>
</ul>
<p>Spotted an error? See our <a href="/editorial-policy/#corrections">corrections policy</a>.</p>
</div>
</article>
<script type="application/json" id="lab-data">{data}</script>
<script src="/assets/tactics-lab.js" defer></script>
'''


def assert_complete():
    assert len(PRINCIPLES) == 12, len(PRINCIPLES)
    assert set(FORMATIONS) == {"4-3-3", "4-2-3-1", "4-4-2", "3-5-2", "3-4-3", "4-1-4-1"}
    assert set(SITUATIONS) == {"protect", "chase", "low-block", "high-press"}
    pids = {p["id"] for p in PRINCIPLES}
    for f in FORMATIONS:
        players = FORMATIONS[f]["players"]
        assert len(players) == 11, f
        assert sorted(n for n, *_ in players) == list(range(1, 12)), f
        for s in SITUATIONS:
            key = f"{f}|{s}"
            opts = MATCHUPS[key]
            assert 2 <= len(opts) <= 3, (key, len(opts))
            ids = [o["id"] for o in opts]
            assert len(ids) == len(set(ids)), key
            for o in opts:
                assert o["principle"] in pids, o
                for n in o["moves"]:
                    assert 1 <= int(n) <= 11, (key, n)
    missing = [f"{f}|{s}" for f in FORMATIONS for s in SITUATIONS if f"{f}|{s}" not in MATCHUPS]
    assert not missing, missing
