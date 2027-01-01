[0.88 --> 6.00]  What's up, everybody? Welcome to the WAN show. Happy Friday. I think it's Friday somewhere.
[6.62 --> 13.00]  We've got a great show lined up for you guys this week. According to many sources, nearly
[13.00 --> 20.68]  70% of known websites use some version of PHP, which had a massive vulnerability exposed
[20.68 --> 25.74]  to this week. So we're going to be talking about how that went for us. Luke and I have
[25.74 --> 30.38]  not touched base on this. So we'll be having yet another classic Linus and Luke have a
[30.38 --> 35.34]  business meeting in the middle of the WAN show when we do that topic. Also, I am in China.
[36.00 --> 43.22]  It is the most insane trip that I have ever done, which I think, you know, Luke is a pretty
[43.22 --> 51.34]  high bar. I've seen it six different hotels in six nights and done five different like
[51.34 --> 59.52]  factory tour slash video things that I hopefully I can even remember what they all were. What
[59.52 --> 60.80]  else we got going on this week?
[61.74 --> 71.86]  Well, bye bye Bioware is one that I'm sad to talk about. But yeah, we'll give her one of
[71.86 --> 78.64]  those. And I don't know, I kind of want to talk about, you know, Linus is trying to trip
[78.64 --> 85.62]  isn't here twice. That's funny. I kind of want to talk about Steam Next Fest as well. Maybe
[85.62 --> 86.92]  it's two gaming topics.
[87.48 --> 89.00]  You mean Steam Slop Fest?
[89.26 --> 94.82]  Yeah, exactly. Yeah, those are my two.
[94.86 --> 95.74]  Let's have a button, Dan.
[96.00 --> 96.74]  You got to do it.
[96.74 --> 96.76]  You got to do it.
[108.64 --> 138.62]  You got to do it.
[138.62 --> 144.24]  Right into our big topic of the week, which is, of course, that on Tuesday this week,
[144.56 --> 151.30]  the PHP Foundation announced an upcoming patch for two critical vulnerabilities that was to
[151.30 --> 156.76]  be released the following day with plans to provide further details on Thursday after those
[156.76 --> 162.48]  patches would be widely distributed. Except for one small problem. Before the patches could
[162.48 --> 167.94]  be released, details of the vulnerabilities were disclosed early on an online forum and things
[167.94 --> 177.18]  quickly accelerated out of hand. The vulnerabilities collectively known as PHP 2 shell impact all web
[177.18 --> 184.24]  servers running PHP 5.4 through 8.5 and could enable, in no particular order, denial of service,
[184.74 --> 191.88]  remote code execution, and data exposure attacks. Restricting file uploads and limiting upload sizes
[191.88 --> 197.64]  can reduce the risk, but only properly updating PHP can eliminate the vulnerability.
[197.82 --> 202.74]  These were independently discovered by Ryan Austin, a researcher at California-based security firm
[202.74 --> 207.62]  Calif and a team of researchers and Alphabet subsidiary, Wiz.
[208.40 --> 216.46]  Austin used OpenAI's GPT 5.6 Sol model to help find it, while Wiz also used Gemini 4 Argonne and their own Wiz
[216.46 --> 222.40]  Atlas in their research. Cloudflare CEO Matthew Price posted to X on Wednesday saying,
[223.12 --> 229.70]  in the 10 hours before PHP 2 shell was publicly announced, we saw thousands of attempts to exploit
[229.70 --> 235.90]  it. That jumped to tens of thousands in the 45 minutes post-announcement, hundreds of thousands
[235.90 --> 247.82]  within two hours, and millions now. That is crazy. I think it's time, Luke, for us to officially say,
[248.38 --> 252.50]  internet's too fast, everybody slow down.
[253.50 --> 255.24]  Stop all the downloading.
[255.24 --> 258.74]  You wouldn't download a car, would you?
[259.44 --> 261.60]  I would say so many times, you don't even understand.
[262.80 --> 263.74]  Yeah, it's...
[263.74 --> 267.20]  Millions. Millions within hours.
[268.78 --> 270.00]  That's crazy.
[270.70 --> 271.54]  I mean, it's...
[272.18 --> 278.36]  This type of stuff was already happening, and now with the ability for people to just kind of vibe code
[278.36 --> 283.14]  bots really quickly, it's just accelerating that type of stuff. But this was already kind of how these
[283.14 --> 288.12]  attacks worked, is people would set up a script for bots to just kind of roam and find potentially
[288.12 --> 293.02]  vulnerable servers and then attack them. So I'm not surprised it was that many.
[293.48 --> 298.12]  I feel like this is something we haven't really talked about that much on WAN Show, though. Just the
[298.12 --> 308.68]  turbocharging of script kitties in the AI age. Because now, without ever even cracking open a coding
[308.68 --> 317.70]  for dummies textbook, literally anyone can just say, hey, I have an LLM without guardrails.
[318.24 --> 320.08]  Here's this new exploit.
[321.84 --> 325.84]  You know, help me use it to benefit in some way.
[326.34 --> 329.08]  Like, it's millions.
[329.08 --> 334.28]  And, like, obviously, some of those are just going to be agents that are acting on behalf
[334.28 --> 340.38]  of a smaller number of actors, right? But we are still almost certainly talking about a
[340.38 --> 348.22]  larger population of script kitty-style hackers than at any other point in history.
[348.92 --> 353.30]  Like, slop kitties, apparently, is the new term.
[353.30 --> 357.86]  says brandonium in floatplane chat. Yeah, that makes sense.
[358.54 --> 361.34]  Yeah, I mean, it's been happening for, like, quite a while now.
[362.58 --> 368.80]  I just, it's yet another thing that I just didn't really, it would not occur to me, Luke,
[369.12 --> 375.38]  to go, oh, wow, a coding LLM. I should use that to exploit vulnerabilities and
[375.38 --> 378.70]  just generally cause mayhem.
[378.70 --> 383.78]  So it's not the kind of thing that I think about. But, yeah, obviously, somebody's doing it.
[385.10 --> 389.22]  Yeah, and I mean, people have been doing it in a defensive manner this entire time as well,
[389.44 --> 395.62]  where, you know, you can kind of red team yourself, where you can be trying to make something
[395.62 --> 401.46]  for the public or for yourself or whatever, and then try to get it to attack it so that
[401.46 --> 404.74]  you can find these types of problems and then solve them preemptively.
[404.74 --> 410.12]  So it's just, I don't know, it's just another tool in the toolkit.
[412.24 --> 417.90]  It's, I'm not trying to diminish it. Like, this was, this whole vulnerability chain was
[417.90 --> 423.80]  found using AI stuff, as far as my understanding goes. The fix was done using AI stuff.
[424.90 --> 429.34]  So vulnerability found using AI stuff. Yeah, exactly.
[429.34 --> 431.16]  Everybody just has giant hammers now.
[431.16 --> 438.14]  Yeah, the way I've been kind of describing it is like everyone, it's, it's, um, everyone's
[438.14 --> 445.46]  gun in the standoff, basically. Um, yeah, I mean, that, that same conversation was kind
[445.46 --> 451.68]  of coming around when, oh, sorry. Um, I left the door open. Sorry. Everyone can hear the
[451.68 --> 454.98]  birds. My bad. They get excited when I project.
[455.12 --> 458.14]  I don't know, man. I kind of missed them. I think you should leave it open.
[458.14 --> 462.72]  You want to, oh, they, nevermind. Sorry. They want the birds on the show. Sorry. Yeah.
[463.30 --> 466.04]  Yeah. It was popping the door back open. All right. Yeah. Yeah.
[466.16 --> 470.80]  They're, they're in a different room. No, we're, we're, we're united. We're united. The birds
[470.80 --> 474.42]  are back. Well, you got chickens and now you're suddenly like super cool with the birds.
[475.40 --> 476.62]  Yeah. Yeah. Brother.
[476.62 --> 481.66]  I don't think they ever objected to the birds. What are you talking about?
[481.70 --> 486.40]  No, that's true. Yeah. I don't think you did. Um, they're just chilling with us.
[486.52 --> 492.20]  They are in a different room, so they, it shouldn't be way too loud, but, um, yeah, like this,
[492.26 --> 496.00]  this was being talked about when, when, uh, there was a conversation, I think we talked about
[496.00 --> 502.90]  on Wancho. I'm not sure, but somebody synthesized a, a, a virus, not, not a, uh, software virus,
[502.90 --> 511.08]  like a biological virus. Um, yeah. Using AI as part of the process. It, it, and I want
[511.08 --> 515.52]  to go way through the whole story and everything. Um, this particular virus was supposed to be
[515.52 --> 518.76]  very helpful. It was supposed to attack bad things that were in your body. Still called
[518.76 --> 523.34]  the virus, but it was supposed to be good for you. Uh, but that conversation propped up
[523.34 --> 526.28]  a bunch of different conversations about like, could this be used for bad, blah, blah, blah,
[526.28 --> 532.70]  blah, blah. And one of the main counter conversations were like, ah, yes, but the people trying to solve
[532.70 --> 539.62]  the problem would also have it, uh, which is just like, uh, yeah.
[540.56 --> 542.02]  Humanity's just gone too far.
[542.54 --> 546.66]  Yeah. But it's, it's effectively the same scenario. Like someone with a bunch of AI stuff
[546.66 --> 552.16]  found a problem. So some other people with a bunch of AI stuff solved the problem. And then
[552.16 --> 557.48]  honestly, a bunch of other people using a bunch of AI stuff implemented fixes to solve the problem.
[557.48 --> 564.32]  Okay. So that, and they all have a plan for like, you know, tackling the, the power and
[564.32 --> 568.58]  fresh water situation, right? We're going to use AI to solve it. Nah, nah.
[568.58 --> 575.58]  You sure? Nah. Cause I think we could, I think we could. Nah. All right. Let's, let me finish
[575.58 --> 580.98]  this topic. Cloudflare did quickly add mitigations to their free and paid web application firewall
[580.98 --> 586.28]  rule sets, but still recommends that all PHP users update as soon as possible. And around the world,
[586.40 --> 591.12]  many government and private sector websites were taken offline while waiting for patches.
[591.12 --> 598.98]  According to many sources, nearly 70% of known websites use some version of PHP. Um, and the
[598.98 --> 603.38]  language is the basis of many major web frameworks, including WordPress, Drupal and MediaWiki, which
[603.38 --> 612.76]  powers Wikipedia. Insane. Um, I'm going to skip a little bit here. An unsung hero in all of
[612.76 --> 620.62]  this is Andre Suri. I'm not even, okay. Uh, dev.suri.org, S-U-R-Y.org and his repository
[620.62 --> 625.26]  there for the last 20 years or so, he has voluntarily maintained and automated Debian and Ubuntu packages
[625.26 --> 630.38]  for PHP versions that no longer get official support, but are still widely relied upon around
[630.38 --> 641.22]  the web. Wow. That's cool. So he was a huge part of helping older versions get the fixes backported
[641.22 --> 648.68]  because the PHP project only actively supports version 8.4 and later and only 8.2 and up get
[648.68 --> 655.86]  security support. That's pretty cool. That's awesome. PHP 2 shell clearly shows how AI and
[655.86 --> 660.84]  LLMs changed the equation when evaluating weaknesses in code. The vulnerable code had been present
[660.84 --> 665.90]  for more than a decade, but turning those weaknesses into working exploits required chaining multiple
[665.90 --> 670.90]  bugs together, accounting for how PHP would allocate and reuse memory across requests over different
[670.90 --> 675.78]  versions of PHP on different platforms. A successful attack that works against one configuration would
[675.78 --> 679.24]  require significant adjustments to work on another and attacks at scale would be difficult.
[679.82 --> 684.28]  AI and LLMs lower the barriers, making vulnerabilities that once seemed impractical to exploit
[684.28 --> 691.40]  and now viable targets. So, uh, Luke, I just wanted to kind of check in and go,
[691.40 --> 701.78]  hey, did we have any PHP related shenanigans this week? Like the forum is usually kind of the redheaded
[701.78 --> 706.88]  stepchild of our development projects. Usually the problem. We have a couple of PHP things. We are
[706.88 --> 714.20]  predominantly a JavaScript outfit, but you know, when you're hosting a bunch of stuff that you didn't
[714.20 --> 723.12]  necessarily make, it's going to end up in there. Um, uh, but our, our, our IT peeps are the first way that I
[723.12 --> 727.44]  heard about this. I got messaged this from like a bajillion people, but the IT people were the first
[727.44 --> 734.38]  people to message it. Uh, and we're, we're on it right away. So it was, uh, swept up and taken care of
[734.38 --> 742.86]  quickly. All right. Yeah. Not, not really a ton to talk about. Good job. IT team. The same people
[742.86 --> 749.04]  that responded to the, like, why float plane stream? No work. Um, the same people that responded to that.
[749.04 --> 756.18]  Um, so yeah, Jonathan, AJ, thank you. Good job. Heck yeah. Okay. Shout out those guys. I'm glad we
[756.18 --> 761.78]  managed to, you know, not have a remote code execution issue. Uh, all right. Do you want to pick
[761.78 --> 769.18]  another topic? Sure. So I'm just turning you up. Um, let's talk about this one. I saw some people
[769.18 --> 774.18]  in full plane chat being like, they haven't released a good game in forever. And that might be, I mean,
[774.18 --> 781.04]  kind of true, but I'm still sad. Uh, EA is shutting down Bioware and cutting around 400 jobs across EA
[781.04 --> 786.66]  Bioware, which I think includes not just Bioware. Uh, Bioware is the studio behind Mass Effect,
[786.82 --> 791.76]  Dragon Age, Knightsfield Republic. Oh, and even saying each one of those just makes me very sad.
[791.78 --> 795.96]  Because they're all amazing in their day. Uh, the next Mass Effect game, which was still in early
[795.96 --> 801.00]  development is also being scrapped. Um, EA indicates it's focusing on bigger opportunities,
[801.00 --> 807.52]  but after a $55 billion buyout that saddled the company with substantial debt, the cost cutting
[807.52 --> 815.24]  element of those moves is a little hard to ignore and is for sure the goal. Uh, Bioware confirmed the
[815.24 --> 820.86]  news on Twitter. Thank you to fans for years of support. Shortly afterward of Bioware's demise started
[820.86 --> 825.10]  circulating a trailer of the next Mass Effect game, Mass Effect Universe leaked on Reddit,
[825.10 --> 830.50]  which is, oh man, that makes so much sense. I can imagine a lot of people would, would do that if
[830.50 --> 836.16]  they were in that case. The trailer shows an N7 clad ex-military character and a sorry encounter
[836.16 --> 842.56]  and some squad combat. Um, Nathan, the writer of this liked the, the vibes. The footage was confirmed
[842.56 --> 848.76]  as authentic, though it uses pre-production assets. Don't worry everyone. Apparently Amazon's
[848.76 --> 853.88]  Mass Effect TV show is apparently still alive, so the studio can die, but they can still make some,
[853.88 --> 859.26]  uh, pay to subscribe videos about it. Uh, according to IGN, the series remains in development despite
[859.26 --> 864.48]  Bioware's closure. I'm going to go out on a limb here and say that I think this is, uh, Nathan talking.
[864.68 --> 869.16]  I'm going to go out on a limb here and say that I think most people would prefer the new game as of
[869.16 --> 874.14]  the show. That's probably true, but then you also see how well Fallout's doing and it's,
[874.14 --> 879.66]  who knows. Um, although a lot of the Fallout viewers might be from Fallout Shelter, the mobile
[879.66 --> 883.76]  game, and that also makes me sad. Just a lot of things in this thread that make me sad. Um,
[883.86 --> 891.18]  EA says it'll keep investing in Battlefield, Apex Legends, Star Wars Jedi, Jedi, Jedi, Star Wars Jedi 3.
[891.34 --> 897.26]  Okay, I didn't know that. Uh, Marvel's Iron Man, its annual sports games, of course. Um,
[897.26 --> 906.38]  and a new open world football project. What's an open world football project? I don't have a single clue.
[907.58 --> 913.98]  Okay. Do you have to like walk home after practice or something? You know what?
[915.82 --> 924.02]  I'll, I'll, I'll, I'll, I'll like athlete role-playing game might actually go pretty hard.
[924.02 --> 930.26]  Um, I really liked this. This is, this one's much more like comical and satirical, but I've talked
[930.26 --> 937.46]  about it on Wancho before. I really liked a game called, um, golf story and it was like a golf RPG
[937.46 --> 943.94]  and you had to do things off course and, and whatnot. Um, I actually thought it was really cool,
[943.94 --> 949.94]  but like a more serious one or, or at least not like, you know, pixel animated comedy kind of game
[949.94 --> 953.78]  could be, could be interesting. I just, I've, I don't think I've ever heard of something like
[953.78 --> 960.82]  that before. I want a real blitz back. Um, blitz was really fun, but anyways, uh, on top of that
[960.82 --> 965.14]  stuff, a new shooters in development for respawn and, and, and dice, as far as my, my understanding
[965.14 --> 969.14]  goes, they're working on this together. It's reportedly likely Star Wars Battlefront 3.
[969.14 --> 974.82]  Uh, meanwhile, the Sims team is apparently being redirected from one Sims project to another.
[974.82 --> 979.14]  Um, and the skate team is sticking around, but getting cuts. Um,
[982.34 --> 986.42]  man, it must be interesting being the skate team right now, watching everyone vibe code your game
[986.42 --> 995.78]  into every single other game. Um, it must be weird being any company where you get a massive buyout
[996.34 --> 1004.66]  and for some reason you end up with a bunch of debt. Like I just, I am, I, it's, it's so bizarre.
[1005.38 --> 1012.50]  Watching people who have the knowledge and the connections to do this kind of financial
[1012.50 --> 1019.70]  engineering, falling for it over and over and over again, like, or I shouldn't say falling for it, but
[1019.70 --> 1029.70]  like whoever, whoever is going to get, you know, boned in this, right? We've seen it over and over and
[1029.70 --> 1037.86]  over again. And, and it's like, how could they do this to me a 20th time? Every single time it happens.
[1037.86 --> 1046.50]  I just, I don't really, I don't really understand it. I thought the whole idea was that, you know,
[1046.50 --> 1053.38]  when you get, when you get a buyout, you actually, hash injection that you should be able to use to
[1053.38 --> 1062.10]  like do cool stuff. But these like leveraged buyouts seem like they are explicitly designed
[1062.10 --> 1069.14]  to just destroy the company and then extract everything that it was worth and leave someone
[1069.14 --> 1069.86]  holding the bag.
[1070.66 --> 1080.58]  Yeah. Yeah. I mean, I, I kind of brutal. I, and I honestly, I agree. What's that last Mass Effect
[1080.58 --> 1085.38]  game that came out that was just horrible was an Andromeda or something. I'm pretty sure we trashed
[1085.38 --> 1088.50]  the land show like a ton. Um, I don't know.
[1091.54 --> 1099.62]  Um, but like, yeah, it's, it's, it's been a bit since a lot of those games that I really did love.
[1099.62 --> 1107.70]  Like the first, I think it's the first two Dragon Age games were incredible. Um, and then it just,
[1107.70 --> 1112.74]  I didn't play the second one. The first one was really great. The second one got kind of dumbed
[1112.74 --> 1119.94]  down and that's saying a lot because Dragon Age origins was already pretty dumbed down for like a,
[1119.94 --> 1126.66]  like a, like a D and D based style of game. Like I, I wasn't sure if origins was the first one or not.
[1126.66 --> 1130.02]  So I only the first one that is what I played. I just played origin.
[1130.02 --> 1130.98]  Oh, okay. Yeah.
[1130.98 --> 1139.30]  Origins was really good. Um, but I went back from that and I like tried to play like neverwinter
[1139.30 --> 1144.02]  nights two or like Baldur's gate two or something. And I was like, yo, what is going on here? Like
[1144.02 --> 1151.62]  they're, they are very D and D. Um, like, like you need to have read manuals in order to, to play.
[1151.62 --> 1156.02]  Oh dude, neverwinter's nights nights two is an ancient game to be fair.
[1156.02 --> 1162.42]  Yeah. And it was not, it was not a user friendly transition, but I was like, I enjoyed Dragon Age
[1162.42 --> 1167.06]  origins though. And I, I just like, I wanted more of that and it was like, oh yeah, it's kind of a,
[1167.06 --> 1170.90]  it's kind of a D and D alike. And I was like, oh, okay, well I'm going to go try and find more of
[1170.90 --> 1173.06]  that. And then there really wasn't that.
[1173.06 --> 1180.90]  I feel like the modern more of that is Baldur's gate, um, Baldur's gate three, but yeah, mass effect,
[1180.90 --> 1185.14]  the first three, you know, very controversial ending on a third, but the first three were goaded.
[1185.70 --> 1191.30]  Um, nice little Republic obviously, but it's just, yeah, it's been a long time.
[1192.02 --> 1199.62]  Dude. As a, even when I was like a star Wars fanatic, I tried to get into KOTOR and I couldn't,
[1199.62 --> 1204.66]  and this is coming from someone who played the entirety of the Phantom Menace video game.
[1204.66 --> 1210.26]  Like I just, I, I don't know why I couldn't play Knights of the Old Republic.
[1210.26 --> 1215.06]  I'm even an RPG guy. Like I'll play, I'll play Final Fantasy all day. Like I,
[1216.26 --> 1223.70]  oh man, chat is not going to be happy with me about this, but I just, I found that I found the controls
[1223.70 --> 1228.66]  just so wonky and unpleasant to interact with.
[1231.86 --> 1238.50]  Uh, yeah. I mean, going back to it, I've found that the controls have aged very poorly. I never
[1238.50 --> 1242.26]  played it when I was growing up either. And I tried to go back to it and the controls were really
[1242.26 --> 1248.58]  rough. What I ended up doing was I watched a lore video that broke down like what happens in the game
[1248.58 --> 1252.02]  and some of the cinematics and like different things like that. And I was like, okay, cool.
[1252.82 --> 1258.02]  I think I got from it what I'll get from it because yeah, trying to, trying to jump back on KOTOR like
[1258.02 --> 1265.38]  15 years later was not a smooth experience, but I mean, going back into that universe and making a
[1265.38 --> 1273.62]  game of that style, but with like modern controls and UI and all that fun stuff, um, would be really cool.
[1273.62 --> 1284.74]  It just never happened. Honestly, um, it feels a lot like 343, um, where it's just like,
[1286.90 --> 1293.46]  what's happened? What have you, what have you done that was like good in the last incredibly long
[1293.46 --> 1306.18]  amount of time. And, um, yeah, I mean, it really sucks seeing 400 jobs gone, but I'm not surprised.
[1308.74 --> 1311.30]  Yeah. Not that surprised.
[1311.30 --> 1315.62]  Hey, in some cooler gaming news, guess what just went gold?
[1317.62 --> 1317.86]  What?
[1319.22 --> 1319.94]  Tape to tape.
[1319.94 --> 1323.30]  Oh, really? Okay. So what does that mean? It went gold. What does that mean?
[1324.50 --> 1325.38]  1.0 baby.
[1326.74 --> 1330.66]  Oh, I thought it meant like it sold at a certain amount of copies or something.
[1331.62 --> 1336.58]  No, that's like, that's an old software term. It means like the final code ready to,
[1336.58 --> 1339.14]  ready to be printed onto disc media.
[1339.78 --> 1343.14]  Okay. Well, I'll respect the term when they ship me a tape to tape disc.
[1344.50 --> 1349.70]  Uh, whatever, whatever.
[1350.74 --> 1351.46]  Have you played it yet?
[1351.46 --> 1352.26]  1.0.
[1352.26 --> 1353.06]  Have you played it?
[1353.06 --> 1359.30]  It's 1.0. It's out. They've got a great new trailer up on the steam page that has like
[1359.30 --> 1366.02]  new cinematics and all kinds of like new gameplay stuff that I've never seen before. Um, even as
[1366.02 --> 1374.50]  like an early access tester, um, it's on a 10% discount introductory offer. So you guys can go check
[1374.50 --> 1381.30]  that out. That's for the next week or so. I think it's well worth the, I have no idea how much it costs
[1381.30 --> 1387.70]  right now because my, my steam is in Hong Kong dollars for some reason. Um, so maybe if you guys
[1387.70 --> 1389.22]  want to have a quick look at, let me know what to do.
[1389.22 --> 1389.78]  I'm looking, yeah.
[1389.78 --> 1396.42]  Yeah. Well, it's, I mean, it's, it's on a 10% discount right now. So it's 23 39 Canadian,
[1396.42 --> 1401.14]  whatever that means for you, American. Okay. 17 99 USD. There we go.
[1401.14 --> 1408.58]  Yeah. 18 bucks. It's a hundred percent worth $18 of your hard earned money. Just go do it. It's a,
[1408.58 --> 1413.46]  it's an absolute blast. You don't have to really like know or care about hockey that much. And if
[1413.46 --> 1421.22]  you want to play with your friends, you only need to buy one of it. Yeah. It's like a great value that
[1421.22 --> 1426.98]  way. You just use steam remote play or parsec and then you can effectively play locally, but over the
[1426.98 --> 1434.34]  internet, it's always a bit of a effort to convince all of your friends to, to buy a game that you want
[1434.34 --> 1439.70]  to play. Um, but for this one, you just buy the game and then say, Hey, let's all play the game.
[1439.70 --> 1446.34]  Uh, which is pretty sweet. So. Oh, hi. Josh asks, do you think tape to tape would be more obscure
[1446.34 --> 1451.70]  without your guys endorsements? According to the tape to tape guys. Yes. Uh, they apparently put me
[1451.70 --> 1461.30]  in the game. I haven't seen it yet, but I'm in there. So yeah, I, I, I doubt I'm a player. I'm
[1461.30 --> 1467.38]  probably a, um, I'm probably just like a spectator in the crowd because a lot of their early backers
[1467.38 --> 1473.54]  also have their faces in the crowd. So I'm looking forward to seeing, yeah, they asked me like which,
[1473.54 --> 1481.06]  which Linus to use, like use like the, the classic wide Linus selfie or like sad Linus or whatever.
[1481.06 --> 1487.22]  I basically told them surprise me. Just pick something and, uh, I'll, I'll enjoy the surprise.
[1488.02 --> 1492.98]  I assumed you were going to be like one of the, you know, you, you run into like the different
[1492.98 --> 1497.46]  nodes as you progress the roguelike campaign. So you're going to be like one of those people.
[1498.66 --> 1503.38]  I have, I doubt it. I doubt it. I mean, I've, I've talked about the game cause I think it's pretty
[1503.38 --> 1508.66]  cool. I've given some, some gameplay feedback and stuff, but I, it's not like I was like did that much.
[1508.66 --> 1512.90]  So I'm, I'm sure that they, uh, they just hugged me in the crowd.
[1514.82 --> 1517.62]  Would it be nice if you guys were announcers, dude, that would be so sick.
[1519.70 --> 1524.82]  That would be so cool. I don't know if it has announcers. I think it has fighting now though.
[1524.82 --> 1529.46]  I haven't gotten a chance to play it yet. I'm, I don't know. I'm torn. I'm torn. Luke,
[1530.10 --> 1535.46]  I'm tempted to play it on the plane on the way home, but I'm also down. If you want to do our first run
[1535.46 --> 1542.18]  together, we could do that. Oh, have you played yet? No. Or obviously you haven't. You didn't
[1542.18 --> 1546.90]  even know it was 1.0 yet. No, I knew it was 1.0. I knew it was 1.0. Let's do a run when I get home.
[1546.90 --> 1551.14]  Let's do a run when I get home. All right. Do you want to do, okay. I mean, I'm down with that in
[1551.14 --> 1558.42]  general. Um, do you want to play it after party Wancho next week? Oh, I don't want to wait a week,
[1558.42 --> 1564.58]  dude. No, no, no. I mean, we can play before then. Do you also want to play after party next week? Oh yeah. Yeah.
[1564.58 --> 1569.38]  Yeah. I'm down. Yeah. I'm down. We could do an after party. Heck yeah. I think we actually have
[1569.38 --> 1574.50]  some sort of takeover next week and we have to play games on the Wancho. Oh, really? Oh, wait,
[1574.50 --> 1578.50]  wait, wait, really? Can it be any game? It might work out perfectly. I'll, I'll find out from the
[1578.50 --> 1586.58]  business team and we'll work. No way. Brilliant. So that's even better. Okay. So Luke, I have, um,
[1586.58 --> 1594.34]  I have like a, like a streaming setup that I have wanted to motivate myself to bother setting up for
[1594.34 --> 1601.86]  a while. And this could be the perfect opportunity to do it because I think what's, what's solved
[1601.86 --> 1608.34]  already is how to stream with everybody gaming remotely. And what's solved already is how to
[1608.34 --> 1617.14]  stream with everybody in the same room, but what's not really, in my opinion, solved too well yet is
[1617.14 --> 1624.74]  like a, like a hybrid. So having people call in and also having gamers in the same room on a decent
[1624.74 --> 1631.06]  audio setup and having the whole thing work. So what I kind of want to do is I want to rig up my,
[1631.62 --> 1638.42]  my theater room with like a shotgun mic that can't, that has like a really narrow pickup pattern
[1638.42 --> 1646.02]  for gamers on the couch and then also be able to pipe in people remotely. So maybe we could get
[1646.02 --> 1652.02]  together like a five person squad and then, you know, anyone who can come over will, uh, we'll hang
[1652.02 --> 1658.18]  out in the theater room and we'll just all be on the one mic and then we can kind of grab everyone else
[1658.18 --> 1662.82]  and, uh, and just add them to the stream for them from their remote chat.
[1662.82 --> 1668.02]  You know, don't give me too many details for obvious reasons, but let me know like when you're
[1668.02 --> 1672.66]  going to be back and stuff and we can set this up because I'd like to, I want to jump on it. I
[1672.66 --> 1678.74]  have been waiting. Um, I, I did know it launched, but I, I have been, I have been waiting. Uh, yeah.
[1678.74 --> 1684.74]  When do you, when do you stream? Cause we could stream it normally Fridays after when, but I could also just,
[1684.74 --> 1690.66]  I, I would ideally do that at other times as well. I just usually don't end up doing that.
[1690.66 --> 1691.06]  Nice.
[1692.10 --> 1695.62]  I don't exactly have a schedule. I don't exactly take it super seriously.
[1697.38 --> 1700.34]  All right. We'll have to, we'll have to find a, find a night that makes sense.
[1701.14 --> 1701.46]  Yeah.
[1703.54 --> 1703.86]  Cool.
[1703.86 --> 1708.74]  I'm so stoked. Actually guys, they are, they're broadcasting right now. They've been live for
[1708.74 --> 1716.10]  five and a half hours in like a watch the developer play stream. It's interesting seeing
[1716.10 --> 1721.46]  how they use all the abilities and stuff. Cause they're definitely doing stuff that
[1721.46 --> 1725.54]  I wouldn't think to do, even though I have like hundreds of hours in the game, but I also haven't
[1726.10 --> 1730.26]  seen how all of the, you know, finished abilities are balanced and everything. Cause I'm sure the game
[1730.26 --> 1731.94]  is a little more balanced now than it was.
[1733.70 --> 1736.18]  Where are they live? Are they live just through like
[1736.18 --> 1737.38]  like Steam?
[1737.38 --> 1740.66]  It's like on Steam, like Steam store page.
[1740.66 --> 1745.62]  I went to, um, their, their Twitch and they're not live there.
[1747.30 --> 1752.58]  Classic. Classic developers. Oh, they're, they're on console now too.
[1754.74 --> 1755.70]  I don't know if you know that.
[1757.38 --> 1758.58]  Uh, no, I didn't know that.
[1759.46 --> 1762.42]  Yeah. They're on Xbox, PS5 and Switch.
[1763.30 --> 1764.50]  The one platform.
[1764.50 --> 1765.54]  How does their-
[1766.34 --> 1770.10]  If you have an option, the platform I would avoid though is Xbox.
[1770.66 --> 1778.74]  Because, um, Switch and PS5 do seem to have some kind of a way to do remote multiplayer.
[1779.38 --> 1781.54]  Um, whereas Xbox doesn't.
[1783.14 --> 1790.66]  So, I know and for sure PC does. So my preferred platform for the game would definitely be Steam.
[1790.66 --> 1797.38]  And then I was in the Discord the other night and people were speculating that there's ways to do remote
[1797.94 --> 1805.22]  local multiplayer on both PS5 and Switch, but there isn't on Xbox. So take this for the third hand
[1805.22 --> 1806.58]  information that it is.
[1806.58 --> 1806.98]  Yeah.
[1806.98 --> 1812.50]  So just, it's, it's definitely, it's fun by yourself, but it is best enjoyed with friends.
[1812.50 --> 1812.74]  Yeah.
[1812.74 --> 1820.18]  So to avoid buying two copies of the game, um, maybe target a platform that you can also enjoy it with friends on.
[1820.18 --> 1829.30]  Well, and, and, well, hold on. Uh, is it still true that you can't even use buying two copies of the game to play together? Like they don't have multiplayer.
[1829.30 --> 1837.14]  Yeah, no, what I mean by two copies of the game is buying it for Xbox and then realizing I can't play with my friends and then buying it again on Steam.
[1837.14 --> 1837.70]  Yeah.
[1838.98 --> 1839.46]  Yeah.
[1839.62 --> 1844.94]  Uh, PlayStation Store says offline play enabled and remote play supported.
[1845.58 --> 1854.62]  I don't know if that means remote multiplayer though. I don't actually have a ton of familiarity with remote multiplayer on PlayStation.
[1854.62 --> 1860.46]  So I'm gonna, I'm gonna leave it to the, to the PlayStation pill folks to kind of figure that out.
[1860.46 --> 1863.14]  Yeah. I don't know what that means in this context. Yeah.
[1863.38 --> 1863.54]  Yeah.
[1863.54 --> 1870.36]  Could that, could that even be like that? Um, what is it even called? PS portable or PS portal or whatever it's called?
[1870.96 --> 1872.46]  Yeah. That could mean that.
[1874.02 --> 1874.74]  Not sure.
[1877.42 --> 1883.36]  Um, okay. Speaking about Steam, uh, Steam Next Fest got slopified on Reddit.
[1883.36 --> 1884.36]  Yeah.
[1884.36 --> 1891.12]  Steam users are complaining that Steam's Next Fest, its showcase for upcoming indie games, has been flooded by low effort AI generated games.
[1891.84 --> 1895.84]  Uh, Steam users want a way to filter out AI generated content.
[1896.24 --> 1902.64]  They're concerned AI made artwork and games are overwhelming the festival and making genuinely interesting indie titles harder to discover.
[1903.68 --> 1906.68]  Uh, and like one of the problems is like, how do you even do that?
[1906.68 --> 1915.00]  Like how do you filter stuff? And I'm sure you can make certain things. Like I know images, a lot of images can be fingerprinted.
[1915.48 --> 1917.32]  Um, I suspect that's going to be.
[1917.32 --> 1919.70]  Assuming they use a model that fingerprints though.
[1920.36 --> 1925.04]  That's true. Yeah. And someone who's trying to get a game published might put a little bit more effort in.
[1925.04 --> 1931.30]  And then, you know, I'm just waiting for the first false positive and how well that's going to go over.
[1931.96 --> 1936.68]  Um, the, the many news articles that would inevitably happen about that. Like it's.
[1937.80 --> 1941.88]  Oof. Um, meanwhile, ours, tech and ours, technical.
[1942.04 --> 1944.24]  Hold on. Actually, I want to talk about that.
[1944.54 --> 1945.28]  Um, yeah.
[1945.28 --> 1958.96]  Uh, hold on. I'm trying to find the, I watched a really, a really great video on, um, on YouTube the other day that was basically about that.
[1959.62 --> 1961.06]  Um, hold on.
[1963.02 --> 1968.76]  It was like AI is killing science YouTube or something like that.
[1968.96 --> 1970.20]  Oh, it's a problem. Yeah.
[1971.20 --> 1974.16]  Yeah. I'm just trying to, I'm just trying to find it.
[1974.16 --> 1983.16]  Um, it's not the Kursika stat one from two weeks ago, man.
[1984.50 --> 1987.52]  Why can I not, why can I not find this?
[1987.52 --> 1993.78]  Okay, fine. Uh, talk for a little bit and then I, I really want to, I really want to talk about this awesome video.
[1994.06 --> 1995.96]  Yeah, sure. We can jump back to that.
[1996.26 --> 2004.00]  Uh, meanwhile, as a court, meanwhile, according to ours, technical, some developers are now afraid to share demos and early prototypes because AI tools make it easier.
[2004.00 --> 2004.72]  Oh, I found it.
[2004.72 --> 2005.22]  Okay.
[2005.22 --> 2006.78]  It was from Fern.
[2007.66 --> 2008.42]  Ah, makes sense.
[2009.42 --> 2015.34]  Yep. So, uh, Fern did a really, really great video on this problem.
[2015.34 --> 2018.54]  Uh, it is late.
[2020.12 --> 2020.92]  Where is it?
[2022.32 --> 2023.86]  Ah, here it is. It's from a month ago.
[2023.86 --> 2027.18]  The death of educational content on YouTube.
[2027.18 --> 2043.68]  And basically what's happening is so many AI channels and even entire, like, organizations building tools for people to, to mass produce these AI channels and this AI content.
[2043.68 --> 2065.04]  So many of them are ripping off Fern's visual aesthetic and Fern's style that people who don't know better are accusing Fern of being AI slop because all the AI slop looks like his original style.
[2065.04 --> 2067.70]  So, that's so brutal.
[2068.00 --> 2069.38]  That's happened with artists too.
[2069.38 --> 2069.60]  It's terrifying.
[2069.84 --> 2076.04]  It's, it's, there's, there's some models that seem to be over-trained on, like, one particular artist.
[2076.22 --> 2079.68]  So, everyone thinks that artist is just AI slop stuff now.
[2079.72 --> 2083.72]  And it's like, well, no, that's just kind of what they did.
[2083.72 --> 2087.34]  Um, it's, it's interesting.
[2087.68 --> 2097.54]  I've had some conversations with people, uh, about this recently about how you can, like, you can kind of tell who made what.
[2097.68 --> 2103.26]  Like, I had, I had somebody send me, like, a picture they thought was funny recently, which they generated using AI.
[2103.64 --> 2106.90]  And it had, like, a person in the middle and stuff around them.
[2107.04 --> 2110.80]  And it was very clear that they put in a prompt of, like, the person should look kind of like this.
[2111.20 --> 2113.54]  And then these are their, like, interests and the things about them.
[2113.54 --> 2116.94]  And there was, like, a stack of books in the bottom left-hand corner.
[2117.12 --> 2121.30]  And the titles on the spine were, like, the things that the person very clearly typed in.
[2121.42 --> 2122.82]  They were interested in it, stuff like that.
[2122.86 --> 2126.64]  And I was like, oh, yeah, that's, oh, I actually, I almost don't want to say what it is.
[2126.86 --> 2130.44]  So, I wonder how many people just off of that description could guess it in chat.
[2130.54 --> 2131.64]  I bet you a decent amount.
[2134.94 --> 2139.36]  I'll let the stream delay happen and just say it now, which is, which is ChatGPT.
[2140.46 --> 2141.92]  ChatGPT just loves doing that.
[2141.92 --> 2145.64]  So, there's a lot of, I mean, you got emailed while you were away on your trip.
[2146.06 --> 2146.88]  You got emailed.
[2148.64 --> 2150.46]  You responded to it.
[2152.30 --> 2154.68]  But I bet you know what I'm talking about.
[2155.36 --> 2157.66]  You got a solicitation email.
[2158.30 --> 2160.02]  Oh, we talked about that on WAN Show last week.
[2161.04 --> 2161.74]  Wait, did we?
[2162.62 --> 2164.88]  Yeah, from ChatGPT, from OpenAI?
[2165.40 --> 2166.84]  No, no, no, no, no, no, no, no.
[2166.84 --> 2168.06]  Oh, what?
[2169.38 --> 2170.72]  Linus, let me try to find this.
[2170.72 --> 2171.36]  Oh, is this new?
[2172.26 --> 2173.44]  Sorry, did I, did I?
[2173.44 --> 2176.18]  I'm pretty sure it's been since you left.
[2179.98 --> 2180.38]  Yeah.
[2180.38 --> 2186.24]  Hi, I'm X, your local senior account manager at Y.
[2186.88 --> 2195.76]  I've been a huge fan of the content Linus Media Group produces, and I've been closely following the expansion of LT2 Labs and Floatplane, knowing the extreme technical demands of high-end video production.
[2196.52 --> 2197.02]  Endash.
[2197.80 --> 2202.42]  From moving massive AK files to keeping your on-the-go crews connected at conventions.
[2202.84 --> 2203.38]  Endash.
[2203.48 --> 2204.40]  I wanted to reach out.
[2205.94 --> 2207.16]  It's just like, no, you're not.
[2207.16 --> 2210.00]  Shut up.
[2210.18 --> 2210.32]  Wait.
[2210.82 --> 2212.74]  Oh, oh, this is so funny.
[2212.86 --> 2214.38]  Oh, I forgot about this.
[2216.52 --> 2217.40]  Oh, okay.
[2217.40 --> 2217.98]  Yeah, whatever.
[2218.12 --> 2218.98]  No, let's just name and shame.
[2219.08 --> 2219.98]  So this was from Verizon.
[2220.50 --> 2220.70]  Yeah.
[2220.88 --> 2225.82]  So I'm, fake name, your senior account manager at Verizon Business.
[2226.46 --> 2227.22]  Blah, blah, blah.
[2227.32 --> 2228.04]  Huge fan.
[2228.04 --> 2235.24]  We help digital media powerhouses streamline their workflows with ultra-fast 5G business internet and reliable mobility solutions.
[2235.24 --> 2242.80]  Whether it's providing a rock-solid failover connection so the WAN show never dropped or ensuring your production team can collaborate seamlessly on set.
[2243.18 --> 2243.92]  You can smell it.
[2243.92 --> 2245.90]  We have the infrastructure to support your continued scale.
[2246.66 --> 2248.72]  And basically, I responded.
[2248.88 --> 2250.82]  So this is the reason you saw my email.
[2251.18 --> 2252.02]  I said, I'm Canadian.
[2252.02 --> 2253.78]  Please add me to your do not solicit list.
[2253.88 --> 2255.48]  Literally couldn't subscribe if I wanted to.
[2256.14 --> 2256.16]  Yeah.
[2257.06 --> 2259.00]  Yeah, no, I saw that come through.
[2259.90 --> 2263.42]  But it's not targeted, but it's framed as if it is targeted.
[2264.08 --> 2264.20]  Yeah.
[2264.20 --> 2273.18]  So basically, they just tell their LLM, hey, write a hyper-personalized sales pitch for this.
[2273.94 --> 2278.66]  Find every YouTuber and type them a hyper-personalized pitch.
[2279.10 --> 2284.90]  They have a written thing that they spent a little bit of time on, which starts at the at Verizon.
[2284.90 --> 2295.66]  And above that, that paragraph right above that is just a pure plopped, actually, I would even genuinely say very low effort.
[2295.88 --> 2296.96]  They didn't even try to tune it.
[2297.00 --> 2297.58]  They didn't do anything.
[2297.68 --> 2299.06]  Very low effort AI output.
[2299.44 --> 2301.38]  And they just scattergunned it.
[2304.16 --> 2304.94]  Wild, man.
[2306.14 --> 2308.40]  Sorry, you can continue this topic.
[2308.40 --> 2313.98]  I had just wanted to talk about that video from Fern because I just, I watched it.
[2314.72 --> 2318.36]  The whole 30 minutes is outstanding because it's Fern.
[2319.12 --> 2319.40]  Yep.
[2320.34 --> 2322.58]  And I, it was just enraptured.
[2322.84 --> 2326.40]  Really good video and absolutely terrifying.
[2327.18 --> 2332.44]  We need to be so vigilant and YouTube needs to do something.
[2332.56 --> 2336.28]  They are doing things, but they need to do more.
[2336.28 --> 2340.54]  And it's tough because I wouldn't want to be in their position.
[2340.86 --> 2354.74]  Like we're moving into a world where enabled directly by YouTube, you know, AI is going to be part of the workflow and probably is already part of the workflow of your favorite creators.
[2355.00 --> 2355.14]  Yeah.
[2355.58 --> 2356.28]  It will be.
[2356.36 --> 2357.82]  It probably already is.
[2358.30 --> 2358.68]  Yeah.
[2358.68 --> 2368.70]  But there's, there's a line somewhere where it goes from AI assisted human work to pure slop.
[2369.00 --> 2375.66]  And there can't be any money in this pure slop thing, or it's never going to stop.
[2375.82 --> 2377.08]  It won't even slow down.
[2377.12 --> 2378.58]  It will accelerate.
[2378.98 --> 2380.28]  You know, what does that look like?
[2380.28 --> 2380.56]  Right.
[2380.60 --> 2394.22]  Does that look like YouTube, you know, just not only disabling the monetization, but also, you know, changing the terms of the partner program so that, you know, you have to wait some number of months.
[2394.28 --> 2394.94]  You have to wait six months.
[2394.98 --> 2398.20]  You have to wait a year to, to actually withdraw any money.
[2398.20 --> 2410.20]  And if you're found to be just like AI slop farm, then they just take all of that and they put it into a fund to accelerate development of anti AI slop tools internally at YouTube.
[2410.20 --> 2424.56]  Like, like how do you create a flywheel that, that stifles this as opposed to what we have right now, which is a flywheel that enables it where the, the faster and the more of these channels you can pump out, the more you can benefit from them.
[2424.90 --> 2427.50]  And I, I don't have a good answer to that right now.
[2428.20 --> 2429.34]  Yeah.
[2433.78 --> 2434.18]  Yeah.
[2434.18 --> 2435.06]  That's very tough.
[2440.78 --> 2441.38]  You know what?
[2441.42 --> 2441.54]  Yeah.
[2441.56 --> 2443.94]  Let's do, let's do business meeting on when, who cares?
[2444.28 --> 2444.90]  Why not?
[2445.28 --> 2447.36]  Everyone, everyone internally loves it when we do these.
[2447.36 --> 2449.16]  I've heard, I've heard really good feedback.
[2449.16 --> 2461.00]  Like, but yeah, no, I mean, there's been, there's been a bunch of people poking me recently about like, Hey, we need like a, a more official AI policy internally.
[2461.00 --> 2464.94]  And we need to like pick some tools and do things like that.
[2464.94 --> 2471.42]  And it's like, okay, I was kind of trying to bide my time a little bit.
[2471.42 --> 2484.56]  And my reasoning for that is because it's, it's largely based around, you know, Dan and I actually talked about this after last WAN show, but you remember when ChatDV3 first dropped?
[2484.56 --> 2485.56]  Yeah.
[2485.56 --> 2490.40]  And on every single WAN show, we would have to debate with the audience about them.
[2490.40 --> 2501.14]  And a lot of them, not all of them, not even a majority of them, but a sizable amount of people in the audience thinking that they had jailbroken it and gotten it to go on the internet.
[2502.28 --> 2504.52]  But it was really just gaslighting them.
[2505.16 --> 2505.58]  And they were wrong.
[2505.58 --> 2506.72]  It really did seem like it.
[2506.72 --> 2509.48]  It was so, it was so certain of itself that.
[2510.70 --> 2512.28]  It was so certain of itself.
[2512.60 --> 2513.84]  It was very good at taking.
[2513.94 --> 2516.16]  The scariest liars believe their own lies.
[2516.62 --> 2516.78]  Yeah.
[2516.84 --> 2517.02]  Right.
[2517.28 --> 2518.56]  The most convincing ones.
[2518.56 --> 2523.42]  And it would take context cues, you know, like people didn't really consider how much context they were giving them.
[2524.18 --> 2525.92]  They'd give them a full URL.
[2526.24 --> 2527.66]  It was a masterclass in how psychics work.
[2528.42 --> 2528.60]  Yeah.
[2529.20 --> 2530.34]  Oh, that's really interesting.
[2530.52 --> 2530.68]  Yeah.
[2531.14 --> 2531.84]  That's true though.
[2532.88 --> 2535.68]  Because you take a little bit of context, you'd run with what you could.
[2535.86 --> 2538.92]  You'd make up stuff that would be a little bit hard to refer.
[2539.36 --> 2547.34]  Like I remember one time to prove that it wasn't happening, I gave it a URL that did not go anywhere.
[2547.34 --> 2552.84]  But it was to like an optician's information website.
[2553.28 --> 2558.12]  And I made the URL look highly believable to it being real.
[2558.24 --> 2559.30]  And I asked it what was there.
[2559.34 --> 2564.56]  And it gave me a bunch of information about like optical science and all this other kind of stuff.
[2564.64 --> 2566.80]  And it's like, yeah, it makes a lot of sense.
[2566.96 --> 2567.72]  Not true.
[2567.72 --> 2569.18]  But it makes a lot of sense.
[2570.62 --> 2581.54]  And the difficulty of fighting through people on that and needing to do it every single week prepared me for how gaslit people are going to be able to get from AI.
[2581.54 --> 2588.80]  And one of the problems is with agentic tools, it feels like we just restarted from zero.
[2588.80 --> 2597.96]  Because you kind of like the zeitgeist around AI seems to have convinced people that, you know, it does make mistakes a lot.
[2598.18 --> 2600.58]  But then they hook it up in an agentic fashion.
[2601.56 --> 2604.32]  And it's using other tools.
[2604.48 --> 2605.72]  It's using other skills.
[2606.02 --> 2607.96]  It's, you know, it's tool calling things.
[2607.96 --> 2609.04]  It's interacting with the computer.
[2609.16 --> 2609.62]  It's doing whatever.
[2609.62 --> 2612.48]  And now magically everyone thinks it's perfect again.
[2613.56 --> 2615.26]  And it's like, oh, man.
[2615.26 --> 2619.74]  And the craziest part of this is that this is the WAN show audience we're talking about.
[2619.88 --> 2633.30]  Which is by and large, I would say not just one, but like two orders of magnitude more tech savvy than your typical person who's using Muse right now.
[2633.30 --> 2645.82]  Like, I would stand behind that the WAN show audience is probably a hundred times more capable than the average person using Muse AI agent.
[2646.88 --> 2652.12]  Like, and that's who is in some cases struggling with this.
[2652.28 --> 2656.16]  Like, I don't know how to deal with this, man.
[2656.16 --> 2664.74]  Like, the amount of trust that people in my life, random normies in my life have is mind-blowing.
[2664.90 --> 2671.40]  And also, sometimes the amount of savviness that people have is really surprising to me.
[2671.76 --> 2679.00]  Like, I use my aunt a lot as an example of just a non-tech savvy person.
[2679.86 --> 2680.00]  Right?
[2680.24 --> 2682.02]  Like, she's a smart person.
[2682.02 --> 2687.38]  She's a good person, but she's not a particularly tech savvy person.
[2688.04 --> 2690.00]  But you know what she has, though?
[2690.38 --> 2703.70]  Is she has a self-awareness and a street smart that I feel like a lot of boomers and especially a lot of young people are kind of lacking.
[2704.08 --> 2707.24]  Where she knows that she doesn't know.
[2707.24 --> 2717.60]  And so, she has a skepticism toward these tools that I feel like is missing from some of the people that are growing up with them.
[2717.80 --> 2719.32]  If that kind of makes sense to you.
[2719.66 --> 2719.82]  Yep.
[2720.94 --> 2731.56]  Like, she just is dismissive entirely of, you know, of an AI response.
[2731.56 --> 2740.16]  And I was like, I was so proud of her because, you know, it's like a stereotype for boomers, right?
[2740.18 --> 2744.78]  Like, getting bamboozled by AI slop and AI stories.
[2745.52 --> 2751.54]  And I was just like, you know, as she gets older, right?
[2751.54 --> 2760.52]  Like, I've been worried that, you know, maybe it'll be more of a problem for her to end up down these rabbit holes and end up getting ripped off or end up, you know, getting hurt in some way.
[2761.24 --> 2770.90]  And to her credit, one of the things she's done really well is if she's not sure, she will just not assume things and she'll ask.
[2770.90 --> 2775.50]  And, you know, maybe that's the answer, right?
[2775.60 --> 2784.78]  Like, maybe that's what we advocate for is as these tools continue to get more and more convincing, just reminding people, don't trust.
[2785.64 --> 2786.52]  Don't trust it.
[2786.82 --> 2788.32]  Not even trust, but verify.
[2788.50 --> 2790.20]  Like, actually just don't trust it.
[2790.42 --> 2796.00]  One of the problems is I just don't trust people.
[2796.00 --> 2803.14]  And it's, it's, I don't trust people to not get bamboozled by it.
[2805.14 --> 2809.32]  And it's, I've, I've seen it so many times.
[2810.40 --> 2813.94]  And it like, I don't know.
[2814.12 --> 2825.10]  When, when, when I started watching people start using agentic tools and just thinking that it was magic and flawless and not making mistakes again, I just felt very tired, to be honest.
[2826.00 --> 2828.60]  I was like, really, we have to do.
[2828.60 --> 2829.68]  Luke 20, 26.
[2830.10 --> 2832.08]  I just felt very tired.
[2833.08 --> 2835.10]  You and the rest of the world, brother.
[2837.34 --> 2843.08]  Yeah, it's just like, really this, the, this again, like, it's the same thing.
[2843.18 --> 2844.22]  I have to tell you.
[2844.48 --> 2844.78]  Yeah.
[2845.14 --> 2846.48]  The same information.
[2846.48 --> 2850.50]  Like, it's not even, it's not even like, oh, it's similar this time.
[2850.50 --> 2853.08]  It's like, no, it's exactly the same problem.
[2854.78 --> 2855.14]  Yeah.
[2856.00 --> 2861.52]  And I mean, I still get, you know, some, somebody said that's because they forgot to add the prompt, make no mistakes.
[2862.18 --> 2862.68]  Dude.
[2863.68 --> 2867.82]  I, we get messages in float plane chat every once in a while.
[2867.88 --> 2871.70]  So I'd be like, Hey man, I got this new prompt and it's amazing.
[2871.70 --> 2872.88]  It doesn't make mistakes anymore.
[2872.88 --> 2876.46]  And it's like, that's literally impossible.
[2878.52 --> 2878.72]  Yeah.
[2878.72 --> 2879.90]  That did not just happen.
[2880.02 --> 2880.64]  I'm sorry.
[2881.60 --> 2882.68]  But you just fooled yourself.
[2882.68 --> 2883.28]  It was a while back.
[2883.52 --> 2891.84]  So I forget if it was like a post on Reddit or if it was an email someone sent to me, but it was basically just like you and Luke are so far off the mark.
[2891.84 --> 2893.84]  It's so good now.
[2893.84 --> 2895.84]  And hearing you guys perpetuate.
[2897.36 --> 2898.22]  It is way better.
[2898.22 --> 2906.80]  This narrative that it hallucinates all the time is just tells me that you guys have no idea what you're talking about.
[2906.80 --> 2920.44]  And I was just like, I don't remember if I responded, but I might've like done the thing where I type up a response and I don't bother pressing send because there's certain people that are just so, they're so pilled.
[2921.32 --> 2924.02]  That they're clearly beyond the point of no return.
[2924.36 --> 2928.26]  And it will, all it will do if I argue with them is it will just frustrate me.
[2928.26 --> 2941.18]  I wish I could go back and tell, you know, 15 year old Linus this new philosophy I have around arguing on the internet because it would have saved me a lot of frustration.
[2942.08 --> 2944.14]  And I don't think 15 year old Linus would have listened.
[2945.12 --> 2946.38]  No, he would have argued.
[2946.80 --> 2947.10]  Yeah.
[2947.24 --> 2948.74]  And gotten some gray hair from the process.
[2950.00 --> 2950.24]  Yeah.
[2950.42 --> 2957.66]  Dude, I mean, look, I mean, that's what I built my career on is like desperately wanting people to.
[2958.26 --> 2959.36]  To make the right decision.
[2960.42 --> 2970.62]  Like I spent, I got my job at the computer store because all I did in my spare time was sit on their forum and help people get better value for their dollar.
[2971.22 --> 2972.52]  That was all I wanted to do.
[2973.22 --> 2974.66]  And so, you know what?
[2974.66 --> 2979.98]  15 year old Linus kind of based, honestly, but, but definitely argumentative.
[2980.04 --> 2985.36]  Anyway, the point that I'm trying to, the point that I'm trying to get at here is I got this, I got this message from this person.
[2985.36 --> 2995.52]  And what I wanted to say back to them was, was like, dude, how can you possibly think what you think?
[2995.52 --> 3007.54]  Like it's actually impossible to be rational, to be, to have a functioning pair of neurons and have the stance that you do that this stuff doesn't make mistakes.
[3007.54 --> 3018.30]  It's the segment, the segment you're citing, the segment on WAN show that you are citing literally had us demonstrating hallucinations in it.
[3018.78 --> 3023.60]  You could see for yourself, but this is, this is the kind of blindness that people have.
[3023.60 --> 3027.44]  Like it's, it's beyond, it's beyond logic and rationality.
[3027.60 --> 3028.54]  It's, it's faith now.
[3028.74 --> 3033.82]  And it's kind of the, one of the, I'm almost done.
[3033.98 --> 3034.22]  Yeah, no, you're good.
[3034.22 --> 3051.06]  One of the best examples that I've seen of the kind of sort of faith-based hallucination that people can have is if you, if you go and you read accounts of the discovery of the Holy Lance from, I forget which crusade it was.
[3051.06 --> 3056.92]  But basically there's these, there's these firsthand accounts of what happened.
[3056.92 --> 3071.34]  And this guy like did a trial by fire to, you know, prove the, the, the authenticity of this like Holy Lance, the, the Lance that like, you know, stabbed Jesus when he was on the cross.
[3071.34 --> 3087.08]  And depending on who watched the guy survived the trial by fire and it was a miracle and the Holy Lance is real, or the guy was catastrophically burned and died a few days later.
[3087.08 --> 3092.24]  And these are, these are contemporaneous accounts of what happened.
[3092.46 --> 3102.58]  And it's just like, it was really eyeopening to me because people just see whatever it is they want to see.
[3102.74 --> 3107.78]  And a lot of the time it just has absolutely nothing to do with reality, nothing.
[3107.78 --> 3111.22]  And so that's, that's what you're up against.
[3111.30 --> 3121.50]  You're up against, you're up against people who are the bigger hallucinators, honestly, compared to an AI these days, as far as I can tell.
[3122.42 --> 3122.86]  Yeah.
[3122.92 --> 3128.40]  And it's, it's kind of frustrating because there is a lot of cool stuff you can do with it.
[3128.40 --> 3135.42]  Um, like there's, there's, there's a lot of menial, annoying, it's going to be your worst day this week.
[3135.44 --> 3139.04]  Cause you have to do this task type of crap that you can offload to it.
[3139.40 --> 3145.92]  Um, there's, there's, there's, there is cool stuff you can do, but I'm like scared of letting it loose.
[3145.92 --> 3157.46]  Or I was scared of letting it loose because of just watching people just get so like ankles broken, juked, bamboozled constantly.
[3158.16 --> 3162.08]  Um, and like, I'm, I mean, I'm with, I'm with you, man.
[3162.08 --> 3169.70]  Like I, the video is not out yet, but I, I just built like a, an AI station for my own use at home.
[3170.28 --> 3170.90]  I, I use it.
[3170.90 --> 3172.20]  Yeah, vocal AI stuff is so cool.
[3172.40 --> 3172.58]  Yeah.
[3172.58 --> 3176.46]  I'm, I'm gonna, I'm gonna keep learning more.
[3176.92 --> 3181.70]  Um, one of the, one of the places that I visited while I was over here was, uh, Unitree.
[3182.42 --> 3193.64]  And, you know, obviously the kind of stuff that we're going to do with humanoid and, and quadrupedal robotics and AI is like, it's science fiction, man.
[3193.72 --> 3197.90]  Like it's, it's, if you, I, like, I'm so torn, right.
[3197.90 --> 3201.94]  Because I, I see the, the danger of it as a, as a creative professional.
[3202.40 --> 3208.24]  I am outraged at the, at the mass theft of my entire life's work.
[3208.68 --> 3213.34]  Um, but as a, as a tech enthusiast, God, it's cool.
[3213.34 --> 3218.30]  Like it, the stuff that, that we can do with it is incredible and we're just getting started.
[3218.30 --> 3228.52]  Like it's, I, it's so funny because I've, I've come across discussions about, you know, about my apparent views on AI.
[3228.52 --> 3236.82]  And people will listen to me talk about it on WAN show or talk about it in our videos and come away with, with the entire spectrum.
[3237.06 --> 3240.52]  There are people that think that I am like hyper AI pilled.
[3240.88 --> 3244.28]  There are people that think that I am super anti AI.
[3244.82 --> 3252.50]  And I feel like this is just yet another example of how we've just lost all nuance.
[3252.50 --> 3260.98]  Like you can't, you can't, you can't be anything other than left wing or right wing in politics.
[3261.24 --> 3267.40]  You can't, I feel like even agnosticism with respect to religion is like out of favor.
[3267.58 --> 3275.20]  Like you have to be either religiously religious or religiously atheist, or you're like, you're, you haven't picked a side.
[3275.20 --> 3280.80]  And it feels the same way with AI where I'm, I'm looking at it going like, yeah, I'm really excited about local.
[3281.02 --> 3289.74]  I'm not excited about the level of, of inference that companies can do about me and my life and everyone around me.
[3289.74 --> 3294.06]  If I interact with cloud models, I'm, I'm upset.
[3294.32 --> 3298.44]  I'm, I'm, I'm really angry about the way that I was stolen from.
[3298.44 --> 3305.40]  I'm fearful of, you know, what it means for, for my career and my team's careers going forward.
[3305.40 --> 3308.60]  Like, I, I don't know if this will be sustainable forever.
[3308.60 --> 3313.96]  Like there's, there's so there's, am I not allowed to have mixed emotions about something?
[3314.22 --> 3319.28]  And, and not just the emotional side, but the, but the, the, the, the rational side.
[3319.32 --> 3323.02]  Am I not allowed to recognize that this is not black and white?
[3323.68 --> 3326.18]  And, and I, yeah.
[3328.44 --> 3329.12]  I feel stuck.
[3330.50 --> 3330.90]  Yeah.
[3330.90 --> 3332.18]  It's, it's tough, man.
[3332.58 --> 3335.52]  Um, and this is, this is largely why.
[3336.36 --> 3336.78]  Yeah.
[3336.78 --> 3339.30]  I stayed away from doing this really at work.
[3339.30 --> 3346.26]  Cause I knew there was like a couple people here, there dabbling with it at work, but it didn't seem like it was that much.
[3346.26 --> 3348.02]  And okay, cool.
[3348.02 --> 3350.40]  We're just kind of prodding along and waiting for these things to evolve.
[3350.62 --> 3355.22]  If I actually wrote a, like, this is how we use it as a company thing.
[3355.22 --> 3358.56]  It would have to change every week anyways, blah, blah, blah, blah, blah.
[3358.64 --> 3360.66]  And then something happened.
[3360.66 --> 3366.84]  Oh, also actually before we go on, um, Dan, I would, I would love if you told the story about your lights.
[3367.38 --> 3368.60]  Oh, you're willing to.
[3368.96 --> 3369.36]  Yeah.
[3369.42 --> 3371.20]  Do you want that now or a bit later?
[3371.40 --> 3371.86]  Or what do you think?
[3372.04 --> 3373.58]  Now would be great actually.
[3373.84 --> 3374.08]  All right.
[3374.14 --> 3375.08]  Dan's light story.
[3375.24 --> 3375.54]  Let's start.
[3375.76 --> 3376.26]  Yeah, sure.
[3376.26 --> 3386.58]  I mean, you had mentioned earlier, like everybody was able to pick up on an AI hallucination when it just made stuff up when you're talking to it.
[3386.64 --> 3387.82]  And it was kind of obvious.
[3387.94 --> 3388.10]  Yeah.
[3388.42 --> 3393.24]  And how we're kind of gone back to square one with these agents.
[3393.24 --> 3395.40]  And now everybody just thinks they're amazing and smart.
[3395.40 --> 3403.56]  Well, when I was setting up my local agent to control my lights, I had it hooked in with Odysseus.
[3403.74 --> 3406.40]  And Odysseus hooked into Home Assistant.
[3407.10 --> 3410.56]  And I was going through some of the testing just to make sure that it was working properly.
[3410.56 --> 3414.10]  And I asked it, how many lights are there in the office?
[3415.38 --> 3418.64]  And it immediately went, oh, yeah, okay, I can do that.
[3418.90 --> 3422.74]  And then all of the lights in the entire house turned off.
[3422.74 --> 3426.52]  And then it went, oh, God, oh, no.
[3427.26 --> 3429.34]  I've accidentally turned off all the lights.
[3429.48 --> 3430.40]  I ran the wrong command.
[3432.08 --> 3433.38]  I don't know how to fix this.
[3433.48 --> 3434.34]  I'm going to try this command.
[3434.48 --> 3435.22]  Okay, that didn't work.
[3437.36 --> 3440.26]  Oh, God, I better tell the user that I did this.
[3440.38 --> 3441.14]  Oh, crap.
[3441.16 --> 3441.88]  How do I fix this?
[3442.36 --> 3447.32]  Oh, no, I can't restore what they were before at the brightness level because I've lost that.
[3447.60 --> 3448.88]  I'm going to try this other command.
[3450.02 --> 3451.86]  Okay, I've figured out the right one.
[3451.86 --> 3453.48]  I've turned back on all the lights.
[3453.94 --> 3455.00]  There's four.
[3455.74 --> 3457.96]  I'm so sorry that I turned all the lights off.
[3458.10 --> 3458.34]  Oops.
[3460.74 --> 3462.82]  Okay, yeah, really smart conversation.
[3462.96 --> 3465.80]  It used like 60,000 tokens to figure all that out.
[3466.80 --> 3467.50]  Nice, solid.
[3467.78 --> 3478.30]  Yeah, but okay, this is an example of an AI having a hallucination with a tool, not just in your conversation.
[3478.30 --> 3479.94]  It's made a mistake using a tool.
[3479.94 --> 3494.58]  And if you start hooking this into your databases or if you hook this into your programming or if you hook this into your lights, it's going to make mistakes just like it does in your conversation, which you used to think it would just lie all the time.
[3494.58 --> 3500.14]  And now the second that you give it access to your home system, you think it's going to be perfect now?
[3500.60 --> 3502.08]  No, the same stuff's going to happen.
[3502.38 --> 3503.56]  It's still a conversation.
[3504.00 --> 3511.70]  It's just conversing with a website or an API call or a code base or something like that, and it still makes mistakes.
[3511.86 --> 3512.66]  It's the same thing.
[3512.66 --> 3514.90]  And to be clear, I'm still going to do it.
[3515.20 --> 3515.66]  Oh, hell yeah.
[3515.70 --> 3516.34]  It was hilarious.
[3516.54 --> 3518.38]  I was laughing for like a half hour.
[3518.82 --> 3523.56]  You're just watching its thought process and it just over and over and over again, trying to fix it and learning.
[3523.56 --> 3524.00]  Yeah.
[3524.00 --> 3526.74]  So, okay.
[3526.82 --> 3540.06]  One of the changes that have happened at work, and I wanted people to know that context just because that's, I was talking earlier about how like for some reason people seem to, now that we're moving to agentic stuff, everyone seems to think that it's all perfect again.
[3540.18 --> 3541.58]  And I'm frustrated.
[3542.12 --> 3544.72]  Here's a fun story from Dan about how it's not.
[3544.72 --> 3553.94]  But one of the problems that I'm having is over the last relatively short period of time, I don't know what happened.
[3554.08 --> 3555.00]  I don't know what changed.
[3555.08 --> 3556.14]  I don't know if there's something in the water.
[3556.44 --> 3557.50]  Clearly, everyone's sick.
[3557.78 --> 3558.72]  Maybe it's related to that.
[3558.92 --> 3559.54]  I don't know.
[3561.12 --> 3571.76]  But people have started using their own like brought from home, you know, subscriptions to tools or whatever other tools and just hooking it into stuff.
[3571.76 --> 3575.58]  And I'm like, okay, well, this is way worse.
[3576.86 --> 3588.08]  So, time for us to have some like official tools and a policy, I guess, because I'd way rather it wasn't like, you know, everyone bring their own custom hammer from home.
[3590.10 --> 3599.32]  So, I think the timer on me being like, you know, if we just don't do this, then, you know, people just won't do it and it'll be fine is over.
[3599.32 --> 3602.78]  People are just going to do it.
[3604.44 --> 3604.88]  Yeah.
[3605.28 --> 3606.34]  So, yeah.
[3606.50 --> 3607.24]  But it's tough.
[3607.42 --> 3612.76]  I talked to a bunch of friends that work at a variety of different companies in a variety of different roles.
[3613.20 --> 3621.56]  Some people are in management positions where they can have influence over what their policy is in regards to how their company uses AI.
[3621.70 --> 3625.62]  Some people are just at a company that happens to use AI and they know what the policy is.
[3625.62 --> 3629.82]  Every single person I talked to and I threw as quite a wide net.
[3630.26 --> 3632.78]  Every single person I talked to was like, yeah, it doesn't make any sense.
[3632.84 --> 3634.04]  The policy is meaningless.
[3635.20 --> 3643.10]  You've either got people on one end, which is way too far where it's like you have like a minimum quota for your token spend.
[3643.10 --> 3648.52]  Like I know someone who works at one of those types of companies and it's just output, output, output.
[3648.68 --> 3650.16]  They don't care what you're doing with it.
[3650.20 --> 3651.12]  Just do as much as you can.
[3651.86 --> 3654.08]  And then I know people on the other end of the spectrum.
[3655.08 --> 3660.26]  These are more hypersensitive data scenarios where it's like you can't use it for anything.
[3660.26 --> 3670.18]  If you are going to use it for something, it has to be this one system that we have on site, which is like super locked down and blah, blah, blah, blah, blah.
[3671.00 --> 3672.90]  And then there's kind of everything in between.
[3673.46 --> 3677.06]  But the only consensus that I got was that nothing matters.
[3677.06 --> 3685.08]  There is no policy you can write because you'll write your thing and then agents are going to come out of somewhere.
[3685.36 --> 3693.60]  Or you'll write your thing and then jev, which is like a completely different function of model, is going to come out from somewhere and just change everything.
[3693.60 --> 3701.62]  So my current plan is two like banners, basically.
[3701.62 --> 3710.22]  One is you have to own your output if you submit to whatever it is, your boss, the internet, whatever it ends up being.
[3710.30 --> 3712.90]  If you submit something, you have to own that output as yours.
[3713.20 --> 3715.66]  And if there's flaws with it or issues with it, that is your fault.
[3715.98 --> 3716.80]  That is your problem.
[3718.40 --> 3722.50]  The other one, and that can be fine, but just know that.
[3722.62 --> 3727.20]  So basically what that means is, hey, check your work or check the work that's being output.
[3728.42 --> 3731.14]  And then the other one is just the old IBM quote.
[3731.62 --> 3733.40]  Completely one for one ripped off.
[3734.90 --> 3738.14]  The computer.
[3738.86 --> 3740.28]  Yeah, clearly I've searched this.
[3740.28 --> 3741.80]  Cannot be held accountable or whatever.
[3742.38 --> 3744.64]  A computer can never be held accountable.
[3745.12 --> 3747.84]  Therefore, a computer must never make a management decision.
[3748.60 --> 3752.76]  And it's effectively the same thing, to be honest.
[3753.36 --> 3758.08]  Because you have to own your output because the computer cannot be held accountable.
[3758.84 --> 3760.38]  It's exactly the same.
[3760.38 --> 3761.24]  Fire the computer.
[3761.74 --> 3762.00]  Yeah.
[3762.50 --> 3762.96]  Yeah.
[3763.50 --> 3765.12]  Like, put it on a pip.
[3765.72 --> 3767.78]  Like, what are we talking about here, right?
[3768.36 --> 3768.60]  Yeah.
[3768.84 --> 3770.18]  So those two pillars.
[3770.18 --> 3774.22]  But then ultimately, it's going to have to come down to the departments.
[3774.22 --> 3790.24]  Because I would see how a software development department would use AI tools as a highly, highly different scenario than, like, a graphic design department.
[3790.24 --> 3790.68]  Yeah.
[3790.68 --> 3791.36]  Yeah.
[3791.36 --> 3791.52]  Yeah.
[3791.52 --> 3791.58]  Yeah.
[3791.58 --> 3804.70]  So, like, those department managers, it would be inappropriate and I think also highly inaccurate for me to try to make one grand statement for the whole company in regards to how they use it.
[3805.02 --> 3806.28]  AIO can't be copyrighted either.
[3806.28 --> 3806.50]  Yeah.
[3806.50 --> 3806.52]  Yeah.
[3806.58 --> 3807.46]  Crystal mentioned that.
[3807.54 --> 3808.98]  It's a pretty important note.
[3810.30 --> 3811.44]  So, it's like...
[3811.44 --> 3811.76]  Oh, interesting.
[3811.92 --> 3812.04]  Yeah.
[3812.04 --> 3812.90]  I didn't think about that.
[3813.40 --> 3813.70]  Yeah.
[3813.86 --> 3814.72]  It's a pretty big deal.
[3814.90 --> 3816.86]  Like, I don't know, man.
[3816.86 --> 3817.62]  Like, I...
[3817.62 --> 3826.16]  In terms of the main value-added work that I do is, in my opinion, the writing and script editing that I do.
[3827.26 --> 3834.06]  And for me, using AI for it is just not helpful.
[3835.54 --> 3835.66]  No.
[3835.66 --> 3837.34]  So, like, dictating that you should.
[3837.50 --> 3839.32]  I mean, yeah, I don't think we'll do that anywhere.
[3839.48 --> 3839.74]  But, yeah.
[3840.70 --> 3841.18]  Yeah.
[3841.18 --> 3843.16]  And it's just...
[3843.16 --> 3846.38]  It's one of those things where I...
[3846.38 --> 3856.24]  Like, to me, the entire value that I bring to editing one of the writer's scripts or to writing a script for myself, which was actually kind of fun this week.
[3856.30 --> 3862.64]  I did more writing this week than I have in any other week in a long time because I wrote six videos in six days.
[3862.64 --> 3864.64]  It's, um...
[3866.98 --> 3867.54]  It's...
[3867.54 --> 3868.10]  It's...
[3868.10 --> 3879.96]  The value that I bring is the, you know, coming on 20 years of experience that I have in this industry and the perspective that I add to it, right?
[3880.12 --> 3886.12]  Because anyone can just output a factual script about a thing these days.
[3886.12 --> 3887.12]  Um...
[3887.12 --> 3889.12]  But not anyone can...
[3890.04 --> 3895.28]  Can put that in the context of, you know, where it came from and where it might be going.
[3896.02 --> 3896.62]  And...
[3896.62 --> 3898.06]  And I just...
[3898.06 --> 3899.06]  I don't see...
[3899.06 --> 3900.00]  Every time I...
[3900.00 --> 3900.22]  I...
[3900.22 --> 3901.52]  I'll check in once in a while.
[3901.58 --> 3902.50]  I just check in once in a while.
[3902.56 --> 3904.00]  Like, hey, how close are we?
[3904.36 --> 3906.12]  And every time I do it, I'm just not...
[3906.56 --> 3911.68]  I'm not convinced that there's any real value to it.
[3912.08 --> 3912.16]  But...
[3912.16 --> 3914.12]  No, I think part of that might be usage.
[3914.12 --> 3919.26]  Because I think there's a value that could be had by your team in using it, personally.
[3920.04 --> 3920.56]  And that's gonna...
[3920.56 --> 3921.14]  By the team, yeah.
[3922.02 --> 3922.72]  I think...
[3922.72 --> 3923.12]  Uh...
[3923.76 --> 3924.08]  I don't know.
[3925.40 --> 3927.26]  I think potentially by you as well.
[3927.48 --> 3928.26]  Yeah, the only...
[3928.26 --> 3932.74]  I'm sure the audience's ears have peaked up because I suggested using AI for writing stuff.
[3933.04 --> 3933.78]  But relax.
[3933.94 --> 3935.16]  It's actually probably okay.
[3935.98 --> 3942.44]  Something I've been experimenting with a little bit is script fact-checking and asset fact-checking.
[3942.44 --> 3943.44]  Um...
[3943.44 --> 3943.60]  Yeah.
[3943.78 --> 3948.56]  Actually, I made a mistake recently that would have been mitigated by having an AI fact-check the script.
[3948.88 --> 3949.14]  Ah!
[3949.24 --> 3949.98]  Scrappy called it!
[3950.12 --> 3951.64]  He typed that out before I said it.
[3951.92 --> 3952.20]  I...
[3952.20 --> 3952.72]  I...
[3952.72 --> 3953.94]  From stream delay and stuff.
[3954.12 --> 3954.42]  I...
[3954.42 --> 3955.96]  I technically said it and then read it.
[3956.00 --> 3956.48]  But he...
[3956.48 --> 3958.38]  With stream delay and stuff, he definitely wrote that first.
[3958.72 --> 3959.50]  But yeah, it's...
[3959.50 --> 3959.58]  It's...
[3959.58 --> 3961.70]  It can be really useful for that.
[3961.78 --> 3962.70]  I mean, there's...
[3962.70 --> 3963.62]  It's no secret.
[3963.62 --> 3964.62]  Definitely...
[3964.62 --> 3965.98]  Scrappy's half right, though.
[3966.12 --> 3967.46]  So Scrappy said two things.
[3967.56 --> 3968.74]  Fact-checking and outlining.
[3969.02 --> 3969.62]  Yeah, outlining...
[3969.62 --> 3975.74]  Outlining, in my opinion, is actually one of the worst things to use AI for.
[3975.74 --> 3976.58]  Um...
[3976.58 --> 3978.66]  I understand why some people do it.
[3979.18 --> 3979.74]  But...
[3980.46 --> 3983.74]  As someone who...
[3984.26 --> 3984.74]  Um...
[3985.26 --> 3985.74]  Like...
[3985.74 --> 3987.74]  So our process has us...
[3988.12 --> 3988.44]  Uh...
[3988.44 --> 3991.42]  People bring ideas to the writers' meeting.
[3991.80 --> 3992.90]  So sometimes that's me.
[3993.06 --> 3993.96]  Sometimes it's writers.
[3994.22 --> 3996.24]  Sometimes it's just randoms in the company.
[3996.68 --> 3996.92]  Uh...
[3996.92 --> 3997.88]  We have, like, uh...
[3997.88 --> 3999.76]  Like a hotline kind of thing.
[3999.90 --> 4002.50]  It's like an air table form that anyone can fill out and go,
[4002.58 --> 4003.50]  Hey, I have a video idea.
[4003.58 --> 4004.16]  Here's my pitch.
[4004.16 --> 4005.04]  Um...
[4005.04 --> 4006.38]  So that comes to the writers' meeting.
[4006.88 --> 4008.38]  We kind of...
[4008.38 --> 4010.26]  You know, talk back and forth.
[4010.26 --> 4011.88]  Is there enough meat on this phone?
[4012.28 --> 4015.66]  And then it goes into the needs assignment queue.
[4016.18 --> 4019.50]  At that point, if someone is, you know, excited about it,
[4019.52 --> 4021.38]  or it's interesting enough, or...
[4021.38 --> 4023.38]  It's newsworthy, or, you know, whatever.
[4024.02 --> 4025.18]  Um...
[4025.18 --> 4027.40]  It goes into being assigned to a writer.
[4027.58 --> 4028.98]  And then we do what's called a scrum.
[4029.36 --> 4031.56]  And in the scrum, I...
[4031.56 --> 4033.38]  Often...
[4033.38 --> 4034.14]  Um...
[4034.14 --> 4035.18]  We'll just dictate.
[4035.68 --> 4037.52]  Okay, here's kind of the intro of this video.
[4037.92 --> 4040.54]  And here's all the key beats we need to hit.
[4040.90 --> 4042.16]  And here's a rough order.
[4042.66 --> 4046.44]  And then sometimes the writer will, you know, nail it.
[4046.64 --> 4048.04]  Sometimes that'll come from me.
[4048.42 --> 4049.92]  Sometimes it's very collaborative.
[4050.24 --> 4050.98]  It's kind of...
[4050.98 --> 4051.98]  It's all over the spectrum.
[4053.04 --> 4053.56]  Um...
[4053.56 --> 4055.76]  And then they kind of go away.
[4055.84 --> 4057.54]  They beaver away on the project for a little bit.
[4057.60 --> 4058.76]  They come and we do a script review.
[4058.86 --> 4060.18]  And then I, you know, make whatever tweaks.
[4060.18 --> 4062.18]  And, um...
[4062.18 --> 4065.56]  That part of the process, the scrum part,
[4065.96 --> 4069.50]  where the outline effectively gets created for the video,
[4069.70 --> 4071.96]  is, in my opinion,
[4072.20 --> 4075.36]  so critically human-done,
[4075.56 --> 4078.82]  that we would not be able to make good videos
[4078.82 --> 4081.42]  if we had an AI do that.
[4081.50 --> 4083.92]  It would contribute, in my opinion, so far,
[4084.12 --> 4084.94]  from what I've seen,
[4085.46 --> 4085.92]  zero.
[4086.70 --> 4090.08]  To the value of any video that we make.
[4090.46 --> 4094.74]  Because it will always lay things out
[4094.74 --> 4096.64]  logically.
[4097.36 --> 4098.50]  From what I've seen.
[4099.34 --> 4100.50]  There's no...
[4100.50 --> 4101.96]  There's no style.
[4102.58 --> 4103.86]  There's no...
[4103.86 --> 4104.44]  Um...
[4104.44 --> 4104.86]  There's...
[4104.86 --> 4106.70]  There's no...
[4108.82 --> 4110.50]  It doesn't understand emotion.
[4110.94 --> 4111.82]  It doesn't...
[4111.82 --> 4113.24]  Like, coming back to...
[4113.24 --> 4114.58]  There's a doc that I'll...
[4114.58 --> 4116.28]  That I bring up every once in a while
[4116.28 --> 4117.52]  on the...
[4117.52 --> 4118.70]  On the WAN show
[4118.70 --> 4120.58]  that actually has not...
[4120.58 --> 4122.28]  Has not changed in a while
[4122.28 --> 4124.74]  because I have not felt
[4124.74 --> 4127.70]  any need to change it.
[4128.12 --> 4129.78]  But it's basically called
[4129.78 --> 4130.72]  How to...
[4130.72 --> 4131.72]  How to make good videos
[4131.72 --> 4132.90]  or how to write good videos.
[4133.04 --> 4133.72]  Yeah, here it is.
[4133.72 --> 4134.72]  And...
[4134.72 --> 4136.72]  You know, number...
[4137.72 --> 4140.16]  Four, I think it is.
[4140.58 --> 4141.30]  Yeah, number four.
[4141.48 --> 4143.48]  Plan for the video's flow.
[4144.34 --> 4146.26]  AI does not understand
[4146.26 --> 4147.76]  what's exciting.
[4148.88 --> 4149.60]  Or...
[4149.60 --> 4150.08]  Or...
[4150.08 --> 4151.40]  Or what gives you that, like,
[4151.46 --> 4152.14]  wow factor.
[4152.26 --> 4153.42]  It doesn't know how to plan
[4153.42 --> 4155.52]  for the payoff of a video.
[4156.30 --> 4156.82]  It...
[4156.82 --> 4157.38]  Number five.
[4157.46 --> 4158.20]  Make it personal.
[4158.90 --> 4161.36]  It doesn't understand that.
[4161.36 --> 4162.42]  It doesn't...
[4162.42 --> 4163.36]  It doesn't know...
[4164.72 --> 4165.70]  You know...
[4165.70 --> 4167.10]  Like, a great example
[4167.10 --> 4168.58]  of a video that an AI
[4168.58 --> 4169.36]  could not possibly...
[4170.66 --> 4171.36]  Possibly...
[4171.88 --> 4172.78]  Have assisted us with
[4172.78 --> 4173.74]  is the one where
[4173.74 --> 4175.14]  David and I
[4175.14 --> 4176.58]  modded our old controllers.
[4177.54 --> 4178.48]  It can't know
[4178.48 --> 4179.46]  what's fun
[4179.46 --> 4180.48]  for me
[4180.48 --> 4181.86]  and for David
[4181.86 --> 4183.54]  about tinkering around
[4183.54 --> 4184.32]  inside the guts
[4184.32 --> 4185.02]  of our controllers
[4185.02 --> 4186.14]  and installing little
[4186.14 --> 4188.50]  daughter lighting PCBs.
[4188.92 --> 4190.84]  It cannot understand that.
[4191.36 --> 4192.34]  Now, Timmy asks,
[4192.64 --> 4193.50]  personal to who?
[4193.90 --> 4195.44]  That's a great question,
[4195.54 --> 4195.88]  actually.
[4196.72 --> 4198.32]  Because we...
[4198.32 --> 4199.28]  In the doc,
[4199.44 --> 4199.80]  I...
[4199.80 --> 4200.10]  I...
[4200.10 --> 4201.22]  I do explain that.
[4201.46 --> 4201.74]  I say,
[4201.82 --> 4202.62]  make it personal.
[4203.10 --> 4204.32]  And then there's a...
[4204.32 --> 4205.36]  There's like a...
[4205.36 --> 4205.80]  There's...
[4205.80 --> 4206.76]  There's a...
[4206.76 --> 4207.96]  A recurring line
[4207.96 --> 4209.68]  that is like
[4209.68 --> 4210.80]  all throughout the doc
[4210.80 --> 4211.54]  that says,
[4211.72 --> 4212.66]  why should I
[4212.66 --> 4213.64]  in asterisk?
[4213.74 --> 4215.14]  Why should I care?
[4215.74 --> 4216.24]  And so,
[4216.36 --> 4217.26]  under make it personal,
[4217.40 --> 4217.64]  I say,
[4217.72 --> 4218.82]  you apply it to the viewer,
[4219.18 --> 4220.38]  assuming that the subject matter
[4220.38 --> 4221.06]  is broad enough
[4221.06 --> 4221.96]  that you can assume
[4221.96 --> 4224.88]  a broad interest base
[4224.88 --> 4225.64]  in the viewers
[4225.64 --> 4228.06]  or to yourself
[4228.06 --> 4230.42]  or Linus
[4230.42 --> 4232.84]  or someone recognizable.
[4232.84 --> 4233.98]  So that's where like
[4233.98 --> 4235.06]  celebrity collabs
[4235.06 --> 4236.02]  might come in.
[4237.16 --> 4238.62]  If you can't make
[4238.62 --> 4239.74]  the specific scenario
[4239.74 --> 4240.80]  relate to the viewer,
[4240.98 --> 4242.36]  then make the
[4242.36 --> 4243.12]  interesting,
[4243.36 --> 4244.00]  cool technology
[4244.00 --> 4244.82]  relate to the viewer.
[4244.98 --> 4245.98]  Like bring it back to
[4245.98 --> 4247.82]  you're watching this channel,
[4247.82 --> 4248.60]  so presumably
[4248.60 --> 4249.78]  you think tech is cool.
[4250.46 --> 4250.96]  That's...
[4250.96 --> 4251.90]  That's why you should
[4251.90 --> 4252.60]  personally care.
[4252.92 --> 4254.18]  But no matter
[4254.18 --> 4255.62]  which way we tackle
[4255.62 --> 4256.26]  this from,
[4256.98 --> 4259.58]  it has to be
[4259.58 --> 4260.30]  personal
[4260.30 --> 4261.04]  or
[4261.04 --> 4262.68]  what are we even...
[4262.68 --> 4263.80]  What are we even doing here?
[4264.50 --> 4265.02]  Right?
[4268.86 --> 4269.42]  Yeah.
[4269.56 --> 4270.78]  So not the outlining part.
[4271.04 --> 4272.14]  That wasn't the
[4272.14 --> 4273.46]  part I wanted to suggest.
[4273.46 --> 4275.46]  I would not have...
[4275.46 --> 4278.26]  I would not have suggested
[4278.26 --> 4279.16]  that it does outlines
[4279.16 --> 4279.92]  for you to be clear.
[4280.00 --> 4280.76]  The fact-checking part
[4280.76 --> 4281.48]  is interesting though.
[4281.84 --> 4282.92]  I got some questions
[4282.92 --> 4283.98]  about it while you were
[4283.98 --> 4284.96]  going through that
[4284.96 --> 4286.46]  and it's like...
[4287.46 --> 4290.98]  The way that I like
[4290.98 --> 4291.54]  doing it is
[4291.54 --> 4293.04]  we've used fact-checking
[4293.04 --> 4294.86]  stuff like AI
[4294.86 --> 4295.68]  error detection
[4295.68 --> 4297.02]  in the lab.
[4297.10 --> 4297.84]  The way we've used it
[4297.84 --> 4298.32]  in the lab
[4298.32 --> 4299.98]  is as an early
[4299.98 --> 4300.86]  warning system
[4300.86 --> 4301.52]  when testing.
[4301.52 --> 4302.90]  So the idea
[4302.90 --> 4304.10]  isn't that we replaced
[4304.10 --> 4305.48]  an AI fact-checking step.
[4305.88 --> 4306.72]  It's that if we are
[4306.72 --> 4307.26]  in the middle
[4307.26 --> 4308.14]  of testing something
[4308.14 --> 4309.06]  and it detects like,
[4309.16 --> 4310.24]  oh, there's a setting wrong
[4310.24 --> 4311.16]  or something like that,
[4311.44 --> 4312.60]  it'll try to scream at us
[4312.60 --> 4314.14]  so we don't waste more time.
[4314.86 --> 4315.86]  And then a human
[4315.86 --> 4316.32]  will go in,
[4316.38 --> 4317.12]  verify that the thing
[4317.12 --> 4317.48]  was wrong,
[4317.60 --> 4317.98]  fix it,
[4318.08 --> 4318.74]  throw out the bad data,
[4318.84 --> 4319.20]  keep going.
[4321.12 --> 4322.14]  In this case,
[4322.72 --> 4323.58]  it's...
[4323.58 --> 4324.42]  You can feed it
[4324.42 --> 4324.52]  the...
[4325.66 --> 4329.60]  You can feed it
[4329.60 --> 4330.22]  the information.
[4330.40 --> 4330.94]  You can tell everything
[4330.94 --> 4331.82]  that you're working on.
[4332.06 --> 4332.66]  Like I've used
[4332.66 --> 4333.78]  a local one
[4333.78 --> 4336.88]  with a NDA white paper.
[4337.42 --> 4339.00]  So I hand the local AI
[4339.00 --> 4340.48]  the NDA white paper
[4340.48 --> 4343.96]  and the one-pager
[4343.96 --> 4345.12]  documentation of information
[4345.12 --> 4345.90]  that we made
[4345.90 --> 4347.24]  and been like,
[4347.36 --> 4348.20]  does the information
[4348.20 --> 4349.20]  in here match up?
[4351.48 --> 4352.04]  Basically,
[4352.26 --> 4354.04]  do you find any factual issues
[4354.04 --> 4355.86]  between the notes
[4355.86 --> 4356.70]  in the one-pager
[4356.70 --> 4357.70]  and the information
[4357.70 --> 4362.14]  given in the NDA document?
[4363.96 --> 4365.66]  Which is often also called
[4365.66 --> 4366.12]  the one-pager,
[4366.24 --> 4367.50]  which is why I stumbled for words.
[4368.50 --> 4370.40]  And it can help you find stuff.
[4370.76 --> 4371.80]  And you still have to do
[4371.80 --> 4372.42]  your own checks.
[4372.86 --> 4374.30]  It's very unlikely
[4374.30 --> 4375.40]  going to find everything.
[4375.76 --> 4377.14]  But there is a problem,
[4377.68 --> 4378.26]  which, like,
[4378.30 --> 4379.06]  if you guys haven't worked
[4379.06 --> 4379.78]  on this type of stuff,
[4379.82 --> 4381.00]  which I saw a couple comments,
[4381.04 --> 4382.30]  which made me feel like
[4382.30 --> 4383.14]  you probably haven't done
[4383.14 --> 4383.92]  that type of work,
[4383.92 --> 4384.92]  which is totally fine,
[4385.04 --> 4385.82]  to be clear.
[4385.98 --> 4386.96]  But if you haven't done
[4386.96 --> 4387.60]  this type of stuff,
[4388.12 --> 4388.90]  you get,
[4389.26 --> 4390.46]  there's a lot of different ways
[4390.46 --> 4391.36]  of wording it,
[4391.42 --> 4392.26]  but you get kind of like
[4392.26 --> 4393.46]  too involved in something.
[4393.88 --> 4395.04]  And it makes you blind
[4395.04 --> 4397.98]  to certain parts of the work
[4397.98 --> 4400.38]  where one particular thing
[4400.38 --> 4401.42]  will just look correct
[4401.42 --> 4402.14]  because, I don't know,
[4402.16 --> 4402.78]  it's been that way
[4402.78 --> 4403.26]  for, like,
[4403.70 --> 4404.88]  the whole time I'm writing this.
[4405.00 --> 4405.50]  I've read it, like,
[4405.52 --> 4407.42]  a billion times in my head
[4407.42 --> 4408.66]  that I now recognize
[4408.66 --> 4410.42]  as being a factual thing
[4410.42 --> 4411.00]  that is correct.
[4411.00 --> 4413.22]  But it,
[4413.50 --> 4413.96]  so it might,
[4414.08 --> 4415.26]  and it might be kind of small,
[4415.58 --> 4416.36]  and you're trying to rush through
[4416.36 --> 4418.00]  and, and not rush necessarily,
[4418.12 --> 4418.70]  but you're trying to go through
[4418.70 --> 4419.34]  and check everything,
[4419.46 --> 4420.28]  and it doesn't really come up
[4420.28 --> 4420.96]  as something that you should
[4420.96 --> 4421.76]  necessarily check.
[4422.10 --> 4422.96]  And if you're going to sit there
[4422.96 --> 4424.14]  and say you should check everything,
[4425.14 --> 4427.94]  that's tough,
[4428.02 --> 4429.14]  and when you're dealing with humans,
[4429.48 --> 4430.40]  a little unrealistic,
[4431.18 --> 4432.66]  because what,
[4432.70 --> 4433.04]  are you doing,
[4433.04 --> 4434.60]  like, a full-fledged fact check
[4434.60 --> 4437.04]  multiple times per sentence
[4437.04 --> 4438.52]  for an entire script?
[4438.52 --> 4440.58]  Um, maybe,
[4440.82 --> 4443.12]  but I kind of doubt it
[4443.12 --> 4443.80]  that if you're going to
[4443.80 --> 4444.88]  delegate that task,
[4444.98 --> 4446.08]  that a person's going to stay
[4446.08 --> 4447.46]  that diligent the entire time.
[4447.94 --> 4448.34]  Um,
[4448.64 --> 4448.86]  yeah.
[4449.24 --> 4450.40]  No, I think that's fair to say.
[4450.92 --> 4452.28]  And it's also just,
[4452.50 --> 4453.36]  it's so quick
[4453.36 --> 4455.80]  to have an AI
[4455.80 --> 4456.28]  It's very quick.
[4456.28 --> 4456.98]  It's very, very fast.
[4456.98 --> 4457.50]  Just, you know,
[4457.58 --> 4458.22]  go through,
[4458.44 --> 4458.58]  and,
[4458.86 --> 4459.60]  and a lot of the time
[4459.60 --> 4460.54]  it hallucinates errors.
[4460.76 --> 4462.36]  Like, where I have used it
[4462.36 --> 4463.14]  pretty consistently
[4463.14 --> 4464.52]  is in, um,
[4464.62 --> 4465.28]  event coverage.
[4465.28 --> 4468.92]  because there's so little,
[4469.18 --> 4470.14]  um,
[4471.48 --> 4471.70]  there,
[4471.78 --> 4472.78]  there's so little
[4472.78 --> 4476.44]  time.
[4476.64 --> 4477.04]  Like,
[4477.10 --> 4477.28]  you,
[4477.28 --> 4478.24]  you actually,
[4478.50 --> 4478.70]  you,
[4478.76 --> 4479.74]  you have to
[4479.74 --> 4481.04]  move fast.
[4481.20 --> 4481.64]  There's,
[4481.68 --> 4481.88]  there's,
[4481.96 --> 4482.50]  there's no,
[4482.50 --> 4482.86]  like,
[4482.98 --> 4483.14]  oh,
[4483.16 --> 4484.62]  I'll just take my time
[4484.62 --> 4485.62]  and we'll do this video
[4485.62 --> 4486.12]  tomorrow.
[4486.26 --> 4486.34]  No,
[4486.40 --> 4487.00]  you need to move.
[4487.08 --> 4487.86]  So you need to find
[4487.86 --> 4489.38]  those workflow optimizations.
[4489.62 --> 4491.00]  So while I haven't used it
[4491.00 --> 4491.56]  as extensively
[4491.56 --> 4492.46]  in other videos
[4492.46 --> 4493.92]  where it's like a one day
[4493.92 --> 4494.30]  turnaround,
[4494.60 --> 4496.18]  I'll throw it into a couple
[4496.18 --> 4497.06]  different LLNs
[4497.06 --> 4497.46]  and I'll say,
[4497.54 --> 4497.68]  hey,
[4498.02 --> 4498.28]  uh,
[4498.28 --> 4499.04]  is anything that we're
[4499.04 --> 4499.88]  saying here wrong?
[4500.26 --> 4502.04]  And then it'll mostly spit out.
[4502.14 --> 4502.30]  I've,
[4502.34 --> 4502.90]  I found about,
[4502.98 --> 4503.68]  it's about 50,
[4503.76 --> 4504.06]  50.
[4504.42 --> 4505.82]  It'll tell me something's wrong
[4505.82 --> 4506.82]  when I'll go look
[4506.82 --> 4507.84]  and actually it's right.
[4508.20 --> 4509.38]  And then it's sometimes
[4509.38 --> 4511.04]  the other 50% of the time
[4511.04 --> 4511.74]  it'll find something
[4511.74 --> 4512.00]  and I go,
[4512.08 --> 4512.92]  actually that wording
[4512.92 --> 4513.62]  could be tweaked
[4513.62 --> 4513.88]  or,
[4514.14 --> 4514.56]  oh my goodness,
[4514.66 --> 4515.50]  that's outright wrong.
[4515.58 --> 4515.70]  We,
[4515.76 --> 4516.88]  we did make a mistake there.
[4517.20 --> 4517.30]  Yeah.
[4517.30 --> 4517.54]  It's like,
[4517.62 --> 4518.30]  don't trust.
[4518.38 --> 4519.38]  Definitely for sure.
[4519.48 --> 4520.36]  Absolutely verify.
[4520.96 --> 4521.40]  Um,
[4521.40 --> 4522.36]  and it's,
[4522.52 --> 4523.48]  it's,
[4523.58 --> 4523.88]  but it's,
[4523.94 --> 4524.58]  but it's still helpful.
[4524.70 --> 4524.82]  And,
[4524.90 --> 4525.02]  you know,
[4525.06 --> 4525.26]  you,
[4525.34 --> 4526.90]  you push it through your prompt
[4526.90 --> 4527.34]  to,
[4527.46 --> 4528.80]  to cite sources
[4528.80 --> 4529.78]  and give you sources.
[4529.96 --> 4531.42]  And one of the ways
[4531.42 --> 4533.64]  that you can kind of
[4533.64 --> 4535.08]  know that one of the things
[4535.08 --> 4535.94]  that is telling you is wrong
[4535.94 --> 4537.48]  is not actually necessarily wrong
[4537.48 --> 4538.70]  because it won't be able
[4538.70 --> 4539.54]  to give you a source
[4539.54 --> 4540.34]  that actually resolves.
[4540.40 --> 4541.26]  So we'll give you like a link
[4541.26 --> 4542.30]  and the link goes nowhere
[4542.30 --> 4543.12]  or whatever else.
[4543.50 --> 4543.68]  Yeah.
[4543.74 --> 4544.06]  Um,
[4544.16 --> 4545.82]  I have also had times
[4545.82 --> 4547.74]  where it couldn't give me a source
[4547.74 --> 4549.26]  that a thing was wrong,
[4549.36 --> 4550.52]  but it was right
[4550.52 --> 4551.56]  that thing was wrong.
[4551.76 --> 4552.58]  I just had to go find
[4552.58 --> 4553.32]  the source myself,
[4553.32 --> 4554.20]  which was kind of funny.
[4554.64 --> 4554.98]  Um,
[4554.98 --> 4555.98]  so it does give you this
[4555.98 --> 4557.26]  like verification step,
[4557.26 --> 4559.48]  but so far in my usage,
[4559.48 --> 4560.96]  it has been definitely
[4560.96 --> 4562.14]  worth my time
[4562.14 --> 4564.26]  to go verify the things
[4564.26 --> 4565.22]  that it did find.
[4565.70 --> 4566.12]  Um,
[4566.60 --> 4567.26]  so I,
[4567.26 --> 4567.46]  I,
[4567.46 --> 4568.52]  I think that's like,
[4568.56 --> 4570.00]  I think there are ways
[4570.00 --> 4572.32]  to use it as like a,
[4572.32 --> 4572.76]  um,
[4574.70 --> 4575.40]  I don't even know,
[4575.40 --> 4577.68]  not to do the writing itself.
[4578.10 --> 4579.38]  I think it's so incredibly
[4579.38 --> 4580.50]  far away from being able
[4580.50 --> 4582.48]  to do that at the level
[4582.48 --> 4583.78]  required to make a truly
[4583.78 --> 4584.54]  good video.
[4585.00 --> 4585.42]  Um,
[4585.58 --> 4586.42]  there's a good suggestion
[4586.42 --> 4587.44]  from Altered Tech
[4587.44 --> 4589.10]  where they want to see
[4589.10 --> 4590.84]  a 15 minute video
[4590.84 --> 4592.88]  where half of it
[4592.88 --> 4593.84]  is human made
[4593.84 --> 4595.28]  and the other half
[4595.28 --> 4596.42]  is AI made.
[4596.54 --> 4598.04]  I feed it my previous,
[4598.20 --> 4598.40]  like,
[4598.68 --> 4599.02]  like I,
[4599.02 --> 4599.72]  I talked about this
[4599.72 --> 4600.16]  on WAN Show
[4600.16 --> 4600.80]  a little while ago
[4600.80 --> 4601.90]  where I,
[4602.04 --> 4602.36]  I,
[4602.36 --> 4603.48]  I had it try to
[4603.48 --> 4604.48]  make a script for me
[4604.48 --> 4605.58]  out of a labs article
[4605.58 --> 4607.04]  and then I,
[4607.26 --> 4608.32]  at various stages,
[4608.92 --> 4610.48]  wrote certain amounts
[4610.48 --> 4611.10]  of the script
[4611.10 --> 4611.82]  and said,
[4611.90 --> 4612.66]  finish this for me,
[4612.74 --> 4613.36]  finish this for me,
[4613.42 --> 4614.10]  finish this for me.
[4614.40 --> 4616.02]  And it got closer
[4616.02 --> 4618.16]  the more of an actual
[4618.16 --> 4619.46]  human written script
[4619.46 --> 4620.22]  I gave it
[4620.22 --> 4621.38]  before I said,
[4621.44 --> 4621.56]  okay,
[4621.56 --> 4622.42]  finish this off.
[4622.96 --> 4624.86]  And I feel like
[4624.86 --> 4625.80]  that would be actually
[4625.80 --> 4626.62]  a pretty interesting
[4626.62 --> 4627.46]  little experiment
[4627.46 --> 4628.12]  to see,
[4628.28 --> 4630.26]  you know,
[4630.30 --> 4630.92]  would people,
[4631.16 --> 4632.10]  would people notice
[4632.10 --> 4632.78]  the shift
[4632.78 --> 4634.18]  when the writing
[4634.18 --> 4635.78]  stopped being human?
[4636.80 --> 4637.68]  Or if I,
[4637.78 --> 4638.10]  if I,
[4638.34 --> 4638.88]  if like,
[4639.06 --> 4640.62]  was I just being fussy?
[4640.74 --> 4640.86]  Like,
[4640.92 --> 4642.04]  am I the only one
[4642.04 --> 4642.80]  who would have noticed?
[4643.14 --> 4643.44]  You know,
[4643.52 --> 4644.12]  you know what I mean?
[4644.34 --> 4644.52]  Like,
[4644.56 --> 4645.76]  cause I could clearly tell
[4645.76 --> 4646.46]  that there was
[4646.46 --> 4647.56]  a decrease in quality,
[4648.36 --> 4650.42]  but would a typical
[4650.42 --> 4651.24]  audience member
[4651.24 --> 4653.04]  notice that I just
[4653.04 --> 4655.06]  let it fill in the blanks?
[4655.22 --> 4655.82]  One of the things
[4655.82 --> 4656.92]  that's tough about that
[4656.92 --> 4659.06]  is would a typical
[4659.06 --> 4659.46]  audience,
[4659.46 --> 4660.16]  audience member
[4660.16 --> 4661.46]  consciously notice
[4661.46 --> 4665.24]  is not actually
[4665.24 --> 4666.22]  the question
[4666.22 --> 4666.90]  that matters
[4666.90 --> 4667.80]  in my mind.
[4668.48 --> 4668.84]  Yeah,
[4669.02 --> 4669.22]  no,
[4669.28 --> 4670.06]  I think that's a fair point.
[4670.46 --> 4671.64]  Because are they going to
[4671.64 --> 4672.62]  subconsciously notice
[4672.62 --> 4673.58]  the quality of the video
[4673.58 --> 4674.52]  has gone down?
[4674.76 --> 4675.68]  They don't recognize
[4675.68 --> 4676.16]  that it's written
[4676.16 --> 4676.98]  by an AI now,
[4677.04 --> 4677.62]  but they know that
[4677.62 --> 4678.64]  the quality of the video
[4678.64 --> 4679.12]  has gone down
[4679.12 --> 4679.82]  and they click off
[4679.82 --> 4680.36]  and they leave.
[4681.10 --> 4681.54]  And it's like,
[4681.62 --> 4681.80]  it's,
[4681.98 --> 4682.32]  that's,
[4682.38 --> 4683.54]  that's very difficult
[4683.54 --> 4684.24]  to,
[4684.24 --> 4685.68]  to measure.
[4685.68 --> 4687.16]  But I suspect
[4687.16 --> 4688.04]  would happen.
[4689.22 --> 4689.30]  But,
[4689.38 --> 4689.56]  yeah,
[4689.70 --> 4690.04]  but then,
[4690.18 --> 4690.58]  but it's,
[4690.64 --> 4691.18]  but there's so many,
[4691.24 --> 4692.04]  there's too many variables
[4692.04 --> 4693.46]  for you to say definitively,
[4693.52 --> 4693.72]  you know,
[4693.76 --> 4694.78]  that's what caused it
[4694.78 --> 4695.94]  or that's what didn't cause it.
[4696.32 --> 4696.70]  Oh,
[4696.78 --> 4697.28]  God.
[4697.88 --> 4698.84]  You know what sucks?
[4699.68 --> 4700.68]  I think you could
[4700.68 --> 4702.14]  actually test this now
[4702.14 --> 4705.24]  using YouTube's
[4705.24 --> 4706.60]  AB video
[4706.60 --> 4708.08]  stuff.
[4708.08 --> 4709.16]  Oh,
[4709.16 --> 4709.56]  interesting.
[4711.82 --> 4712.10]  Oh,
[4712.32 --> 4712.74]  okay.
[4714.92 --> 4715.26]  Well,
[4715.26 --> 4717.52]  cool.
[4722.64 --> 4723.18]  That's neat.
[4723.94 --> 4725.08]  Moving on.
[4726.36 --> 4726.80]  Yeah.
[4727.96 --> 4728.68]  I don't think anyone
[4728.68 --> 4729.86]  wanted that answer.
[4732.00 --> 4733.32]  Maybe it's happening
[4733.32 --> 4734.52]  right now.
[4735.68 --> 4736.20]  Yeah.
[4736.70 --> 4736.96]  I mean,
[4736.96 --> 4737.64]  in all likelihood
[4737.64 --> 4738.18]  it is,
[4738.22 --> 4738.66]  I guess.
[4741.96 --> 4742.84]  Do you want to go
[4742.84 --> 4743.86]  totally off topic?
[4743.96 --> 4744.28]  Do you want to just
[4744.28 --> 4744.88]  talk about your trip?
[4745.22 --> 4745.74]  How's China?
[4746.36 --> 4746.98]  How's it going over there?
[4747.06 --> 4747.36]  Yeah.
[4747.48 --> 4747.72]  Yeah.
[4747.72 --> 4748.04]  Let's,
[4748.14 --> 4749.10]  let's talk about the trip.
[4750.72 --> 4752.52]  This was the,
[4752.64 --> 4755.12]  the craziest trip
[4755.12 --> 4756.16]  that I have ever done.
[4756.34 --> 4757.72]  And that includes
[4757.72 --> 4758.58]  like some of the
[4758.58 --> 4759.84]  bizarro land stuff
[4759.84 --> 4760.38]  I've done,
[4760.38 --> 4762.80]  like to and from Germany
[4762.80 --> 4764.26]  in less than 48 hours,
[4764.44 --> 4765.44]  including making a video
[4765.44 --> 4766.28]  while I was there.
[4766.28 --> 4767.90]  Like this is
[4767.90 --> 4770.12]  an insane
[4770.12 --> 4771.60]  trip that I'm on
[4771.60 --> 4772.08]  right now.
[4773.82 --> 4774.74]  Let me just see
[4774.74 --> 4775.24]  if I can,
[4775.34 --> 4776.16]  I can find my,
[4776.16 --> 4777.18]  my schedule doc.
[4777.26 --> 4777.92]  So here,
[4778.58 --> 4779.84]  I'm in China.
[4782.34 --> 4783.04]  All right.
[4783.18 --> 4784.64]  So on Saturday,
[4785.24 --> 4787.14]  I left.
[4787.14 --> 4788.76]  So that was like Saturday,
[4788.76 --> 4790.26]  but like Saturday,
[4791.04 --> 4791.88]  red eye.
[4792.66 --> 4792.96]  So,
[4793.60 --> 4795.34]  so after when show,
[4795.42 --> 4795.80]  basically,
[4795.80 --> 4796.52]  I went home,
[4796.60 --> 4797.50]  I packed,
[4797.66 --> 4799.30]  and then I had a flight
[4799.30 --> 4802.10]  at 1 40 AM Saturday.
[4802.48 --> 4803.16]  All right.
[4803.32 --> 4803.88]  So that was,
[4803.94 --> 4804.14]  so this,
[4804.26 --> 4805.62]  this was one week ago.
[4806.06 --> 4806.78]  It's been,
[4806.78 --> 4811.74]  so we had an 18 plus
[4811.74 --> 4812.76]  hour travel.
[4813.10 --> 4815.04]  So that's on top of being,
[4815.12 --> 4815.32]  you know,
[4815.36 --> 4816.26]  two and a half hours early
[4816.26 --> 4817.28]  for an international flight
[4817.28 --> 4817.68]  or whatever.
[4817.68 --> 4818.90]  Like I was two and a half
[4818.90 --> 4819.56]  hours early.
[4819.66 --> 4820.28]  So let's call it,
[4820.36 --> 4822.12]  let's call it 20 hours.
[4822.96 --> 4824.70]  So 20 hours of travel.
[4824.96 --> 4825.52]  We,
[4826.20 --> 4827.04]  with a connection,
[4827.24 --> 4828.68]  we arrived in,
[4828.68 --> 4829.26]  in,
[4829.26 --> 4830.00]  uh,
[4830.24 --> 4830.66]  Yibin.
[4831.82 --> 4832.82]  We slept.
[4833.26 --> 4835.36]  So sleep is actually
[4835.36 --> 4836.92]  on the schedule.
[4837.04 --> 4839.02]  Like this schedule is nuts.
[4839.14 --> 4840.36]  It's down to the minute.
[4840.36 --> 4842.80]  Like it'll have like 15 minutes
[4842.80 --> 4844.84]  to check in six hours,
[4844.96 --> 4846.90]  45 minutes of sleep.
[4847.36 --> 4847.66]  Um,
[4847.70 --> 4847.96]  so,
[4848.10 --> 4850.10]  so our first night was,
[4850.10 --> 4851.06]  um,
[4851.76 --> 4854.02]  at the Yibin University town hotel.
[4854.48 --> 4856.52]  We had nine hours scheduled for sleep,
[4856.60 --> 4857.52]  but that's like,
[4857.52 --> 4860.94]  that includes any time that you need to,
[4861.02 --> 4861.16]  you know,
[4861.22 --> 4862.80]  shower and brush your teeth and whatever.
[4862.94 --> 4863.40]  So basically,
[4863.52 --> 4863.72]  you know,
[4863.78 --> 4864.70]  eight hours of sleep.
[4865.36 --> 4866.44]  Then at,
[4866.50 --> 4866.82]  uh,
[4866.90 --> 4867.52]  730,
[4867.68 --> 4868.84]  we had,
[4868.94 --> 4869.12]  uh,
[4869.18 --> 4870.98]  our ex Jimmy factory tour.
[4871.84 --> 4874.90]  I had no idea that ex Jimmy was this big.
[4875.62 --> 4876.00]  Um,
[4876.16 --> 4876.84]  like I,
[4876.88 --> 4877.66]  I knew that,
[4877.80 --> 4878.08]  you know,
[4878.08 --> 4879.28]  over the last few years,
[4879.28 --> 4881.80]  they had gone from being kind of,
[4882.30 --> 4882.54]  you know,
[4882.66 --> 4882.84]  yeah,
[4882.94 --> 4883.28]  whatever,
[4883.72 --> 4886.92]  like China brand projectors to,
[4886.92 --> 4888.04]  especially,
[4888.04 --> 4890.70]  I think it was their Titan Noir.
[4891.20 --> 4891.60]  Uh,
[4891.60 --> 4892.10]  we did a,
[4892.16 --> 4893.48]  it was a sponsored short circuit.
[4893.62 --> 4894.40]  So full disclosure,
[4894.54 --> 4895.72]  this was a sponsored video,
[4895.72 --> 4899.44]  but it has nothing to do with what I'm talking about right now.
[4899.44 --> 4900.04]  And I was like,
[4900.06 --> 4903.12]  I was blown away by the progress that they've made.
[4903.12 --> 4903.38]  The,
[4903.42 --> 4907.62]  the price point that they're delivering like full on lens shift at,
[4907.98 --> 4909.84]  in my opinion,
[4910.42 --> 4914.00]  dramatically increases the viability of,
[4914.00 --> 4915.98]  of projectors as a solution,
[4915.98 --> 4924.42]  because anything without lens shift is always going to be a compromise unless it is perfectly professionally mounted.
[4924.92 --> 4931.72]  And by the time you could afford someone to spend their entire day perfectly aligning a projector that doesn't have lens shift,
[4931.78 --> 4933.82]  you might as well just get a projector with lens shift.
[4933.82 --> 4934.32]  Like it's,
[4934.32 --> 4937.74]  it is such a game changer of a feature on projectors.
[4938.44 --> 4938.86]  Um,
[4939.44 --> 4940.04]  anyway,
[4940.16 --> 4940.54]  so we,
[4940.54 --> 4942.04]  we toured the ex Jimmy factory,
[4942.20 --> 4943.94]  which was incredible.
[4944.38 --> 4945.94]  Then after,
[4946.08 --> 4947.64]  so that went till 6 PM.
[4947.64 --> 4954.44]  Then we had an hour and a half to drive to the Yibin airport.
[4954.44 --> 4956.82]  Then we had to fly out.
[4956.82 --> 4960.68]  So we had a two and a half hour flight to Shenzhen.
[4960.68 --> 4964.16]  So then we stayed at the Sheraton Shenzhen.
[4964.16 --> 4964.68]  Uh,
[4964.68 --> 4969.42]  we had six hours and 45 minutes scheduled for sleep that time.
[4969.42 --> 4970.62]  Um,
[4970.62 --> 4972.28]  and then,
[4972.28 --> 4972.78]  uh,
[4972.78 --> 4974.12]  we had our DJI tour.
[4974.26 --> 4979.30]  So filming at the Wu Tong pavilion and at their sky city headquarters.
[4979.96 --> 4982.98]  So we got briefed on a bunch of DJI stuff.
[4982.98 --> 4987.10]  And then we went and we flew some drones and checked out some cool drone stuff.
[4987.60 --> 4988.10]  Um,
[4988.70 --> 4989.00]  their,
[4989.00 --> 4990.42]  their new pocket camera,
[4990.78 --> 4990.94]  wait,
[4991.08 --> 4991.56]  Oh yeah,
[4991.56 --> 4992.16]  that's out already.
[4992.26 --> 4992.42]  Yeah.
[4992.42 --> 4992.56]  Yeah.
[4992.56 --> 4996.10]  Their new pocket camera is like freaking incredible.
[4996.26 --> 4997.66]  It has a dual lens system now.
[4998.06 --> 4998.82]  All right.
[4998.82 --> 5002.06]  So then we had to hold on,
[5002.66 --> 5009.62]  drive for almost three hours to we use you or something like that.
[5009.62 --> 5010.74]  So somewhere else.
[5011.12 --> 5014.90]  Then the next day we went to this AIO cooler company,
[5015.26 --> 5015.60]  Tacomas.
[5016.20 --> 5019.56]  So we had seven hours and 15 minutes scheduled for sleep that night.
[5020.32 --> 5022.14]  So we went to their headquarters.
[5022.14 --> 5023.52]  Then we went to their factory.
[5023.82 --> 5024.92]  Then we,
[5024.92 --> 5026.00]  uh,
[5026.00 --> 5030.22]  drove to Dongguan.
[5030.98 --> 5031.30]  Yeah.
[5031.90 --> 5033.06]  Then we had,
[5033.22 --> 5033.78]  see Sonic.
[5034.22 --> 5036.52]  Then we flew to,
[5036.52 --> 5037.80]  uh,
[5039.04 --> 5039.80]  Hangzhou,
[5040.10 --> 5040.58]  I think.
[5041.34 --> 5041.90]  Uh,
[5041.94 --> 5042.76]  then we had,
[5042.84 --> 5043.54]  um,
[5044.46 --> 5044.94]  Unitree.
[5045.74 --> 5046.90]  And that was it.
[5046.98 --> 5047.44]  So we did,
[5047.52 --> 5047.66]  yeah,
[5047.72 --> 5050.84]  we did five videos at,
[5050.84 --> 5051.70]  um,
[5052.06 --> 5053.52]  I can't even remember them all now.
[5053.58 --> 5055.12]  This week has been such a blur.
[5055.80 --> 5056.16]  Uh,
[5056.20 --> 5056.76]  so what was,
[5056.86 --> 5057.82]  what was the first one again?
[5057.90 --> 5058.06]  Right.
[5058.66 --> 5059.12]  X Jimmy,
[5059.58 --> 5060.28]  DJI,
[5060.84 --> 5061.42]  Tacomas,
[5062.00 --> 5062.80]  Seasonic,
[5063.20 --> 5064.68]  and Unitree.
[5065.28 --> 5065.52]  Uh,
[5065.56 --> 5068.34]  Unitree's demo room was incredible by the way.
[5068.90 --> 5074.38]  And the whole time there's just been like barely enough time to just get up in the morning,
[5074.38 --> 5077.14]  maybe eat like a banana or something.
[5077.80 --> 5078.20]  Um,
[5078.22 --> 5084.86]  I packed like a box of protein bars with me and they have absolutely saved my life on this trip because I just like haven't had time to eat a lot of the time.
[5085.32 --> 5085.68]  Um,
[5085.68 --> 5088.26]  so just like grab a banana or an energy bar or something.
[5088.86 --> 5089.22]  Um,
[5089.38 --> 5091.36]  go get a briefing for the morning,
[5091.94 --> 5093.00]  shoot in the afternoon,
[5093.68 --> 5094.90]  hopefully get some dinner,
[5095.52 --> 5095.96]  um,
[5095.96 --> 5097.74]  and then travel to the next place.
[5098.58 --> 5099.02]  I,
[5099.14 --> 5100.72]  I don't know how we survived it.
[5100.72 --> 5101.90]  At the end of every day,
[5102.32 --> 5102.74]  we would,
[5102.74 --> 5103.58]  um,
[5103.70 --> 5104.34]  it's been,
[5104.40 --> 5104.58]  uh,
[5104.58 --> 5104.86]  me,
[5105.08 --> 5105.42]  Sammy,
[5105.94 --> 5106.12]  uh,
[5106.12 --> 5107.30]  Jack from the business team.
[5107.30 --> 5108.98]  And then Henry has been the shooter.
[5109.16 --> 5110.94]  They've been absolute troopers.
[5111.22 --> 5112.78]  And every day at the end of the day,
[5112.78 --> 5113.48]  I was like,
[5113.50 --> 5113.82]  okay,
[5114.74 --> 5115.66]  20% boys,
[5115.78 --> 5116.46]  20%,
[5116.46 --> 5117.96]  40%.
[5117.96 --> 5118.58]  Yeah.
[5118.66 --> 5119.32]  40%.
[5119.32 --> 5119.70]  Hey,
[5119.74 --> 5120.36]  it's hump day.
[5120.62 --> 5121.46]  60%.
[5121.46 --> 5121.94]  Let's go.
[5122.04 --> 5122.40]  Let's go.
[5122.70 --> 5123.90]  I'm just trying to like,
[5124.16 --> 5127.90]  keep the energy up.
[5130.64 --> 5131.32]  That's cool.
[5132.16 --> 5132.60]  I,
[5132.60 --> 5135.60]  and then the whole time I came into this sick,
[5135.70 --> 5136.84]  which sucked.
[5137.52 --> 5137.90]  Um,
[5137.96 --> 5141.08]  but I've been slowly recovering as we've,
[5141.20 --> 5142.12]  as we made our way through it.
[5142.28 --> 5146.30]  Probably the funniest part of the entire trip though,
[5146.30 --> 5151.30]  was our meal at the restaurant after DJI.
[5151.44 --> 5153.00]  So this is halfway through the trip.
[5153.16 --> 5154.18]  So far,
[5154.40 --> 5156.28]  nobody's gotten food sick.
[5156.82 --> 5157.34]  Nobody's,
[5157.42 --> 5157.86]  you know,
[5158.00 --> 5159.18]  lost a passport,
[5159.68 --> 5159.94]  you know,
[5159.94 --> 5161.16]  nothing catastrophic.
[5162.12 --> 5163.90]  Knock on some wood here real quick.
[5164.56 --> 5164.96]  Um,
[5165.32 --> 5166.72]  we finish up with DJI.
[5166.82 --> 5167.58]  They've all got to kind of,
[5167.62 --> 5167.78]  you know,
[5167.78 --> 5168.68]  go back to their families,
[5168.82 --> 5169.10]  presumably,
[5169.26 --> 5169.60]  or whatever.
[5169.60 --> 5177.02]  And we're just in kind of a relatively rural spot because our filming location at this like,
[5177.36 --> 5178.46]  pavilion thing,
[5178.96 --> 5179.26]  uh,
[5179.26 --> 5180.02]  it's beautiful,
[5180.14 --> 5180.30]  man.
[5180.34 --> 5183.48]  Some of the footage off of there is just going to be just gorgeous,
[5183.66 --> 5184.00]  incredible.
[5184.56 --> 5185.00]  Um,
[5185.12 --> 5185.28]  the,
[5185.36 --> 5185.46]  yeah,
[5185.50 --> 5186.64]  the Wu Tong pavilion.
[5187.02 --> 5187.50]  Look at,
[5187.54 --> 5188.30]  look at pictures of it.
[5188.34 --> 5189.14]  It looks amazing.
[5189.78 --> 5190.16]  Um,
[5190.36 --> 5191.24]  but it's kind of,
[5191.30 --> 5195.34]  we just like drove down off of this like mountain and we're just kind of in the middle of nowhere.
[5196.30 --> 5200.36]  And we're just in this parking lot that's across the street from a bunch of,
[5200.36 --> 5201.04]  uh,
[5201.08 --> 5202.86]  like little sort of restaurants.
[5203.20 --> 5204.26]  So we kind of,
[5204.70 --> 5209.16]  we have all of our bags with us because we're traveling everywhere with all of our luggage.
[5209.90 --> 5210.30]  Um,
[5210.82 --> 5218.84]  we have an extra luggage by this point because bloody Sammy could not say no to all the swag from Tacomas.
[5218.84 --> 5219.88]  And I was like,
[5220.16 --> 5220.54]  buddy,
[5220.66 --> 5222.28]  how many hats do you need?
[5222.38 --> 5222.76]  Like,
[5222.94 --> 5223.90]  just leave it.
[5224.10 --> 5227.02]  We can't carry extra stuff around with us for the rest of the trip.
[5227.50 --> 5230.06]  And Tacomas accommodating as they are.
[5230.16 --> 5230.58]  We're like,
[5230.66 --> 5230.86]  Oh,
[5230.92 --> 5232.94]  we actually have branded luggages.
[5233.06 --> 5234.60]  We'll just give you an extra luggage.
[5234.84 --> 5237.26]  So we've got this extra stupid luggage.
[5237.70 --> 5238.52]  So we've got all this like,
[5238.52 --> 5239.30]  let's go Sammy.
[5241.20 --> 5241.88]  Bloody hell,
[5241.98 --> 5242.12]  man.
[5242.78 --> 5245.02]  And so we're just like,
[5245.06 --> 5245.20]  okay,
[5245.20 --> 5245.32]  well,
[5245.34 --> 5246.26]  we can't go far.
[5246.40 --> 5246.64]  Like,
[5246.64 --> 5250.78]  we don't want to deal with trying to find our own Uber or whatever.
[5250.78 --> 5251.30]  Like we've,
[5251.30 --> 5252.80]  we've got a ride coming in a while.
[5253.18 --> 5254.20]  And so we're just like,
[5254.22 --> 5254.48]  okay,
[5254.50 --> 5254.78]  let's,
[5254.88 --> 5255.24]  let's just,
[5255.34 --> 5256.70]  let's scope out these restaurants.
[5256.76 --> 5257.54]  There's like maybe,
[5257.76 --> 5258.62]  I don't know,
[5258.68 --> 5260.24]  five or six of them in a row here.
[5261.40 --> 5261.80]  And,
[5261.80 --> 5262.64]  uh,
[5262.64 --> 5267.86]  while Henry speaks Chinese and Jack speaks a little bit,
[5268.04 --> 5269.20]  neither of them reads it.
[5269.30 --> 5272.60]  So we're all kind of relying on just like translate services.
[5273.54 --> 5273.90]  And,
[5273.90 --> 5275.88]  um,
[5277.38 --> 5277.58]  Oh,
[5277.64 --> 5279.18]  Sammy says that was before the luggage.
[5279.26 --> 5279.86]  Are you sure?
[5280.06 --> 5282.40]  I'm pretty sure we already had your stupid luggage.
[5282.68 --> 5283.94]  Was DJI second?
[5284.20 --> 5284.44]  Oh,
[5284.50 --> 5284.94]  you know what?
[5284.98 --> 5285.38]  He's right.
[5285.42 --> 5286.22]  That's before the luggage.
[5286.30 --> 5286.48]  Okay.
[5286.50 --> 5287.82]  So it was going to get worse.
[5288.38 --> 5291.64]  The point is we've got all this luggage and it's a lot of luggage.
[5292.64 --> 5293.38]  But all right.
[5293.38 --> 5293.74]  So we,
[5293.84 --> 5297.60]  so we scope out all the restaurants and we're just kind of like,
[5297.64 --> 5298.42]  none of them are,
[5298.42 --> 5302.68]  are like a typical touristy area where you'll have like the menu posted in
[5302.68 --> 5304.24]  front of the restaurant or anything like that.
[5304.36 --> 5308.94]  So we ultimately chose one just based on which one had customers in it
[5308.94 --> 5309.26]  already.
[5309.66 --> 5312.02]  There were a couple of tables occupied at this one.
[5312.40 --> 5315.16]  And so we kind of walk in and they're like,
[5315.18 --> 5315.36]  like,
[5315.38 --> 5316.42]  like super welcoming.
[5316.42 --> 5317.56]  And then we realized like,
[5317.64 --> 5322.96]  as we sit down at the table that like all of the people at the various
[5322.96 --> 5327.58]  tables inside here have like gotten up to attend to us.
[5327.70 --> 5331.28]  So it turns out it was all just like family members or something that were
[5331.28 --> 5332.24]  just all there.
[5332.62 --> 5333.90]  And we're kind of like,
[5334.00 --> 5334.22]  Oh,
[5334.34 --> 5334.68]  uh,
[5334.68 --> 5334.98]  okay.
[5335.18 --> 5338.42]  So Henry's working his way through trying to order.
[5338.42 --> 5339.42]  And like,
[5340.08 --> 5343.46]  just because you speak Chinese doesn't necessarily mean that you speak
[5343.46 --> 5345.50]  exactly perfect,
[5345.60 --> 5349.14]  a perfect match for whatever dialect in whatever part of China you're in.
[5349.22 --> 5350.92]  And we were in half a different,
[5351.06 --> 5352.28]  half a dozen different parts of China.
[5352.44 --> 5352.76]  So,
[5353.26 --> 5353.56]  you know,
[5353.74 --> 5355.92]  it was a little bit of a struggle for him at this one.
[5356.62 --> 5357.98]  And we,
[5358.08 --> 5359.40]  we get as far as like,
[5359.42 --> 5359.62]  okay,
[5359.62 --> 5360.70]  they've brought us our dishes,
[5360.70 --> 5361.28]  which were,
[5361.42 --> 5362.68]  which were a shrink wrapped.
[5362.68 --> 5364.80]  So like our spoons,
[5365.48 --> 5365.62]  our,
[5365.76 --> 5369.12]  our plates and our bowls were all shrink wrapped and they bring us like a
[5369.12 --> 5370.40]  boiling thing of water.
[5371.02 --> 5371.50]  Um,
[5371.50 --> 5371.72]  and,
[5371.80 --> 5372.56]  and like a tub.
[5372.70 --> 5373.36]  So we're,
[5373.50 --> 5376.40]  so we've got to like put boiling water over the dishes.
[5376.40 --> 5377.14]  So we've got our,
[5377.32 --> 5379.14]  we've got our boiled dishes.
[5379.38 --> 5379.82]  Okay.
[5379.96 --> 5380.48]  At our,
[5380.60 --> 5380.80]  and,
[5381.30 --> 5382.16]  and we're kind of like,
[5382.18 --> 5382.46]  okay.
[5383.18 --> 5383.66]  Um,
[5383.96 --> 5386.44]  so menu.
[5387.18 --> 5388.04]  And hold on.
[5388.10 --> 5390.24]  A lot of people are confused by that.
[5390.32 --> 5391.08]  So they,
[5391.08 --> 5394.92]  they clean them and then wrap them so that they like ideally stay
[5394.92 --> 5395.36]  cleaned,
[5395.36 --> 5397.74]  but then they don't expect you to trust them.
[5398.12 --> 5402.68]  So you unwrap them and then like clean it yourself effectively by
[5402.68 --> 5403.90]  putting it through boiling water.
[5403.98 --> 5404.54]  That's kind of neat.
[5404.96 --> 5405.18]  Yeah.
[5406.66 --> 5407.10]  Anyway,
[5407.22 --> 5407.50]  so we're,
[5407.58 --> 5408.36]  so we're sitting in here,
[5408.42 --> 5409.12]  we've got our dishes.
[5409.12 --> 5409.46]  Okay.
[5409.48 --> 5410.52]  So we've made it that far.
[5410.78 --> 5415.12]  There's like AI generated like animals all over one of the walls.
[5415.56 --> 5418.86]  So presumably these are all the types of animals that we can eat.
[5419.00 --> 5420.56]  And then over on the other side,
[5420.56 --> 5424.38]  there's some pictures that don't look like AI of like various dishes.
[5424.58 --> 5426.04]  And we're kind of sitting there and we're like,
[5426.06 --> 5426.34]  okay,
[5426.92 --> 5430.02]  so menu maybe,
[5430.42 --> 5430.62]  uh,
[5430.62 --> 5431.62]  do you have a menu?
[5431.62 --> 5432.00]  And they're like,
[5432.02 --> 5432.12]  Oh,
[5432.12 --> 5433.24]  we're still working on that.
[5433.42 --> 5434.60]  And we kind of go,
[5435.10 --> 5436.84]  what?
[5437.34 --> 5438.22]  And they're just like,
[5438.42 --> 5438.56]  no,
[5438.66 --> 5438.76]  no,
[5438.76 --> 5439.00]  just,
[5439.12 --> 5440.76]  just let us know what you want to eat.
[5441.18 --> 5441.54]  And,
[5441.66 --> 5441.98]  uh,
[5441.98 --> 5443.10]  and we'll make it for you.
[5443.10 --> 5444.08]  And we kind of go,
[5444.46 --> 5445.66]  um,
[5445.76 --> 5446.08]  what?
[5446.58 --> 5447.68]  And so Sammy,
[5448.16 --> 5448.96]  Sammy is like,
[5449.10 --> 5449.40]  uh,
[5449.40 --> 5449.70]  okay,
[5450.02 --> 5450.24]  well,
[5450.30 --> 5450.48]  like,
[5450.52 --> 5451.12]  what about that?
[5451.22 --> 5452.06]  What about that dish?
[5452.44 --> 5452.62]  Oh,
[5452.64 --> 5453.60]  we don't have that dish.
[5454.26 --> 5455.18]  We kind of go,
[5455.78 --> 5455.90]  well,
[5455.92 --> 5457.66]  why is there a picture of it on the wall?
[5457.96 --> 5461.26]  So you've got pictures on the wall of food you can't make.
[5461.50 --> 5462.72]  You've got no menu,
[5462.86 --> 5464.04]  but you're just like,
[5464.04 --> 5464.42]  Oh yeah.
[5464.52 --> 5466.90]  Tell us and we'll make anything except,
[5467.40 --> 5471.38]  except the thing that there's a picture of on the wall.
[5471.48 --> 5472.00]  And like,
[5472.04 --> 5472.18]  I'm,
[5472.18 --> 5473.26]  I'm joking with the guys.
[5473.26 --> 5473.74]  I'm just like,
[5473.80 --> 5474.10]  so what?
[5474.16 --> 5475.32]  Like if I order a pizza,
[5475.56 --> 5476.56]  are they going to make a pizza?
[5476.66 --> 5477.10]  Like you gotta,
[5477.36 --> 5479.16]  you gotta narrow it down a little bit.
[5479.70 --> 5480.10]  Um,
[5481.28 --> 5482.96]  Sammy says he sent a picture on teams.
[5483.08 --> 5483.36]  I don't know.
[5483.42 --> 5483.54]  I'm,
[5483.68 --> 5484.70]  I did not get the message.
[5484.82 --> 5484.92]  Oh,
[5484.92 --> 5485.68]  he sent it to Dan.
[5485.68 --> 5487.70]  He sent it to me of the plastic wrapped,
[5487.70 --> 5488.44]  uh,
[5488.44 --> 5488.90]  cutlery.
[5489.08 --> 5489.26]  This is,
[5489.32 --> 5490.98]  this is very normal in China,
[5491.12 --> 5491.76]  to be clear.
[5491.90 --> 5492.96]  I can find that out.
[5493.14 --> 5493.50]  Yeah.
[5493.62 --> 5493.78]  Okay.
[5493.78 --> 5494.44]  Give me a second here.
[5495.82 --> 5496.16]  Um,
[5496.42 --> 5496.80]  anyway,
[5497.00 --> 5497.34]  so,
[5498.02 --> 5500.52]  so we're at the point now where we're just kind of sitting here going,
[5500.62 --> 5501.74]  is this even a restaurant?
[5502.76 --> 5503.38]  Because we're,
[5503.44 --> 5505.76]  we're looking around at like some of the signage.
[5505.84 --> 5508.00]  We're looking a little more closely and it's,
[5508.12 --> 5509.22]  there's a lot of science.
[5509.56 --> 5511.54]  There's a lot of signage about like a lion's club.
[5512.04 --> 5512.40]  Um,
[5512.40 --> 5515.16]  but not a lot of signage about like a restaurant,
[5515.16 --> 5516.12]  but like,
[5516.34 --> 5518.04]  there's definitely the pictures of the food.
[5518.84 --> 5519.24]  Um,
[5519.64 --> 5520.64]  anyway,
[5520.64 --> 5523.44]  we get a little bit farther into our conversation with them.
[5523.44 --> 5523.88]  Um,
[5523.88 --> 5527.62]  and basically we realized that they're offering to like,
[5527.70 --> 5534.66]  go to like a market and buy whatever food we want to eat and then like,
[5534.70 --> 5535.28]  go make it.
[5535.28 --> 5538.66]  And we're kind of sitting here going like,
[5538.66 --> 5539.82]  are we in someone's house?
[5540.06 --> 5540.54]  Like clear,
[5540.86 --> 5542.64]  like it clearly set up as a restaurant.
[5542.64 --> 5544.52]  Like there's all these like round tables and stuff.
[5544.84 --> 5545.98]  So finally,
[5545.98 --> 5547.00]  we're just like,
[5547.10 --> 5547.46]  um,
[5547.54 --> 5547.90]  okay.
[5548.06 --> 5549.56]  We ordered like a few dishes.
[5549.56 --> 5550.90]  We ordered like a Kung Pao chicken,
[5551.78 --> 5552.10]  uh,
[5552.14 --> 5552.64]  like some,
[5552.78 --> 5553.84]  some vegetable dish,
[5553.84 --> 5554.60]  like cucumber,
[5554.88 --> 5556.06]  seasoned cucumber thing.
[5556.54 --> 5557.06]  And,
[5557.18 --> 5557.74]  um,
[5558.06 --> 5559.60]  and they take our order and,
[5559.84 --> 5561.86]  and they go away and literally like leave,
[5562.00 --> 5565.92]  they leave the restaurant to like go to the market to,
[5565.98 --> 5566.88]  to buy the food.
[5566.88 --> 5569.48]  And at some point,
[5569.48 --> 5569.76]  I think,
[5569.80 --> 5572.52]  I think Henry kind of goes,
[5572.74 --> 5573.72]  wait,
[5573.82 --> 5576.10]  did we discuss price at any point?
[5576.64 --> 5577.74]  And so the,
[5577.84 --> 5578.90]  I guess the daughter,
[5579.04 --> 5579.78]  like the young,
[5579.94 --> 5581.02]  the young lady,
[5581.02 --> 5581.86]  um,
[5581.96 --> 5582.30]  kind of,
[5582.36 --> 5582.50]  he,
[5582.50 --> 5585.28]  he flags her down and she comes to the table and he kind of goes like,
[5585.76 --> 5588.26]  how much is the food?
[5588.58 --> 5589.26]  And she,
[5589.36 --> 5592.32]  she just apparently isn't Chinese.
[5592.32 --> 5593.28]  So I didn't understand it,
[5593.28 --> 5602.30]  but apparently basically just like started to answer him and just like trailed off and then just like left and went into the back.
[5602.98 --> 5612.10]  And we don't think anybody was there at that point because everyone else had left in the front to go shopping for the food that they were going to make.
[5612.76 --> 5613.28]  Um,
[5613.64 --> 5615.98]  and so I don't know if she ever returned,
[5615.98 --> 5617.18]  but they,
[5617.62 --> 5618.00]  but,
[5618.12 --> 5618.32]  but,
[5618.32 --> 5619.32]  but,
[5619.32 --> 5622.28]  but what we did get an answer from,
[5622.32 --> 5624.94]  the people coming back with the grocery bags of,
[5624.94 --> 5625.52]  of food,
[5625.52 --> 5626.54]  um,
[5626.72 --> 5627.00]  they,
[5627.06 --> 5627.80]  they did make the food.
[5627.86 --> 5628.74]  It was actually pretty quick.
[5628.88 --> 5633.26]  I think it only took about 25 minutes from ordering to bring the food to the table,
[5633.32 --> 5634.06]  maybe 20 minutes.
[5634.20 --> 5635.66]  So that included shopping.
[5635.66 --> 5637.58]  So it was very efficient,
[5638.00 --> 5639.30]  a very efficient system.
[5640.06 --> 5640.50]  Um,
[5640.76 --> 5642.26]  food was okay.
[5642.76 --> 5643.36]  Uh,
[5643.36 --> 5643.78]  and,
[5643.92 --> 5645.10]  and we ended up,
[5645.10 --> 5647.06]  I think paying a 15 extra,
[5647.06 --> 5648.48]  um,
[5648.48 --> 5649.90]  compared to what they quoted us.
[5649.98 --> 5651.96]  They just like gave us a higher price.
[5652.54 --> 5653.16]  And Henry was like,
[5653.18 --> 5654.22]  I can argue with them.
[5654.26 --> 5654.54]  I'm like,
[5654.64 --> 5655.00]  no,
[5655.18 --> 5655.40]  no,
[5655.50 --> 5656.06]  just like,
[5656.10 --> 5657.30]  yeah,
[5657.38 --> 5658.06]  just whatever.
[5658.06 --> 5659.02]  At this point,
[5659.02 --> 5661.62]  they were like tripping over themselves to,
[5661.68 --> 5663.12]  to accommodate us for,
[5663.22 --> 5663.76]  for the rice.
[5663.84 --> 5665.26]  They just brought out like a,
[5665.26 --> 5666.08]  like a rice cooker.
[5666.54 --> 5667.20]  Like they just,
[5667.30 --> 5667.98]  they brought it out.
[5668.06 --> 5669.00]  They didn't put it on our table.
[5669.02 --> 5670.74]  They just like put it on the table next to us.
[5670.78 --> 5671.76]  Didn't say anything.
[5672.14 --> 5675.56]  Just assumed that we would assume that to know,
[5675.56 --> 5676.24]  to just go,
[5676.52 --> 5677.86]  there's just a scoop inside it.
[5677.88 --> 5678.38]  So we just go,
[5678.48 --> 5679.44]  we scoop our own rice.
[5679.44 --> 5680.56]  I just,
[5680.56 --> 5680.60]  I just,
[5680.60 --> 5680.70]  I just,
[5680.70 --> 5681.18]  I just,
[5681.18 --> 5685.24]  sounds awesome.
[5685.36 --> 5685.70]  You know what?
[5685.74 --> 5686.40]  It was pretty good.
[5686.62 --> 5689.62]  If the chunks of meat had been a little bit bigger in the Kung Pao chicken,
[5689.72 --> 5691.96]  I would have given it like an A minus actually.
[5692.08 --> 5693.22]  It was like pretty solid,
[5693.22 --> 5694.32]  but,
[5694.42 --> 5694.82]  uh,
[5695.50 --> 5695.70]  it,
[5695.74 --> 5696.24]  it was,
[5696.36 --> 5700.60]  it was the most bizarre restaurant experience I think I've ever had.
[5700.64 --> 5704.32]  Like I have gone to a place once in Taipei that didn't have a menu.
[5704.32 --> 5707.02]  You just like tell the chef what you want them to make.
[5707.74 --> 5708.12]  And,
[5708.22 --> 5708.70]  um,
[5708.88 --> 5711.56]  but at least they like had all the ingredients,
[5711.56 --> 5712.04]  like,
[5712.52 --> 5712.72]  like,
[5712.84 --> 5714.98]  like subway sandwich style.
[5715.16 --> 5716.00]  So you just be like,
[5716.04 --> 5716.16]  yeah,
[5716.16 --> 5716.82]  I want that.
[5716.82 --> 5717.48]  And like,
[5717.54 --> 5717.82]  you know,
[5717.82 --> 5718.46]  some of that,
[5718.46 --> 5719.88]  and I want it seasoned this way.
[5719.92 --> 5721.70]  And they would like make that for you.
[5721.84 --> 5724.00]  Whereas these guys were just like straight up.
[5724.10 --> 5725.56]  There's a grocery store next door.
[5725.66 --> 5727.98]  We will go get anything you want and we'll cook it for you.
[5728.26 --> 5729.72]  Sammy is mentioning the spicy.
[5731.16 --> 5731.56]  Crazy.
[5732.02 --> 5732.92]  It was too spicy.
[5733.10 --> 5733.48]  Oh yeah.
[5733.60 --> 5736.08]  So apparently there was some debate from the,
[5736.20 --> 5737.40]  from the people at the restaurant,
[5737.54 --> 5738.72]  how spicy they should make it.
[5739.06 --> 5741.28]  I think we asked for mild spice,
[5741.42 --> 5743.94]  but then they brought us like Kung Pao chicken.
[5744.10 --> 5744.60]  Like it was a,
[5744.70 --> 5745.50]  it was spicy.
[5745.58 --> 5746.14]  It was delicious.
[5746.36 --> 5747.26]  I like spicy.
[5747.38 --> 5747.72]  So I was,
[5747.80 --> 5748.52]  I was good with it,
[5748.52 --> 5749.16]  but,
[5749.20 --> 5749.44]  uh,
[5749.44 --> 5751.86]  Jack like could not eat it.
[5752.04 --> 5756.68]  And apparently there was some debate when he was like clearly struggling a
[5756.68 --> 5757.08]  little bit,
[5757.12 --> 5757.58]  like,
[5757.82 --> 5757.98]  Oh,
[5758.02 --> 5759.36]  how spicy did you make it?
[5759.48 --> 5760.16]  And they're like,
[5760.22 --> 5760.34]  well,
[5760.36 --> 5761.30]  it's not Kung Pao chicken.
[5761.30 --> 5761.84]  If it's,
[5761.90 --> 5762.08]  you know,
[5762.08 --> 5763.44]  it doesn't have proper spice in it.
[5763.50 --> 5766.98]  So they just kind of ignored our instructions apparently with respect to the
[5766.98 --> 5767.40]  spiciness,
[5767.40 --> 5768.72]  but I was okay with that.
[5773.84 --> 5774.20]  Oh,
[5774.26 --> 5775.24]  it was an experience.
[5775.74 --> 5776.16]  Sammy's.
[5776.26 --> 5776.38]  See,
[5776.48 --> 5777.28]  but that's awesome.
[5777.66 --> 5778.42]  Is insane.
[5779.56 --> 5781.92]  There's going to be a float plane exclusive vlog.
[5782.16 --> 5782.48]  Oh,
[5782.48 --> 5783.86]  I'm not going to want to miss it.
[5784.42 --> 5784.54]  It,
[5784.54 --> 5784.76]  it,
[5784.76 --> 5786.32]  we've logged the entire rest.
[5786.36 --> 5786.52]  Like,
[5786.52 --> 5788.90]  I think that's going to be its own separate vlog video.
[5789.16 --> 5789.96]  Just this meal,
[5790.04 --> 5792.80]  because it was crazy.
[5793.26 --> 5793.82]  Like it,
[5793.88 --> 5794.96]  it kept going,
[5795.08 --> 5797.38]  getting to new levels of bizarre.
[5797.84 --> 5798.66]  That's fantastic.
[5799.38 --> 5799.82]  I,
[5799.82 --> 5800.06]  I,
[5800.06 --> 5800.44]  I,
[5800.44 --> 5800.72]  I,
[5800.72 --> 5802.12]  I love stuff like that.
[5803.94 --> 5804.56]  That's great.
[5804.62 --> 5806.36]  It was an unforgettable experience.
[5806.36 --> 5815.30]  I didn't think Kung Lao chicken was like a thing in China.
[5816.04 --> 5816.94]  I thought that was like,
[5816.94 --> 5818.58]  Kung Lao chicken is an authentic dish.
[5818.92 --> 5819.46]  It's just the,
[5819.46 --> 5823.54]  the way that it's made at like American Chinese food restaurants is not the
[5823.54 --> 5823.74]  same.
[5824.00 --> 5824.26]  Okay.
[5824.52 --> 5824.96]  And it's,
[5824.96 --> 5827.74]  it's one of those ones where even within China regionally,
[5827.86 --> 5828.62]  it's like,
[5828.90 --> 5832.58]  it might be more saucy or it might actually be quite dry or,
[5832.58 --> 5833.04]  you know,
[5833.04 --> 5833.28]  whatever,
[5833.38 --> 5834.46]  like there's different styles.
[5834.46 --> 5834.82]  Yeah.
[5836.36 --> 5841.34]  AI could not outline that video.
[5841.48 --> 5844.68]  AI could never imagine that video.
[5847.82 --> 5848.58]  That's yeah.
[5848.70 --> 5849.20]  Those are the,
[5849.32 --> 5849.90]  those are,
[5850.04 --> 5851.08]  those are perfect things.
[5851.86 --> 5854.48]  This might be a good opportunity to tackle some of the sponsors.
[5854.48 --> 5855.66]  If you want to move over to that.
[5855.74 --> 5856.10]  Oh yeah.
[5856.20 --> 5858.48]  We should probably talk about some of the sponsors for the show today.
[5859.00 --> 5860.42]  Speaking of unforgettable things,
[5860.42 --> 5861.54]  I would never forget.
[5861.82 --> 5862.38]  Who'd got dev.
[5862.86 --> 5865.74]  Are you looking to pick up a new hobby or maybe you feel like it's time for a
[5865.74 --> 5866.32]  career change?
[5866.66 --> 5871.96]  Our sponsor boot.dev can help you learn backend web development in the Python and
[5871.96 --> 5873.48]  go programming languages.
[5873.48 --> 5877.24]  Thing about learning how to code is that you really benefit from getting hands-on
[5877.24 --> 5877.74]  experience,
[5877.74 --> 5879.06]  but that can seem daunting,
[5879.06 --> 5882.74]  especially when you have limited knowledge and learning something that feels like a
[5882.74 --> 5885.24]  whole new language may even sound boring to you.
[5885.24 --> 5886.24]  Well,
[5886.24 --> 5887.24]  with boot.dev,
[5887.24 --> 5890.84]  you can be eased into the learning in a gamified way where you earn XP,
[5890.84 --> 5891.88]  you level up,
[5891.88 --> 5892.68]  you get achievements.
[5892.68 --> 5895.08]  So even if the first task seems easy,
[5895.08 --> 5901.18]  you don't even realize that you're building a foundation as you scratch that dopamine itch
[5901.18 --> 5901.84]  in your brain.
[5902.06 --> 5905.94]  There's even a social element to the learning with bi-monthly boss fight events,
[5906.06 --> 5909.10]  and they want every student to feel like they're getting their money's worth.
[5909.10 --> 5912.38]  So every course has a free demo and there's a 30 day,
[5912.38 --> 5914.14]  no questions asked return policy.
[5914.14 --> 5919.78]  So click the link in the video description and use code WANSHOW to get 25% off your first
[5919.78 --> 5921.78]  month or a year with boot.dev.
[5921.78 --> 5924.02]  The show is also brought to you by Stream.
[5924.02 --> 5929.02]  There's a chance that you may have used this sponsor without even realizing it.
[5929.02 --> 5932.14]  And that's because Stream is helping tons of existing apps out there.
[5932.14 --> 5937.10]  Every time you message someone in a fitness app or hop on a video call inside some community
[5937.10 --> 5939.02]  app or scroll a feed,
[5939.02 --> 5940.70]  something's got an eye on all that.
[5940.70 --> 5941.90]  And for a lot of apps,
[5941.90 --> 5942.62]  it's Stream.
[5942.62 --> 5948.22]  Things like chat, video calling, activity feeds, and moderation tools can all be added
[5948.22 --> 5952.46]  using Stream, which is helpful if you're building an app because it can take months of work building
[5952.46 --> 5957.82]  up these pieces of an application and can often be just feel just like such an unnecessarily
[5957.82 --> 5959.82]  tedious aspect of your workflow.
[5959.82 --> 5965.10]  Stream will get you read receipts, typing indicators, group calls, and all of that
[5965.10 --> 5969.10]  unglamorous stuff as a pre-packaged system.
[5969.10 --> 5970.54]  They even have agent skills.
[5970.54 --> 5973.18]  So if you want your AI agent to take more off of your plate.
[5973.18 --> 5980.38]  Something else worth checking out, Vision Agents, Stream's open source Python framework for building real-time AI agents that watch and
[5980.38 --> 5981.58]  listen to live video.
[5981.58 --> 5984.38]  And that can be up and running with just a few lines of code.
[5984.38 --> 5993.98]  So it's free to get started at getstream.io and you can check it out at the link down.
[5993.98 --> 5996.22]  All right.
[5996.22 --> 5996.78]  Okay.
[5996.78 --> 5996.86]  Okay.
[5996.86 --> 5997.10]  Okay.
[5997.10 --> 5997.74]  Hold on a second.
[5997.74 --> 6001.34]  Also, Bell Tricks in Flowplane Chat is responding to something.
[6001.34 --> 6001.66]  I don't know.
[6001.66 --> 6002.14]  It doesn't matter.
[6002.14 --> 6005.42]  Um, he's China's Colonel Sanders.
[6005.98 --> 6006.38]  Okay.
[6006.38 --> 6011.18]  Dan, can you bring up a bunch of pictures of Colonel Sanders, please?
[6011.66 --> 6012.78]  For the WAN Show viewers.
[6013.74 --> 6016.14]  Just search for pictures of Colonel Sanders.
[6016.14 --> 6017.02]  I can.
[6017.02 --> 6017.42]  Okay.
[6021.02 --> 6021.90]  And I got it.
[6022.94 --> 6023.18]  Okay.
[6023.18 --> 6027.42]  Henry has a conspiracy theory that Colonel Sanders is Chinese.
[6028.86 --> 6029.58]  Luke laptop.
[6029.58 --> 6030.30]  And you know what?
[6034.70 --> 6036.38]  He's got me kind of convinced.
[6036.62 --> 6037.82]  Look at some of the black and white ones.
[6037.82 --> 6039.10]  Look at the one four to the right.
[6039.58 --> 6039.98]  No, no.
[6039.98 --> 6040.46]  To the left.
[6042.06 --> 6042.30]  What?
[6042.30 --> 6043.18]  Look this one to the left.
[6045.66 --> 6045.98]  Nope.
[6045.98 --> 6046.38]  To the right.
[6047.02 --> 6050.70]  Yeah.
[6050.70 --> 6051.02]  Yeah.
[6051.02 --> 6051.58]  Click that one.
[6052.78 --> 6053.98]  Like, hold up.
[6053.98 --> 6055.42]  Hold up a second here.
[6058.14 --> 6058.46]  Ah.
[6058.78 --> 6059.66]  Ah, the ads.
[6061.66 --> 6062.06]  Anyway.
[6062.30 --> 6062.54]  Sorry.
[6062.54 --> 6064.46]  That's just, it was just a funny conversation.
[6065.42 --> 6068.14]  Henry's been trying to convince us that Colonel Sanders is Chinese.
[6068.70 --> 6069.18]  That's it.
[6073.02 --> 6073.34]  All right.
[6073.34 --> 6075.18]  Let's, uh, let's jump into another topic.
[6077.02 --> 6077.58]  Luke.
[6077.58 --> 6077.98]  Luke.
[6077.98 --> 6081.10]  You want to pick one?
[6081.10 --> 6082.30]  Um, sure.
[6082.30 --> 6082.70]  Yeah.
[6082.70 --> 6091.02]  I mean, I want to bring one up that isn't actually in the doc originally, because I think this
[6091.02 --> 6095.82]  happened to like after the doc was done, but I've had this linked to me during the show
[6095.82 --> 6097.02]  by three different people.
[6097.02 --> 6099.58]  Uh, sorry.
[6099.58 --> 6109.42]  Uh, so I wanted to bring it up because it seems decently important.
[6109.42 --> 6114.70]  Um, I'm going to get this on the screen share set up as well.
[6114.70 --> 6122.62]  Um, because we don't have, uh, uh, you know, a topic prepped for this, but, um, updated Google
[6122.62 --> 6125.74]  privacy policy says your Gmail might be used for advertising.
[6126.46 --> 6130.94]  I also read on a different article that this might also apply to your Google photos.
[6131.58 --> 6134.70]  Um, but yeah, things are changing here.
[6134.70 --> 6140.46]  I don't have a ton to say because I haven't read this or as Technica post.
[6141.02 --> 6156.62]  Um, but it's, I, it's been such a powerful time for self hosting and home lab and self hosting
[6156.62 --> 6159.74]  and home lab is getting incredibly approachable.
[6159.74 --> 6166.06]  And yeah, Linus has his fancy investment disclosure for HexOS and that's great.
[6166.06 --> 6168.62]  And it seems to be working well for a lot of people.
[6168.62 --> 6173.98]  There are also a lot of other solutions that are making home labbing stuff easier and more approachable.
[6173.98 --> 6181.10]  Um, I think the, the, the world of agents and vibe coding and stuff has also made things far easier.
[6181.10 --> 6189.66]  Um, and I think for a lot of people, it's going to be time to get away from some of these systems.
[6189.66 --> 6193.58]  Um, yeah.
[6195.58 --> 6199.82]  On October 16th, Google issued an update to his privacy policy spotted by Android authority.
[6200.78 --> 6205.90]  The ad personalization section used to include a clear limit on data from certain apps.
[6206.62 --> 6211.82]  Um, in quotes, we don't show you personalized ads based on content from your drive, Gmail or photos.
[6213.34 --> 6216.54]  The document said now Google has updated it with the following language.
[6216.54 --> 6222.14]  Um, we don't show you personalized ads based on the content from drive, Gmail or Google photos,
[6222.14 --> 6227.10]  unless you choose to make data from these services available to other Google services that support
[6227.10 --> 6228.06]  personalized ads.
[6228.06 --> 6237.34]  Um, that is going to involve a lot of people by default.
[6237.34 --> 6244.30]  Um, because linking your apps together for convenience is a very normal thing.
[6244.30 --> 6257.18]  Um, yeah, I, I am wondering, Luke, you know how we've had a lot of business meetings on
[6257.18 --> 6267.58]  WAN show about, you know, getting rid of either Microsoft Office 365 or Google G suite.
[6267.58 --> 6268.06]  Yeah.
[6268.06 --> 6269.98]  Is it time to just get rid of both?
[6269.98 --> 6271.66]  It might be.
[6271.66 --> 6277.74]  Like, I don't know how we can, it's, it's only going to get worse.
[6277.74 --> 6284.54]  Like, that's the thing about the encrappification trend is that it never seems to turn backward.
[6285.18 --> 6287.90]  It just gets worse.
[6291.02 --> 6293.34]  Yeah, it's, um, I think, I think my problem is
[6295.34 --> 6295.74]  that like,
[6295.74 --> 6303.42]  I don't know.
[6303.42 --> 6305.42]  It's like, do you sit in the terrible analogy?
[6305.42 --> 6309.98]  Do you sit in the poison and slowly boil, or do you try to see if you can make it through the wall of fire?
[6309.98 --> 6311.58]  Because like, I, I, I don't
[6314.06 --> 6322.54]  think there is a solution that would replace G suite and all of the things that we use G suite for.
[6323.66 --> 6323.98]  Yeah.
[6324.94 --> 6328.14]  That would be up to par.
[6328.14 --> 6329.98]  I really just don't think.
[6329.98 --> 6333.26]  But does it need to be like, okay, so here's the thing.
[6333.26 --> 6336.54]  I actually, I had this, I had this conversation with, um,
[6337.66 --> 6344.62]  with just some other tech media folks at the, um, at the RTX spark event of all places.
[6344.62 --> 6352.30]  And I was talking about how LMG used to be on the cutting edge of just like, you know,
[6352.30 --> 6357.74]  YouTuber business, um, processes and workflows and tools.
[6357.74 --> 6365.26]  Like, like we went to 8K just so that we could, so we could get cut by the bleeding edge.
[6365.26 --> 6371.26]  Just so that we could, you know, see how much it would, it would break a typical mass.
[6371.26 --> 6376.38]  And how much we'd have to upgrade our workstations and our, and our networking in order to accommodate it.
[6376.38 --> 6379.82]  You know, where's that leadership these days?
[6379.82 --> 6385.66]  Where is us taking on the challenge of actually doing something about this?
[6385.66 --> 6390.46]  Everybody complains Adobe sucks, Microsoft sucks, Google sucks.
[6390.46 --> 6391.10]  They all suck.
[6391.10 --> 6392.78]  Oh, subscriptions are too bad.
[6392.78 --> 6393.98]  What are we doing about it?
[6395.26 --> 6396.86]  How are we leading by example?
[6396.86 --> 6401.10]  We're not, we're just, we're just sucking it up.
[6401.10 --> 6402.06]  We're just paying for it.
[6402.06 --> 6407.02]  And I feel like we've, I feel like we've lost our edge a little bit.
[6409.02 --> 6409.26]  Yeah.
[6409.26 --> 6414.62]  I mean, if we want to, if we want to take that stance as a company, we can move off of both of them.
[6414.62 --> 6415.74]  We can move off of Microsoft.
[6415.74 --> 6417.02]  We can move off of G suite.
[6417.02 --> 6420.70]  There are a few different options we could go for.
[6421.58 --> 6427.66]  Like it, it feels like that's, it feels like that's what the old LMG would have done.
[6428.22 --> 6432.70]  It would have, it would have found a scrappier solution.
[6432.70 --> 6436.62]  It would have found a solution that did not require a subscription.
[6436.62 --> 6440.22]  Like, do you remember when we were choosing a platform to host the forum?
[6440.86 --> 6446.22]  We were like, no, we're not choosing anything that requires an ongoing subscription.
[6446.22 --> 6448.54]  We're going to like self-host it as much as we can.
[6450.78 --> 6453.42]  Like we would not have accepted this stuff.
[6454.94 --> 6455.50]  I don't know.
[6455.50 --> 6456.14]  Like, I don't know.
[6458.78 --> 6463.74]  When we, when I chose team viewer, it was like, okay, I'll suck it up.
[6463.74 --> 6465.98]  As long as I can buy a perpetual license.
[6468.70 --> 6470.38]  Like we didn't accept this.
[6472.06 --> 6472.38]  Yeah.
[6475.66 --> 6479.90]  I do think the software landscape has changed pretty significantly.
[6479.90 --> 6485.18]  Um, I do think like there were alternatives to things that we chose.
[6485.18 --> 6488.62]  I think that might be, I don't completely disagree with you, but I think it might be a
[6488.62 --> 6493.98]  little bit flowery, flowery language for what we used to do because envision power board charges yearly.
[6496.14 --> 6500.30]  Um, they don't, they don't, you know, they're not going to take the software,
[6500.30 --> 6501.98]  which was a mistake for them down.
[6501.98 --> 6505.42]  Um, but they, uh,
[6508.06 --> 6510.22]  You get, you don't get security updates anymore after.
[6510.22 --> 6511.02]  Yeah.
[6511.02 --> 6513.90]  Which is like, you should take it down, you know?
[6513.90 --> 6517.02]  Um, we also went with like the cheapest option for hosting.
[6517.02 --> 6521.98]  Like we were actually self hosting it for a while, which caused some major problems.
[6521.98 --> 6525.10]  What the test bench under my desk wasn't good enough.
[6525.10 --> 6526.94]  What are you talking about?
[6526.94 --> 6527.10]  Yeah.
[6527.82 --> 6530.94]  Um, yeah, I don't know.
[6530.94 --> 6533.90]  I'm not, I'm not completely against it.
[6533.90 --> 6535.18]  Um, cool.
[6535.18 --> 6539.18]  Homer says, but old LMG only needed to make those updates to a dozen or so employees.
[6539.18 --> 6540.06]  Isn't scaling issue.
[6540.06 --> 6540.22]  Now.
[6540.22 --> 6540.86]  Yeah, it is.
[6541.74 --> 6546.54]  It's also like, it's also, um, a group think problem.
[6548.62 --> 6549.02]  And
[6549.02 --> 6559.82]  there are people at the company that just don't care and they want their software to work well.
[6560.62 --> 6562.62]  And they, they don't care about anything else.
[6563.10 --> 6565.74]  And I, I actually bet you that's a decent amount of people.
[6565.74 --> 6569.02]  Um, you know, it's, it's not, it's not these days.
[6569.02 --> 6570.78]  I mean, we got here for a reason.
[6570.78 --> 6571.42]  Yeah.
[6571.42 --> 6573.50]  It's not six dudes in a house anymore.
[6573.50 --> 6578.78]  Um, we're, we had the resources to, you know, just buy this,
[6578.78 --> 6579.98]  this, the good one.
[6579.98 --> 6581.82]  So we just started buying the good one.
[6582.62 --> 6582.94]  Yeah.
[6582.94 --> 6583.42]  And like, I mean,
[6583.42 --> 6586.86]  What is this name?
[6589.26 --> 6592.86]  Raphael Lou, uh, in full print chats that Linux is calling.
[6592.86 --> 6594.14]  See, but like, even that's a problem.
[6594.14 --> 6597.10]  Like, let's say, let's say we put Linux on every single computer at work.
[6597.10 --> 6601.90]  That's impossible because Linus will have to walk near them at some point in time
[6601.90 --> 6603.82]  and they will just immediately shatter.
[6604.86 --> 6606.46]  So none of the computers at work will work.
[6606.46 --> 6608.30]  Uh, which is, which is a problem.
[6608.30 --> 6609.74]  It's crazy, dude.
[6609.74 --> 6610.54]  I've witnessed it now.
[6611.50 --> 6618.38]  Well, I mean, I, I, I've even had, um, I mean, Wade from Dank Pod's fame and, and garbage time
[6618.38 --> 6619.66]  and many, many, many other things.
[6619.66 --> 6622.94]  Uh, he was talking about how, like, he had this rock solid
[6623.98 --> 6625.90]  driving computer that was totally fine forever.
[6625.90 --> 6627.10]  And then you got close to it.
[6627.10 --> 6629.34]  It just failed immediately.
[6631.18 --> 6631.98]  I don't understand.
[6631.98 --> 6638.38]  It's like, it's, it's one of those things where I felt so gaslit for so long because I hadn't,
[6638.38 --> 6641.50]  I hadn't like caught it on camera enough times yet.
[6641.50 --> 6644.14]  And people just would not believe me.
[6644.14 --> 6645.34]  Even you didn't believe me.
[6645.34 --> 6647.82]  I'd be like, no, I didn't do anything.
[6647.82 --> 6650.78]  And people were like, you must've done, you must've did something.
[6650.78 --> 6655.02]  And I'm like, no, I actually didn't do anything.
[6655.02 --> 6660.38]  I, I still, I still won't say that I understand, but I have witnessed.
[6660.38 --> 6664.14]  I will, I will absolutely say that I have witnessed.
[6664.14 --> 6666.70]  Um, but yeah, it's, it's tough.
[6666.70 --> 6672.46]  And, and then like you, you get people who, like, we have people at the company who, you
[6672.46 --> 6674.62]  know, we have both cause we're weird.
[6674.62 --> 6682.38]  Um, but they, they've never used Google suite and they've used office in some form or outlook
[6682.38 --> 6689.58]  in some form for 20 plus years and moving to Google suite is a problem.
[6691.50 --> 6691.82]  Yeah.
[6691.82 --> 6701.34]  Think about the usability and convenience and comfortable nature of Google suite.
[6701.34 --> 6703.74]  And then imagine taking the thing that they know away,
[6704.38 --> 6708.30]  taking probably the easiest version of this software in the world away.
[6708.30 --> 6713.42]  And then putting them on something that is objectively more difficult to use.
[6714.14 --> 6718.14]  Every, every alternative that I've seen, I, I would do it.
[6718.14 --> 6719.58]  It's impossible for it to be objective.
[6719.58 --> 6719.82]  Yeah.
[6719.82 --> 6721.02]  But you know what I'm saying?
[6721.02 --> 6724.46]  Um, they are way rougher around the edges.
[6724.46 --> 6725.10]  They all are.
[6729.98 --> 6730.46]  Um,
[6731.50 --> 6733.82]  and you know, like that'll, that'll get better over time and stuff.
[6733.82 --> 6738.94]  But, um, and there's certain stuff that we're just not going to be able to get away with.
[6738.94 --> 6743.90]  Like if I told the, you know, the engineering team, like you're not allowed to have solid works.
[6744.46 --> 6747.18]  Like, okay, well, you're not allowed to have products.
[6747.18 --> 6753.10]  And, um, something that most people don't understand is we also run solid works PDM here,
[6753.10 --> 6755.74]  which means that that has to run on windows server.
[6756.46 --> 6761.66]  So we have a specific solid works PDM windows server just to support other stuff.
[6761.66 --> 6763.74]  Wancho has to run on windows.
[6763.74 --> 6767.74]  Um, so like you don't even get to have Linux company-wide.
[6767.74 --> 6769.66]  You still got to support both and two kinds of servers.
[6769.66 --> 6771.26]  Wait, why does Wancho have to run on windows?
[6771.26 --> 6775.26]  Vmix is windows only just because of how it interacts with the GPU drivers,
[6775.26 --> 6778.14]  because it's fully, that's one of the reasons it's so stable.
[6778.14 --> 6780.54]  It's like, it just runs on the GPU.
[6780.54 --> 6781.50]  It's like CUDA.
[6782.06 --> 6784.70]  You can't run AI on AMD kind of thing.
[6785.98 --> 6788.30]  Some driver, low level exploit.
[6788.30 --> 6788.86]  I don't know.
[6788.86 --> 6791.18]  Got it.
[6792.46 --> 6793.82]  So you can't win.
[6794.38 --> 6795.10]  You can win.
[6796.14 --> 6796.38]  Yeah.
[6796.38 --> 6796.94]  So it's tough.
[6796.94 --> 6798.06]  You can only win.
[6798.06 --> 6798.78]  I don't, um,
[6803.82 --> 6805.50]  I'm not, I'm not, uh,
[6809.10 --> 6816.62]  I'm not particularly married to either one, but I am somewhat married to not having the amount of
[6816.62 --> 6820.46]  IT tickets we will have by adopting certain other ones.
[6820.46 --> 6826.70]  Um, and I think that problem also honestly scales to basically everything.
[6826.70 --> 6834.30]  Like if you walk into the editing den on Monday and say, yo, we're not using Premiere anymore.
[6834.30 --> 6835.18]  Yeah.
[6835.18 --> 6835.42]  Yeah.
[6835.42 --> 6839.26]  Get on, uh, Davinci resolve, figure it out.
[6840.70 --> 6841.26]  See ya.
[6841.26 --> 6843.26]  You can't have any Adobe applications anymore.
[6844.22 --> 6844.70]  Um,
[6847.02 --> 6848.38]  good luck getting videos out.
[6848.38 --> 6849.34]  Um,
[6849.34 --> 6852.46]  Oh, I mean, we'd clearly have to change people's KPIs.
[6852.46 --> 6856.46]  Like we'd, we'd basically have to have a month where you're basically just like,
[6857.02 --> 6857.42]  yeah.
[6857.42 --> 6860.22]  Uh, any work we get done this month is a bonus.
[6860.22 --> 6860.70]  Yeah.
[6860.70 --> 6863.10]  Uh, it's a professional development month.
[6863.10 --> 6863.50]  Yeah.
[6863.50 --> 6870.38]  Maybe not a month for certain people, but for some people, I think it, it could take that long.
[6870.38 --> 6877.82]  I mean, when I tried to learn Davinci resolve coming from a premiere pro editor, the workflow,
[6877.82 --> 6880.46]  like you just can't switch over.
[6880.46 --> 6885.74]  It's like, if you were learning Davinci resolve first, you'd probably be faster than relearning
[6885.74 --> 6887.90]  just a decade of muscle memory.
[6888.54 --> 6889.98]  And yeah, I wouldn't be surprised.
[6889.98 --> 6893.58]  I mean, this is, this is why we, we just went through this argument.
[6893.58 --> 6896.06]  It was, it was like, honestly, so annoying.
[6896.06 --> 6900.70]  Um, there there's all these tools ripping off like Photoshop and premiere and all these
[6900.70 --> 6901.34]  other different things.
[6901.34 --> 6901.98]  Yeah.
[6901.98 --> 6906.86]  And there's all these comments and I, I love where your heart is guys.
[6907.82 --> 6911.50]  But the like, why don't you just, why don't you just use Gimp idiot?
[6912.06 --> 6914.78]  Um, it's not the same, bro.
[6914.78 --> 6919.02]  They, they want to, they want to vibe code rip off the thing that they know because the workflow
[6919.02 --> 6919.90]  is the same.
[6919.90 --> 6921.10]  The key binds are the same.
[6921.10 --> 6922.30]  The buttons are in the same spot.
[6922.30 --> 6925.98]  The, they should theoretically be able to expect the same result.
[6925.98 --> 6927.26]  When they do the same action.
[6927.26 --> 6931.02]  And you got to also remember that when you get to a certain level, you're not like using
[6931.02 --> 6931.90]  a tool anymore.
[6932.46 --> 6934.86]  Uh, you don't think about using the program.
[6934.86 --> 6936.70]  You just do the stuff in it.
[6936.70 --> 6941.02]  And as soon as you interrupt that with, oh, where's this button?
[6941.02 --> 6943.66]  Or what happens if I hold the alt key?
[6943.66 --> 6944.94]  You're not doing work.
[6944.94 --> 6946.38]  You're not learning software.
[6946.38 --> 6947.18]  Absolutely.
[6947.18 --> 6949.34]  It's like learning a new instrument or something like that.
[6949.34 --> 6953.10]  Nobody who uses Photoshop professionally thinks about using Photoshop.
[6953.10 --> 6954.62]  They just do photo manipulation.
[6955.26 --> 6958.14]  Um, and you're gonna, you're gonna change that and it's not good.
[6958.14 --> 6962.78]  Even though DaVinci Resolve is kind of more of an objectively better thing.
[6962.78 --> 6966.38]  The best software is the one that gets the job done.
[6966.38 --> 6968.54]  And it doesn't really matter.
[6971.74 --> 6972.06]  Yeah.
[6972.06 --> 6972.70]  Yeah.
[6972.70 --> 6975.34]  So it's, uh, damned if you do, damned if you don't.
[6975.34 --> 6976.78]  It's tough.
[6977.42 --> 6982.22]  And like, you know, it is trying to make some of these decisions.
[6982.86 --> 6988.14]  Um, I think it needs to happen at a team level as well.
[6988.70 --> 6994.14]  Um, like it can't make the premier decision for the editing team.
[6994.62 --> 6995.42]  Um, yeah.
[6995.42 --> 6999.82]  It can't make the solid works decision for the engineering team.
[6999.82 --> 7003.42]  Um, what about more of a slow transition?
[7003.42 --> 7006.30]  Like, okay, we would like to dump Adobe Premiere.
[7006.30 --> 7007.66]  Here's DaVinci Resolve.
[7008.14 --> 7011.58]  Um, you know, do a video a month in it.
[7011.58 --> 7017.02]  Or as far as my understanding goes, the, the editing team has poked at DaVinci Resolve a few
[7017.02 --> 7023.58]  times and is not, not unaware of Adobe costing a bunch of money and has considered it actively
[7023.58 --> 7029.34]  for a few years now and it just hasn't been a good enough fit for whatever reason.
[7029.34 --> 7030.86]  For, for when I was dealing with.
[7030.86 --> 7031.82]  I can't claim to understand.
[7032.38 --> 7032.54]  Yeah.
[7032.54 --> 7037.58]  When I was dealing with my editing team, I was experimenting using Premiere and then moving
[7037.58 --> 7041.74]  over to, uh, DaVinci Resolve as well, back when it was still kind of trash.
[7042.30 --> 7048.06]  Um, and some of the advantages for Premiere was the way that it handles footage.
[7048.06 --> 7052.14]  So one of the reasons Final Cut was kind of garbage is because you had to import as
[7052.14 --> 7053.98]  like proxy and stuff like that.
[7053.98 --> 7055.98]  And it handled your file management.
[7055.98 --> 7059.90]  Nice thing about Premiere is you just go like the folder is here and it goes, okay,
[7059.90 --> 7061.18]  start editing now.
[7061.18 --> 7064.14]  It doesn't have to think you don't have to generate anything.
[7064.14 --> 7066.14]  If a file changes, it updates anywhere.
[7066.14 --> 7069.58]  Anybody can pick up a project and it's also not GPU dependent.
[7069.58 --> 7073.42]  So you can kind of, you know, remote in and it works a little bit better.
[7073.42 --> 7079.82]  So like as a professional tool for a massive team of editors who are handing off projects,
[7079.82 --> 7084.62]  Premiere is just kind of more mature and you know, DaVinci Resolve is great.
[7084.62 --> 7091.74]  Um, and it is great now, but I think DaVinci Resolve is more of a, I'm editing a movie tool
[7092.38 --> 7095.34]  or I'm editing a TV show tool.
[7095.34 --> 7097.02]  Um, whereas we need it.
[7097.02 --> 7099.74]  Also, uh, it's all about the suite.
[7099.74 --> 7100.94]  Absolutely.
[7100.94 --> 7102.78]  Because it's not just Premiere.
[7102.78 --> 7110.38]  Our MoGarts are inserts and, and their templates and somebody updates the end of the titles.
[7110.38 --> 7114.38]  And then all the other editor does is just goes like blurp.
[7114.38 --> 7115.18]  Here you go.
[7115.18 --> 7116.22]  And then it's done.
[7116.94 --> 7118.22]  Um, yep.
[7119.26 --> 7120.78]  And that integration.
[7120.78 --> 7125.42]  So you can just work on something over in another application in the Adobe suite.
[7125.42 --> 7133.82]  And that asset is just in Premiere, um, is exactly where you're that's the thousand
[7133.82 --> 7137.42]  cuts that you die by if you don't just pay the Adobe tax.
[7137.42 --> 7139.10]  And that's why the Adobe tax is there.
[7140.94 --> 7148.14]  So we're not, we're not moving now, but it just feels like we're, we're slowly approaching
[7148.86 --> 7153.42]  the inevitable point where it can't keep going.
[7153.42 --> 7154.30]  The way that it is.
[7154.30 --> 7159.18]  And I, and I think we should be considering moving on basically everything to be clear.
[7159.18 --> 7163.98]  I just, we also need to think about the impact and, and, and making sure that we're making the
[7163.98 --> 7166.54]  move at the right time and in the right way.
[7167.10 --> 7170.14]  Um, because we're, we're kind of a big ship.
[7170.14 --> 7174.62]  That's, that's something I've been running into with, with trying to figure out the whole
[7175.34 --> 7180.46]  Microsoft and Google thing, trying to get onto one of them, even let alone bailing on both of
[7180.46 --> 7187.34]  them is that we're just the, we're a large ship and trying to turn this thing mid, uh, whatever.
[7187.34 --> 7189.90]  I don't know the analogy is falling apart, but it's, it's tough.
[7189.90 --> 7190.62]  It's not that easy.
[7190.62 --> 7193.66]  Um, I remember when float plane was like four people.
[7194.38 --> 7199.82]  Um, I think we switched chat programs like three times in a year that just barely mattered.
[7199.82 --> 7203.66]  Cause yeah, I don't know, whatever it just jump over
[7204.30 --> 7205.82]  three other people will be fine.
[7206.30 --> 7214.22]  Um, but trying to do that with a hundred plus people and a hundred plus people who have
[7215.18 --> 7221.34]  been like marinating on this platform for a long time and having built custom tools
[7221.34 --> 7224.86]  based around this thing, custom tools, custom workflows, all this type of stuff.
[7224.86 --> 7226.94]  And then you need to rip that out and put it something else.
[7226.94 --> 7228.38]  It's called lock in for a reason.
[7228.38 --> 7229.42]  It's difficult to break.
[7229.42 --> 7235.26]  Um, so I think we should, yeah, do it one thing at a time, but this should be something that we
[7235.26 --> 7236.22]  progress towards.
[7236.22 --> 7242.30]  I think in a lot of ways, because of AI assistance, because of vibe coding, because of, um,
[7243.34 --> 7246.86]  these companies getting really brutal about privacy policies, all these different things
[7246.86 --> 7247.82]  all happening at once.
[7248.46 --> 7254.86]  Um, self hosting and just alternatives in general are becoming much more interesting,
[7254.86 --> 7256.94]  much more attractive and much more viable.
[7257.42 --> 7260.78]  And we, along with basically everyone else should be responding to that.
[7260.78 --> 7262.78]  But yeah.
[7266.46 --> 7267.10]  Anyways.
[7268.06 --> 7268.78]  All right.
[7268.78 --> 7271.10]  We're about 30 minutes from hard out.
[7271.10 --> 7274.14]  We still haven't done CW, Flowplane or Sponsors 2.
[7275.74 --> 7276.54]  Oh God.
[7276.54 --> 7277.42]  3.4.
[7277.42 --> 7277.90]  Okay.
[7278.38 --> 7279.58]  Dan, tell us what to do.
[7282.06 --> 7284.30]  CW, Flowplane and Sponsors 3.4.
[7285.42 --> 7285.90]  Okay.
[7285.90 --> 7286.70]  Just get them out of the way.
[7286.70 --> 7288.78]  Time to talk about our CW announcements.
[7288.78 --> 7290.22]  Pretty big this week.
[7290.94 --> 7292.54]  Uh, do you have screen sharing up, Luke?
[7293.90 --> 7295.02]  Um, yes.
[7295.02 --> 7295.90]  Are you on top of it?
[7295.90 --> 7296.46]  Yep.
[7297.02 --> 7297.42]  All right.
[7297.42 --> 7298.30]  Huge.
[7298.86 --> 7305.90]  We are launching the coated hoodie and coated sweatpants available in dark green and sand
[7305.90 --> 7309.34]  with binary coat embroidery worked throughout the designs.
[7309.34 --> 7314.22]  They're both made from 100% cotton with the hoodie featuring a rib insert in the hood
[7314.22 --> 7318.94]  and the sweatpants featuring rib inserts down the side of the legs as part of the design.
[7318.94 --> 7324.62]  You can wear them separately or grab the matching set and look put together without having to think
[7324.62 --> 7326.06]  too hard about your outfit.
[7326.06 --> 7329.82]  Just throw them on and you are good to go.
[7329.82 --> 7336.30]  Uh, it says show the coated hoodie video by clicking the last item in the PDP photo gallery.
[7337.82 --> 7339.10]  We apparently did a video?
[7339.10 --> 7339.34]  Wow.
[7339.34 --> 7340.22]  We never do videos.
[7341.02 --> 7341.26]  Um.
[7341.26 --> 7343.58]  I believe in you.
[7343.58 --> 7344.46]  You got this.
[7346.78 --> 7347.10]  Yeah.
[7347.10 --> 7347.42]  Video.
[7348.62 --> 7349.42]  Hey, there we go.
[7349.42 --> 7351.02]  That's cool.
[7351.02 --> 7351.90]  We do videos now.
[7358.38 --> 7359.26]  Oh, good job, team.
[7363.34 --> 7365.10]  When did we start making such cool clothes?
[7368.94 --> 7371.26]  Um, since you stopped being so involved.
[7371.26 --> 7372.78]  Oh.
[7372.78 --> 7375.98]  That's so not actually true.
[7375.98 --> 7377.58]  Oh, he can't hit me.
[7377.58 --> 7378.62]  He's too far away.
[7379.58 --> 7382.14]  Cody's website for that thing you used to do.
[7382.14 --> 7386.62]  I was deeply involved in the creation of this one, smart guy.
[7386.62 --> 7390.54]  The company wouldn't have succeeded if you hadn't been involved.
[7390.54 --> 7391.26]  Yeah, team did a great job of it.
[7391.26 --> 7391.58]  Yeah.
[7391.58 --> 7393.10]  That looks awesome.
[7393.10 --> 7396.06]  We're also adding two new collars to our cargo pants.
[7396.70 --> 7398.46]  Black and elephant skin.
[7398.46 --> 7400.30]  I'm actually wearing the black ones right now.
[7400.30 --> 7402.46]  I freaking love them.
[7404.38 --> 7407.02]  So you can add some new options to your cargo rotation.
[7407.02 --> 7410.86]  And if you don't own a pair of our cargo pants yet, this is the perfect place to start.
[7410.86 --> 7416.38]  They got 21 pockets, tons of utility, and a durable, comfortable design.
[7416.38 --> 7423.66]  You can check out these new items in our October Drop collection at lmg.gg slash October Drop.
[7425.10 --> 7425.82]  Great new colors.
[7425.82 --> 7429.18]  Yes, they're expensive pants.
[7429.74 --> 7434.22]  They have a lot of pockets, and pockets are expensive.
[7435.18 --> 7435.66]  Who knew?
[7438.06 --> 7440.38]  I'm also supposed to do float plane announcements.
[7440.38 --> 7444.70]  Ni hao, woman, short tech man.
[7445.26 --> 7447.34]  Wo ji, huan, pian, pian.
[7447.34 --> 7452.22]  I have no idea what Sammy's writing here, and I almost certainly pronounced it wrong.
[7452.22 --> 7455.98]  From my very limited Chinese, that was pretty good.
[7455.98 --> 7464.06]  Now that I've been played in saying stupid things, let's showcase some game shows we played on float plane this week.
[7464.06 --> 7465.58]  Luke, are you on top of the screen?
[7465.58 --> 7466.54]  Yes.
[7466.54 --> 7469.74]  While working on it, it's in a window that isn't logged in.
[7469.74 --> 7474.06]  So this is a problem.
[7474.06 --> 7475.26]  Solid.
[7475.26 --> 7476.78]  All right.
[7476.78 --> 7478.70]  Well, I'll give the pitch for them first.
[7478.70 --> 7481.18]  Do you want to see who the smartest LMG employee is?
[7481.74 --> 7484.46]  Well, too bad, because we didn't ask those kinds of questions.
[7484.46 --> 7494.22]  But you can watch Riley host Who Wants to Be in a Family Jeopardy feud Millionaire of Fortune against Reese, Sven, and Steven?
[7494.70 --> 7498.14]  The battle of white men with various types of facial hair.
[7498.78 --> 7500.30]  What is this description, Sammy?
[7500.30 --> 7510.54]  It's a 35 minute battle asking questions ranging from Linus Torvalds versus Linus Sebastian to LTT Trivia to Who's That YouTuber?
[7512.38 --> 7526.70]  Or if you want to see two bearded men get wet for tech, Tech Roulette is back with episode four with four time champ Luke LaFalla going against Reese with questions where they not only have to guess which sound effect is played,
[7526.70 --> 7535.90]  but the tried and true tech acroc me where contents guess what a tech acro me means.
[7536.62 --> 7537.98]  What is he talking about?
[7537.98 --> 7539.34]  He means acronym.
[7539.34 --> 7544.06]  LMG.GG slash FP when guan ken yo shi de shi pin.
[7544.54 --> 7546.30]  I have no idea what any of that means.
[7551.42 --> 7552.30]  Good job, Sammy.
[7552.30 --> 7555.98]  Anyway, don't miss float plane exclusives.
[7555.98 --> 7559.42]  We're going to have some great blogs coming up from this trip as well.
[7559.42 --> 7561.82]  So check all that out.
[7562.46 --> 7564.22]  Good job, Sammy, I think.
[7564.22 --> 7566.14]  I assume you're doing good work.
[7566.14 --> 7567.18]  Good job, Sammy.
[7567.18 --> 7569.74]  You wanted me to get to the last couple sponsors too?
[7569.74 --> 7574.38]  Yeah, then we'll just get everything off of our plate and then you can just keep going until you want.
[7576.14 --> 7576.70]  All right.
[7576.70 --> 7577.90]  The show is brought to you by Scribe.
[7578.46 --> 7580.46]  Everyone on your team has work that needs to be done.
[7581.02 --> 7583.42]  More importantly, work that needs to be done correctly.
[7583.42 --> 7590.22]  Today's sponsor, Scribe is a specialized intelligent platform trusted by 94% of the Fortune 500.
[7590.22 --> 7593.58]  It takes out one of the trickier parts of onboarding and training.
[7593.58 --> 7595.02]  That is explaining.
[7595.02 --> 7599.50]  Instead of telling people how work gets done, Scribe can show them.
[7599.50 --> 7603.34]  Scribe captures workflows as work happens.
[7603.34 --> 7612.94]  So all you got to do to create your training docs is just do your tasks the way you normally would, whether that's processing an invoice or setting up a new user account.
[7612.94 --> 7618.06]  And Scribe will automatically generate a step-by-step guide with screenshots and instructions.
[7618.06 --> 7621.10]  And it can even blur sensitive information as it goes.
[7621.10 --> 7623.82]  So you just review it, edit it, and share.
[7623.82 --> 7629.82]  Scribe also provides on-screen guidance in real time, like showing a trainee exactly where it clicked.
[7630.38 --> 7635.90]  Plus, those captured workflows can give your AI agents a foundation in how your team actually works.
[7636.46 --> 7639.82]  You can learn more at scribe.how.wan.
[7639.82 --> 7645.82]  And make sure you mention the WAN Show to get your first month of Scribe Capture 3 on select plans.
[7645.82 --> 7650.62]  That's S-C-R-I-B-E dot how slash when.
[7653.98 --> 7656.94]  The show is also brought to you by Hammer on Guitars.
[7657.50 --> 7660.62]  We had a chance to make a unique product with this next sponsor.
[7661.02 --> 7665.34]  And they've even shown up and helped us with one of the games that we played at Whaleland.
[7665.98 --> 7671.58]  Hammer on Guitars makes custom guitars for classic games like Guitar Hero and Rock Band.
[7671.58 --> 7676.14]  But when I say custom, I mean you can get really creative with it.
[7676.14 --> 7678.30]  Like there's a bunch of colors to choose from.
[7678.30 --> 7683.18]  But not only that, you can change the style of your buttons and the inlay on the fretboard as well.
[7683.18 --> 7686.06]  If you want a double neck guitar, you can even do that.
[7686.06 --> 7687.50]  Or triple necks.
[7687.50 --> 7691.42]  You can model your guitar controller after the bass or guitar you actually play,
[7691.42 --> 7693.50]  or style it after your favorite musicians.
[7693.50 --> 7694.54]  The sky is the limit.
[7695.26 --> 7699.66]  They offer a one-year warranty and will ship you a replacement part if something is faulty.
[7699.66 --> 7705.02]  They're also big advocates of right to repair, which is really nice to see in the controller space.
[7705.66 --> 7708.78]  And if you don't fancy yourself as a creative visionary,
[7708.78 --> 7711.74]  they also do offer pre-designed and pre-built options.
[7711.74 --> 7713.02]  So go check them out.
[7713.02 --> 7714.38]  Have some fun with their guitar builder.
[7714.38 --> 7719.50]  And while you're at it, why not check out our $5 versus $500 Guitar Hero video,
[7720.78 --> 7722.38]  or controller video as well.
[7722.38 --> 7723.66]  The link will be in the description.
[7724.14 --> 7726.62]  That's definitely worth watching.
[7726.62 --> 7729.42]  I thought David and Riley did an absolutely outstanding job.
[7729.42 --> 7732.22]  That video did not get as many views as it deserved.
[7732.22 --> 7733.50]  So go watch it.
[7733.50 --> 7734.62]  It's a banger.
[7735.50 --> 7736.54]  Yeah, I thought it was really good.
[7736.54 --> 7736.86]  All right.
[7736.86 --> 7738.78]  It's, you know, yeah.
[7739.34 --> 7740.30]  Anyways.
[7740.30 --> 7740.54]  Okay.
[7741.26 --> 7743.42]  What do we got left in here that we want to really get through?
[7745.66 --> 7747.18]  Oh, sick.
[7747.18 --> 7751.74]  PS5 firmware 14.10 reportedly jailbroken in private.
[7751.74 --> 7753.26]  Hypervisor is still holding up.
[7753.26 --> 7764.62]  Sony has pushed PS5 firmware for 14.20 just days after a hacker known as Jazeen on Twitter showed off an unreleased jailbreak of 14.10.
[7764.62 --> 7766.30]  The arms race continues.
[7766.30 --> 7768.06]  People want physical games, Sony.
[7768.06 --> 7776.86]  The timing made people speculate that the release was in response to Jazeen's post, but the update actually seems to have been targeting another hacker's exploit.
[7778.06 --> 7780.86]  Jazeen's jailbreak can't run pirated games yet.
[7780.86 --> 7786.38]  He says he still needs to break a deeper layer of PS5 security called the Hypervisor.
[7786.38 --> 7799.10]  The bug that released 14.2 is probably meant to target was found by hacker ArcSama, the supreme version of Sam Altman.
[7799.50 --> 7799.98]  I'm kidding.
[7799.98 --> 7804.54]  And reportedly lets the PS5 run pirated games better than ever.
[7804.54 --> 7810.62]  ArcSama reported the bug to Sony's bug bounty program and sat on it until the patch came out.
[7810.62 --> 7814.06]  So he'd get paid for the disclosure rules of the bug bounty program.
[7814.06 --> 7814.78]  Makes sense.
[7814.78 --> 7823.90]  According to jailbreak news site one jailbreak, the bug hijacks the PS5's A53 chip, which normally unpacks official games in hardware.
[7823.90 --> 7829.74]  So they load fast, letting pirated games use the same fast path instead of slower workarounds.
[7830.54 --> 7832.86]  Not just piracy, but piracy premium.
[7834.70 --> 7835.58]  Yeah, that's fantastic.
[7835.58 --> 7839.10]  Anyways, I don't think we need to go through the rest of this, to be completely honest.
[7839.10 --> 7842.54]  But it's very, very interesting.
[7842.54 --> 7848.86]  I don't know if this is in response to getting rid of physical games.
[7848.86 --> 7859.26]  I don't know if this is in response to, it's probably more in response to them saying that, like, you know, you don't own your, you don't own the games that you bought and trying to fight that in court.
[7859.26 --> 7863.42]  But the people seem rather agitated with Sony at this time.
[7863.42 --> 7867.18]  And Sony's getting, getting the rough end of it.
[7867.18 --> 7869.34]  So this is, this is pretty interesting.
[7869.34 --> 7882.22]  And Nintendo's just eating popcorn, sitting there being anti-consumer in lots and lots of ways, but not the most anti-consumer right now.
[7882.22 --> 7883.66]  Yep.
[7883.66 --> 7885.66]  Yep, yep, yep.
[7885.66 --> 7886.22]  Yep, yep.
[7889.66 --> 7890.70]  I've got a fun one.
[7890.70 --> 7891.26]  Yeah.
[7891.26 --> 7892.46]  Speaking of anti-consumer.
[7892.46 --> 7900.70]  Uh, WhatsApp's help pages have been carrying hidden instructions meant for its AI support chatbot.
[7901.50 --> 7914.22]  Redact, a data deletion company, read all 545 pages linked from WhatsApp's help center and found 102 hidden blocks on 80 of those pages.
[7915.02 --> 7919.90]  Redact says that most of the hidden instructions were mundane, but two of them stood out.
[7920.86 --> 7931.42]  On the delete account page, the bot was told that if somebody had lost their phone and couldn't delete their account, it shouldn't recommend contacting a data protection regulator.
[7932.30 --> 7943.58]  On the reporting page, once a user mentioned a lawyer or a lawsuit, the bot could not reference privacy laws like the GDPR, even if the user brought them up.
[7944.54 --> 7955.34]  This contradicts WhatsApp's own European privacy policy, which explicitly tells users that they can complain to the Irish Data Protection Commission and names the GDPR.
[7956.06 --> 7962.46]  Since October 18th, all 120 or 102 blocks were removed from those 80 pages.
[7962.46 --> 7979.74]  A WhatsApp spokesperson told Wired the instructions were meant for its support chatbot and only appeared on the pages because of a bug that's been fixed, adding that it wants its support chatbots focused on providing the best advice to users about WhatsApp and not to offer legal advice.
[7979.74 --> 7996.62]  I feel that there is a limit to how intentionally done something can be before you can call it a bug.
[7996.62 --> 8000.98]  Or like, there's a point where you, before you can't call it a bug anymore.
[8001.30 --> 8009.18]  That that's like, like, if I, like, how many tattoos would I have to put on my body?
[8009.18 --> 8015.58]  Before I reach the point where I can't tell Yvonne they were an accident.
[8016.30 --> 8016.70]  You know?
[8016.70 --> 8021.74]  What is that like an everybody gets one scenario?
[8023.26 --> 8025.26]  Like, this is what I'm talking about.
[8025.26 --> 8027.78]  Like, when you've got, like, when it's on 80 pages.
[8028.98 --> 8029.46]  Right?
[8029.62 --> 8030.22]  Like, that's.
[8033.18 --> 8044.72]  How can we call it a bug when it specifically gives the chatbot instructions to, hey, this thing that that users can do, don't bring it up.
[8044.72 --> 8051.54]  And there are certain, there are elements of WhatsApp's excuse here that do make sense.
[8052.24 --> 8060.08]  I would want my chatbot on my website to completely avoid discussing any kind of legal action.
[8060.48 --> 8064.18]  Because it would almost certainly hallucinate something wrong.
[8064.40 --> 8066.00]  And I don't want to be liable for that.
[8066.12 --> 8067.56]  Like, I get that.
[8068.16 --> 8070.18]  But the account deletion one.
[8071.22 --> 8071.80]  Really?
[8072.46 --> 8073.08]  Yeah.
[8073.08 --> 8074.14]  Come on.
[8074.72 --> 8080.20]  Archangel of Death asks, maybe the bug is that other people discovered the hidden instructions.
[8081.58 --> 8081.96]  Well, yeah.
[8082.10 --> 8082.28]  Yeah.
[8082.34 --> 8082.74]  I'll get it.
[8082.74 --> 8089.68]  One of my problems with this type of stuff is it comes back to the, you know, a computer cannot be held responsible thing.
[8090.26 --> 8090.42]  Yeah.
[8090.44 --> 8092.14]  It's like, whose fault is it then?
[8092.50 --> 8093.98]  Because it needs to be someone's.
[8095.00 --> 8095.30]  Yeah.
[8096.04 --> 8096.92]  Someone did it.
[8097.54 --> 8097.76]  Yeah.
[8100.32 --> 8102.78]  Companies are going to start having, like, scapegoat employees.
[8102.78 --> 8108.18]  Speaking of scapegoats.
[8108.18 --> 8109.84]  Were you following the business?
[8109.96 --> 8113.12]  Our notes on this are incomplete at best.
[8113.12 --> 8114.48]  So we're not going to rely on those.
[8114.48 --> 8119.10]  But have you been following the Starshiped slowdown drama with Ukraine?
[8119.10 --> 8120.10]  Yes.
[8120.10 --> 8121.10]  Yeah.
[8121.10 --> 8125.28]  So, yeah.
[8125.56 --> 8127.84]  Basically, Elon blamed the U.S. government.
[8128.08 --> 8129.84]  The U.S. government blamed Elon.
[8131.40 --> 8139.54]  Ukraine was not able to use the Starlink satellite system past, I think, what was it?
[8139.54 --> 8141.58]  160 kilometers an hour or something like that?
[8141.84 --> 8142.98]  Which means they couldn't.
[8142.98 --> 8143.38]  They basically made their.
[8143.74 --> 8144.22]  Yeah.
[8144.82 --> 8149.94]  They couldn't do the type of missile defense and drone interception defense.
[8150.08 --> 8150.38]  Not, yeah.
[8150.50 --> 8151.66]  I don't think it was missile defense.
[8151.98 --> 8153.98]  It was intercepting the Shahid drones.
[8154.98 --> 8155.92]  Also offense.
[8156.28 --> 8157.60]  They were not able to do that either.
[8157.60 --> 8159.36]  Yeah, the main thing they were.
[8160.54 --> 8160.94]  Sorry?
[8161.82 --> 8165.56]  Which seems to be what has raised the ire of whoever it is.
[8165.76 --> 8171.68]  It seems like most reports agree it was Elon at this point who made the call to limit it.
[8171.68 --> 8187.58]  At what point does the ownership of such critical military infrastructure by an oligarch become something that is dealt with?
[8189.80 --> 8190.40]  Anyone?
[8191.54 --> 8191.86]  Euler?
[8192.86 --> 8195.26]  Like, I realize that this is one of those.
[8195.46 --> 8200.84]  This is one of those things where, you know, oh, Linus, you're having a political discussion.
[8200.84 --> 8202.70]  But this is technology, man.
[8203.76 --> 8221.04]  At what point does critical internet infrastructure being able to be disabled at the whims of a tech oligarch become something that we just, like, as a people say, actually, this is unacceptable.
[8221.82 --> 8223.52]  And this does not work.
[8226.16 --> 8228.38]  Yeah, but then you got to build it yourself, I guess.
[8228.38 --> 8240.72]  Isn't it like, I read this, I didn't fact check it, but I read that there's more Starlink satellites than there are any other form of satellite at all.
[8241.66 --> 8241.82]  Yep.
[8242.36 --> 8243.88]  I believe that is true.
[8244.36 --> 8250.10]  And there are some other low-Earth orbit satellite systems that are being worked on.
[8250.62 --> 8252.52]  I think, what's Blue Origins called?
[8252.80 --> 8253.88]  Is that Project Kuiper?
[8255.16 --> 8255.84]  Not sure.
[8255.84 --> 8255.94]  Sure.
[8256.58 --> 8259.94]  And then there's also the European one.
[8264.32 --> 8264.84]  What does...
[8267.60 --> 8271.62]  GoGo is planning to use it or uses it now?
[8272.90 --> 8274.86]  GoGo Galileo, what does that use?
[8274.86 --> 8282.82]  I think it's called Galileo.
[8285.16 --> 8287.30]  No, that's Navigation Satellite System.
[8287.36 --> 8290.92]  I thought there was an internet-enabled version of it.
[8291.92 --> 8292.26]  Yeah.
[8292.26 --> 8297.22]  IIR FTW says Kuiper is Amazon's and will mostly be launched by Blue Origin.
[8303.70 --> 8305.56]  Amazon Leo, Project Kuiper.
[8306.04 --> 8306.28]  Okay.
[8306.74 --> 8307.26]  The only...
[8308.10 --> 8309.90]  I believe there was one other one.
[8309.90 --> 8318.10]  And it was like an EU effort.
[8321.68 --> 8322.24]  Yeah.
[8322.46 --> 8328.72]  This seems like an enormous, enormous problem.
[8328.72 --> 8329.72]  Yeah.
[8329.72 --> 8330.72]  I believe there was one other one.
[8330.72 --> 8331.72]  I believe there was one other one.
[8331.72 --> 8332.72]  I believe there was one other one.
[8332.72 --> 8333.72]  Yeah.
[8333.72 --> 8336.20]  Apparently, connectivity has been restored to Ukraine now.
[8337.00 --> 8338.72]  But, you know...
[8340.16 --> 8347.36]  I'm very fearful of what this type of thing means for the future.
[8347.56 --> 8355.10]  And I'm starting to come around to your stance that you should just drive your Acura with no computer in it forever.
[8355.10 --> 8356.42]  Or, like, I...
[8356.42 --> 8357.14]  I love my car.
[8360.20 --> 8361.10]  I don't know what to do when I can't trust...
[8361.10 --> 8363.70]  I say it, like, at least once a week at this point.
[8364.46 --> 8369.24]  When I can't trust that any kinds of checks and balances will exist.
[8370.46 --> 8371.00]  And unelected...
[8371.00 --> 8373.38]  I think you can trust that they largely won't.
[8380.42 --> 8380.82]  Yeah.
[8381.04 --> 8381.26]  Yeah.
[8381.28 --> 8382.10]  I mean, it's really rough.
[8382.10 --> 8387.92]  And, like, you can go into a lot of it, but quite genuinely just looking at tweets that happened.
[8389.34 --> 8398.42]  It was fairly obviously in retaliation from them striking fuel refineries and things like that.
[8400.42 --> 8402.70]  And it's like, I don't know, bro, don't...
[8403.54 --> 8403.76]  Yeah.
[8403.88 --> 8404.24]  I don't know.
[8404.24 --> 8409.24]  We're getting into political stuff, but maybe don't start a...
[8409.24 --> 8415.18]  200-and-something-day war in Iran.
[8415.58 --> 8415.80]  Yeah.
[8416.52 --> 8418.06]  Like, maybe that would help.
[8418.46 --> 8424.18]  Also, like, are you paying attention to this, like, fake ceasefire and what's happening from the other side?
[8424.18 --> 8424.86]  Like, it's just...
[8424.86 --> 8425.22]  I don't know.
[8425.28 --> 8426.60]  The whole thing's just a little bit ridiculous.
[8428.64 --> 8429.40]  Surprise, surprise.
[8430.60 --> 8437.18]  Watching Ukraine get treated like this is their fault is the most...
[8437.70 --> 8438.72]  Absolutely insane.
[8439.78 --> 8447.64]  ...abuser, gaslighty load of nonsense that I think I have witnessed in my lifetime.
[8447.64 --> 8456.64]  Especially when both sides of this idiot tug-of-war were supposed to defend them because of the fact that they gave up their nukes and, like, all that jazz.
[8457.54 --> 8461.20]  And, like, it's all just a frickin' mess, bro.
[8463.00 --> 8469.84]  Like, the lesson that the entire world learned from this is that everyone needs their own nuclear arsenal.
[8470.52 --> 8471.12]  Yeah.
[8471.12 --> 8478.42]  And that's a horrible, horrible, horrible lesson that should have never been taught.
[8479.48 --> 8479.64]  Yep.
[8480.18 --> 8481.18]  But that is...
[8481.18 --> 8483.96]  I mean, countries are acting on that lesson already.
[8484.28 --> 8484.96]  Like, this is...
[8484.96 --> 8485.28]  Oh, I know.
[8485.56 --> 8488.90]  This is absolutely the lesson that was taken from this.
[8489.28 --> 8489.62]  Oh, very much so.
[8489.62 --> 8493.64]  They need a nuclear arsenal for the nationwide defense.
[8493.64 --> 8500.76]  And they need massive drone output and national drone programs for, like, point-to-point defense and offense.
[8501.12 --> 8508.60]  I think we're going to see more countries move towards a France-like first-strike policy as well.
[8509.10 --> 8509.96]  Like, I...
[8509.96 --> 8511.84]  We may live to see nuclear war loop.
[8512.40 --> 8512.58]  Yep.
[8514.42 --> 8514.90]  Yeah.
[8516.80 --> 8517.52]  And by...
[8517.52 --> 8517.94]  Enough years...
[8517.94 --> 8520.48]  I'm using the word live extremely loosely here.
[8520.78 --> 8521.24]  Yeah.
[8521.24 --> 8521.76]  Yeah.
[8522.00 --> 8523.28]  Yeah, enough years go by.
[8523.34 --> 8526.26]  People forget because you can't remember if you weren't alive, basically.
[8526.26 --> 8527.26]  Um...
[8527.26 --> 8528.60]  It doesn't seem...
[8528.60 --> 8533.12]  Like, we have so much rich media from the Second World War, though.
[8533.68 --> 8534.26]  Like, it doesn't...
[8534.88 --> 8542.22]  Our entire culture in the West has been obsessed with the Second World War ever since it happened.
[8542.54 --> 8546.60]  How can we possibly not remember?
[8546.60 --> 8550.66]  I don't understand.
[8552.44 --> 8553.98]  Is that still true?
[8554.36 --> 8558.78]  I would absolutely have said that that was true 15 to 20 years ago.
[8559.06 --> 8561.06]  Is that still true in 2026?
[8561.42 --> 8562.90]  Are we still obsessed with World War II?
[8563.00 --> 8563.48]  We might be.
[8563.92 --> 8564.60]  I'm not...
[8566.60 --> 8567.54]  Maybe not.
[8567.54 --> 8568.68]  This is a genuine question.
[8568.68 --> 8573.94]  Now there's a lot of, like, conspiracy theory, denialism around it.
[8574.52 --> 8575.52]  And it's just, like...
[8575.52 --> 8576.48]  It's so...
[8576.48 --> 8579.02]  It's one of those things where it's, like, it's so easy...
[8579.02 --> 8579.44]  Like...
[8579.44 --> 8579.94]  Like...
[8579.94 --> 8582.24]  I've been to Strasbourg.
[8583.26 --> 8583.94]  Like...
[8583.94 --> 8585.74]  Get on...
[8585.74 --> 8587.02]  Get on a plane.
[8587.78 --> 8589.46]  And go look at the ovens.
[8589.82 --> 8591.56]  And tell me it didn't happen.
[8592.34 --> 8593.30]  Like, what are you...
[8593.30 --> 8594.58]  What are you talking about?
[8595.52 --> 8595.84]  You know?
[8596.54 --> 8596.80]  Yeah.
[8596.80 --> 8597.92]  Like...
[8597.92 --> 8603.22]  Like, I've seen the remnants of shoes that weren't fully combusted.
[8605.48 --> 8606.04]  Like...
[8606.04 --> 8607.96]  What are we talking about?
[8610.10 --> 8611.04]  I, um...
[8615.92 --> 8616.96]  I don't know, man.
[8617.52 --> 8617.96]  It's whatever.
[8618.24 --> 8621.52]  Those who do not study history, doomed to repeat it, etc., etc., etc.
[8621.60 --> 8622.04]  But, like...
[8623.66 --> 8626.04]  It just seems...
[8626.80 --> 8627.92]  So...
[8627.92 --> 8628.92]  So...
[8628.92 --> 8631.80]  Obvious that this is bad.
[8631.96 --> 8634.10]  We can't read anymore, so...
[8634.10 --> 8635.18]  Can't really study history.
[8635.18 --> 8635.48]  Not do any...
[8635.48 --> 8636.04]  Not do any...
[8636.04 --> 8639.50]  That's a scary one, actually.
[8639.92 --> 8641.04]  I am...
[8641.04 --> 8642.56]  I have made a...
[8642.56 --> 8644.52]  I have made a conscious decision.
[8645.16 --> 8646.04]  That, um...
[8646.60 --> 8649.04]  When I find myself doomscrolling on my phone...
[8649.04 --> 8651.12]  I actually brought a Kindle with me on this trip.
[8651.94 --> 8653.16]  And, um...
[8653.16 --> 8655.72]  I am going to read a novel instead.
[8656.18 --> 8659.10]  I'm gonna get myself back in the habit of reading novels.
[8659.76 --> 8660.76]  Because I...
[8660.76 --> 8663.16]  I got to the point where...
[8663.16 --> 8665.16]  I found I was...
[8665.16 --> 8667.62]  Other than reading to my kids, which I still do.
[8667.84 --> 8668.16]  So I...
[8668.16 --> 8670.06]  I've, like, read novels to my children.
[8670.56 --> 8674.50]  I almost never read them just for myself, for pleasure anymore.
[8674.50 --> 8676.44]  And the excuse was always, like, I'm too busy.
[8676.52 --> 8677.88]  And I'm like, okay, no, hold on a second.
[8678.44 --> 8684.10]  If I am not too busy to sit and doomscroll for 20 minutes, then I'm not too busy to read a chapter.
[8684.28 --> 8684.90]  So I'm gonna...
[8684.90 --> 8685.00]  Nice.
[8685.00 --> 8685.94]  I'm gonna get back into it.
[8686.36 --> 8686.84]  Good moves.
[8686.98 --> 8687.50]  And...
[8687.50 --> 8690.54]  Timmy, audiobooks don't really work for me.
[8691.30 --> 8692.50]  I, um...
[8692.50 --> 8693.14]  I just...
[8693.14 --> 8694.10]  I can't...
[8694.10 --> 8695.82]  I can't focus like that.
[8695.88 --> 8699.42]  If anything, background audio helps me focus on something else.
[8699.42 --> 8701.24]  You know something interesting?
[8701.24 --> 8702.36]  It's gonna be words on a question.
[8702.36 --> 8702.50]  Sorry.
[8703.04 --> 8704.18]  I just want to jump in before I forget.
[8704.52 --> 8705.86]  Something interesting that I experienced...
[8706.74 --> 8709.94]  Not that recently, but not that long ago.
[8710.72 --> 8711.54]  And I...
[8711.54 --> 8713.86]  I need to look into, like...
[8715.44 --> 8715.86]  What's...
[8716.62 --> 8717.90]  What's happening here?
[8718.10 --> 8720.56]  And, like, is it good or not good or whatever?
[8721.78 --> 8724.30]  It feels like retention is quite high.
[8724.78 --> 8725.86]  But if you...
[8725.86 --> 8728.18]  I'd be interested in you trying it, actually.
[8728.18 --> 8731.02]  And this might sound super counterintuitive, but...
[8731.02 --> 8735.00]  But listen to an audiobook and read the same book at the same time.
[8736.26 --> 8736.90]  Oh, interesting.
[8737.36 --> 8738.94]  So it's like a read-along?
[8740.00 --> 8740.70]  Kinda, yeah.
[8742.00 --> 8746.52]  Because you're using, like, two senses to absorb the information.
[8748.34 --> 8751.06]  It worked, like, oddly well for me.
[8752.14 --> 8755.84]  The amount of times you can even pull it off is, like, pretty questionable.
[8755.84 --> 8764.88]  Because how many times are you gonna have an audiobook version and, like, a physical text version at the same time?
[8765.22 --> 8767.02]  It's kinda tough.
[8767.02 --> 8771.54]  But it was a really interesting experience.
[8771.70 --> 8775.14]  I haven't exactly, like, recreated it a bunch.
[8776.22 --> 8778.30]  But, you know, I love audiobooks.
[8778.34 --> 8779.18]  I'm pretty into those.
[8779.48 --> 8781.50]  But I still try to get myself to read physical stuff.
[8781.62 --> 8783.86]  Fairly recently, I picked up...
[8783.86 --> 8784.80]  What is it?
[8784.84 --> 8786.26]  A Night of the Seven Kingdoms?
[8786.26 --> 8790.46]  From Mr. George R. R. Martin.
[8795.24 --> 8796.94]  Yeah, I heard the show was good.
[8797.54 --> 8799.14]  And I was like, you know what?
[8799.22 --> 8800.30]  What if I don't?
[8800.38 --> 8801.20]  And I just read it.
[8803.90 --> 8806.46]  Because I don't want to get Prime or whatever it's on.
[8806.52 --> 8807.56]  HBO or something.
[8807.74 --> 8808.06]  Who knows?
[8808.06 --> 8812.60]  So, let us do that.
[8815.04 --> 8817.38]  Hackers are apparently using your Plex for mining.
[8818.18 --> 8823.58]  Four Plex security vulnerabilities can be chained together to break into vulnerable servers without a password.
[8824.18 --> 8827.00]  A researcher named the chain Plex2Shell.
[8827.48 --> 8832.38]  Hackers are using the servers to mine cryptocurrency and turn them into unauthorized proxy networks,
[8832.38 --> 8837.84]  secretly routing other people's sketchy internet traffic over your connection.
[8838.78 --> 8843.26]  Make sure you update your Plex media server to version 1.43.3 or newer.
[8843.88 --> 8848.98]  Unfortunately, if you were already hacked, updating alone may not remove the malware.
[8849.78 --> 8852.36]  If you can't rule out a compromised system, Plex says,
[8852.84 --> 8857.42]  rebuild the server from a clean installation rather than reusing the old Plex data directory.
[8857.42 --> 8864.50]  At minimum, delete everything in the Codex folder and check preferences.xml for transcoder options that you didn't set.
[8866.18 --> 8869.86]  Oh, why is everything a vulnerability these days?
[8869.94 --> 8870.74]  This sucks.
[8874.20 --> 8874.76]  Yeah.
[8878.20 --> 8879.62]  Our discussion question is,
[8879.70 --> 8883.52]  why did we decide not to have LMG's PCs mine at night when everyone goes home?
[8883.98 --> 8885.58]  Actually, we did at some point.
[8885.58 --> 8890.10]  We wanted to use NiceHash for it,
[8890.18 --> 8899.44]  but then it had issues with actually stopping people's performance when it wasn't running,
[8899.80 --> 8903.94]  or it wasn't automatically switching out of mining mode reliably enough,
[8904.02 --> 8906.58]  so some people's performance kind of sucked, and then we were just like, eh.
[8906.76 --> 8912.20]  We had it successfully running on the LAN center PCs when we had that LAN center set up.
[8912.20 --> 8916.80]  But not only is that gone now, but I'm pretty sure we...
[8916.80 --> 8918.86]  I don't know this story.
[8919.20 --> 8920.24]  You'd have to ask Chase.
[8920.40 --> 8924.00]  But I think what happened was it ended up becoming unprofitable.
[8924.60 --> 8930.28]  So they were using the Bitcoin mining funds that they were making from mining on those machines
[8930.28 --> 8935.70]  to fund the, like, LAN nights that they would have by, you know,
[8935.74 --> 8937.18]  and they'd buy dinner for everybody and stuff.
[8937.26 --> 8938.76]  That was funded by the Bitcoin mining.
[8939.32 --> 8940.04]  Oh, yeah.
[8940.10 --> 8940.82]  Oh, yeah.
[8940.90 --> 8941.86]  I forgot about that.
[8942.10 --> 8947.02]  The problem was that I'm pretty sure you were just paying extra for all the food
[8947.02 --> 8954.90]  because you were losing money on the Bitcoin mining and then probably losing money in transaction fees
[8954.90 --> 8958.98]  and then buying food with money that you paid a lot for, basically.
[8959.98 --> 8966.18]  So they stopped doing that because, you know, there's no point in just wasting money.
[8966.86 --> 8968.00]  I think that's the story.
[8968.00 --> 8976.64]  It would be so funny to just go back and look at, like, every policy that we ever rolled out.
[8977.18 --> 8977.42]  You know?
[8977.84 --> 8979.94]  Like, just to, oh, yeah, right, remember that?
[8980.02 --> 8981.02]  Oh, that was funny.
[8981.52 --> 8982.40]  Just like...
[8982.40 --> 8987.30]  So you try so many things when you're a young company and you have no idea what you're doing.
[8987.68 --> 8991.98]  And some of it works really good and some of it does not work so good.
[8992.62 --> 8993.04]  Yeah.
[8993.04 --> 8995.68]  I think it worked for a while.
[8995.96 --> 8999.02]  I think it did actually genuinely make sense for a while.
[8999.38 --> 9005.02]  But profitability kept going down and the modernness of those machines kept getting worse.
[9005.58 --> 9007.06]  And it just eventually didn't make sense anymore.
[9007.06 --> 9009.06]  Well, hey, modernness doesn't matter anymore.
[9009.60 --> 9010.62]  Do you see...
[9010.62 --> 9018.72]  I think it was, like, Jensen and Elon that were circle jerking about how GPUs are an appreciating asset now.
[9018.72 --> 9025.10]  And so you should be able to borrow against them as you would an appreciating asset.
[9025.36 --> 9027.94]  And they should have an eight-year lifespan now.
[9028.12 --> 9037.02]  Except that they're using this one single point in time where hopper GPUs, like hopper generation GPUs,
[9037.06 --> 9041.80]  are actually worth more today than they were at MSRP when they were new.
[9042.00 --> 9044.06]  And going, well, this is how it works now.
[9044.56 --> 9045.16]  Yeah.
[9045.34 --> 9046.52]  Until they're not.
[9046.52 --> 9049.78]  So we'll see how that goes.
[9051.48 --> 9053.08]  Actually, we'll see how that goes.
[9053.14 --> 9054.34]  We know how that's going to go.
[9054.88 --> 9056.70]  That will not continue forever.
[9059.98 --> 9060.50]  Let's see.
[9060.56 --> 9065.44]  There's a few other things that I kind of wanted to touch on before we move to After Dark.
[9066.08 --> 9067.26]  Do you have, like, three minutes?
[9069.76 --> 9070.16]  Or...
[9070.16 --> 9073.84]  Let me check the schedule again.
[9073.90 --> 9074.54]  It has everything.
[9075.32 --> 9075.98]  It has everything.
[9076.52 --> 9076.96]  Okay.
[9083.28 --> 9083.72]  Okay.
[9083.82 --> 9085.78]  So my flight is...
[9087.40 --> 9088.86]  No, I got a few more minutes.
[9089.00 --> 9090.54]  I can go for, like, another 15 minutes.
[9091.54 --> 9096.28]  It says pack bags from now until 1230.
[9096.28 --> 9098.38]  As you can see, I have not packed.
[9098.38 --> 9101.48]  But I also didn't really unpack.
[9101.80 --> 9102.06]  Yeah.
[9102.16 --> 9103.02]  In any of the rooms.
[9103.12 --> 9105.54]  I had my whole routine locked down.
[9105.72 --> 9107.54]  So I would walk in at night.
[9108.04 --> 9111.96]  I would open up my carry-on style suitcase.
[9112.22 --> 9114.28]  I would take out my clothes for the next day.
[9114.98 --> 9115.62]  Strip down.
[9115.62 --> 9117.32]  Take everything that was dirty.
[9117.32 --> 9119.86]  Put it into my dirty laundry bag.
[9120.26 --> 9124.70]  And then I moved, actually, my toiletries and, like, my chargers and stuff.
[9124.88 --> 9128.46]  I moved all of that out of my carry-on luggage.
[9128.46 --> 9130.16]  And I put that on my backpack.
[9130.48 --> 9132.80]  So then I would put my backpack next to an outlet.
[9133.22 --> 9141.90]  And I would plug everything in my backpack into a charger that would then just be, in the morning, just be pulled out and put into the sleeve and would just all stay wired up.
[9142.58 --> 9144.90]  And then, yeah, in the morning I would just...
[9144.90 --> 9145.60]  Toiletries.
[9145.60 --> 9147.68]  I also normally keep in my luggage.
[9147.84 --> 9148.90]  But I moved to my backpack.
[9149.34 --> 9155.50]  So I'd, like, brush my teeth, throw on some deodorant, put on a hat, and hock that into my backpack and walk out the door.
[9155.58 --> 9156.00]  That was it.
[9156.04 --> 9158.68]  I've got it down to, like, four minutes or something like that.
[9163.24 --> 9163.68]  So...
[9163.68 --> 9165.68]  Okay, so what do you want to talk about then?
[9165.68 --> 9166.40]  Because...
[9166.40 --> 9166.92]  Yeah, okay.
[9167.76 --> 9168.02]  Sure.
[9168.28 --> 9171.32]  Turns your TV back into just an idiot box.
[9172.06 --> 9174.96]  People are using AI to make TVs dumb again.
[9174.96 --> 9177.08]  See, there are cool things you can do with it.
[9177.74 --> 9178.46]  Come on!
[9178.50 --> 9185.96]  With ads, bloatware, sluggish menus, and tracking, TV owners are using tools like Claude Code to clean up and customize the home screens.
[9186.56 --> 9196.78]  In one particularly charming example, someone vibe-coded a Pokemon-themed TV home screen that looks like a little Pokemon town that they can navigate and launch their apps and adjust their settings with.
[9197.26 --> 9201.44]  The menu options became a Pokebattle where you navigate the fight menus to change your settings.
[9201.44 --> 9216.54]  Projects like Clean Your TV and Dumb TV use existing Android developer modes and its Android debug bridge plus some vibe coding to help people remove or disable unwanted ads, replace launchers, and block some forms of tracking.
[9217.22 --> 9222.62]  It's worth noting that these tweaks can break things or even brick a TV, and they don't guarantee complete privacy.
[9222.62 --> 9228.80]  Support also appears to be limited mainly to Android slash Google TV devices.
[9228.80 --> 9231.78]  Our discussion question is,
[9231.78 --> 9238.22]  I just watched the LTT video about the Kaleidoscape, and in that video you mentioned that its menus reminded you of Final Fantasy.
[9238.64 --> 9245.46]  If your TV had to take on a famous video game's user interface slash menu system, which game would you choose?
[9245.58 --> 9250.66]  Oh, I do think that would be pretty sick.
[9250.66 --> 9256.02]  Like Final Fantasy 6 blue battle menu to navigate things.
[9256.98 --> 9258.70]  But I probably wouldn't do that.
[9258.80 --> 9262.08]  I would just want the cleanest possible interface.
[9262.20 --> 9268.92]  Just give me my inputs and my Plex app link, YouTube as well.
[9269.38 --> 9272.86]  That's actually all I need on my smart TV.
[9272.86 --> 9279.02]  Definitely not Undertale and End Dress 528.
[9280.44 --> 9281.28]  Cute game.
[9281.94 --> 9282.60]  Fun story.
[9283.18 --> 9285.46]  Not great interface, in my opinion.
[9286.16 --> 9286.84]  It's just my opinion.
[9286.94 --> 9287.44]  Just my opinion.
[9297.44 --> 9298.94]  Alright, what else we got today?
[9301.66 --> 9302.74]  Would you do this, Luke?
[9302.86 --> 9304.88]  What?
[9306.32 --> 9307.38]  The dumb TV thing?
[9307.72 --> 9309.66]  A new interface for your smart TV.
[9310.14 --> 9312.04]  This seems like a Luke project.
[9312.92 --> 9313.94]  Yeah, I mean, it does.
[9314.40 --> 9318.00]  This seems like a Luke aspirational project, but that he would never head around to.
[9319.40 --> 9324.54]  I don't actually use my TV that much, so that's probably true because of that factor.
[9326.82 --> 9327.74]  It's interesting.
[9327.74 --> 9333.36]  The line where it's worth noting these tweaks can break things or even break a TV.
[9333.52 --> 9335.60]  They don't guarantee complete privacy.
[9336.08 --> 9337.42]  That part's the like, ah.
[9337.42 --> 9342.26]  I don't know that I'd be all that interested in vibe coding my own solution.
[9342.26 --> 9352.32]  I know, you know, with a lot of the stuff that's going on with Gamers Nexus and Wendell and those guys right now looking at LG TVs and lots of other things.
[9352.32 --> 9358.80]  I'm expecting there's going to be really cool custom.
[9358.80 --> 9359.80]  I'm going to make it for myself.
[9359.80 --> 9361.42]  I'm going to vibe code this.
[9361.42 --> 9363.68]  Maybe I'm going to do some of it manually, whatever.
[9363.68 --> 9373.12]  I've seen some really sophisticated, really cool things that people that I know that have no coding experience have made.
[9373.46 --> 9379.24]  I've genuinely seen some like actually very surprisingly high level stuff.
[9379.24 --> 9396.80]  For situations like this, if I'm modding my TV or something like that, I would wait for a community contributed project that like we, you know, we have a high confidence that it's going to work on X or Y TVs.
[9397.18 --> 9399.68]  It does protect your privacy at this point.
[9399.76 --> 9401.28]  These are the various things that it's going to do.
[9401.66 --> 9403.80]  Maybe you can customize it in X, Y, or Z way.
[9403.80 --> 9410.46]  But like I'm more interested in that partially because of maintenance.
[9412.48 --> 9420.18]  I think a lot of the vibe code enjoyers are underestimating maintenance.
[9423.10 --> 9432.00]  I think a lot of the vibe coding enjoyers have not experienced the idea that things update around you and require you to update yourself.
[9432.00 --> 9436.02]  You cannot just survive in a bubble in the modern internet.
[9437.40 --> 9446.80]  And I don't want to get too overly invested in a ton of my own vibe coded solutions that I now have to fight to constantly maintain and update all the time.
[9447.48 --> 9455.70]  Even if it's like hello, current, whatever AI system I'm currently using, please update thing.
[9455.70 --> 9459.50]  The chance that it fails or whatever else is decently high.
[9459.60 --> 9466.54]  So for something like this, I'd be more interested in a community project that I deploy onto my TV.
[9467.02 --> 9472.58]  I am unfortunately, you know, I have an LG TV.
[9472.72 --> 9478.94]  So I have been paying attention to, you know, what's going to come out of the woodwork, what can I do to it, etc.
[9479.04 --> 9480.70]  And will probably deploy something.
[9482.10 --> 9483.04]  I just don't know what.
[9483.04 --> 9483.42]  Okay.
[9485.70 --> 9486.98]  Last big topic.
[9487.52 --> 9488.60]  This is pretty cool.
[9489.14 --> 9495.82]  Developer Daniel Blanco has made a mod that brings DLSS 5 neural rendering to AMD GPUs.
[9495.96 --> 9498.30]  He's testing on an RX 9070 XT.
[9498.40 --> 9503.52]  And apparently his goal is to try to match the DLSS 5 performance of a 5070 Ti.
[9503.52 --> 9507.14]  The mod targets three generations of AMD GPUs.
[9507.14 --> 9509.70]  RX 6000, 7000, and 9000 cards.
[9511.22 --> 9522.10]  And includes other features, including super resolution, ray reconstruction, and frame generation that are further along on the 7000 and 9000 GPUs, while 6000 support is still catching up.
[9522.10 --> 9526.84]  Obviously, this is an unofficial mod, so your compatibility and your performance may vary.
[9527.62 --> 9529.42]  Not to be outdone by friggin' modders.
[9529.92 --> 9540.30]  AMD and Microsoft announced FSR 4.1 upscaling support for Xbox Series X and S, and the handheld Xbox ally family with beta drivers for the handhelds coming out today.
[9540.30 --> 9545.42]  PC games that already supported FSR 4.1 should benefit once these drivers are installed.
[9545.92 --> 9553.46]  As for the Xbox Series consoles, a handful of enhanced series games are planned for the 2026 holiday season.
[9554.08 --> 9562.16]  Console games will need developers to add FSR 4.1 through an update or include it in a new release, though, so existing games won't automatically get the upgrade.
[9562.82 --> 9565.52]  FSR 4.1 is also reaching older AMD hardware.
[9565.52 --> 9572.52]  The rollout includes Radeon RX 6000 GPUs, as well as supported Ryzen chips used in some laptops and handhelds.
[9573.46 --> 9580.98]  Coms Hardware reports that while FSR 4.1 is becoming more accessible, they found that there are some obvious performance trade-offs in older GPUs.
[9581.04 --> 9589.40]  They tested on an RX 6900 XT in Cyberpunk at 4K using balanced mode, and found an approximately 13% performance cost compared with FSR 3.
[9589.40 --> 9599.98]  However, they noted that the higher upscaling quality might let gamers use performance mode, where they might normally have used balance and so on, which might help to offset that performance cost.
[9599.98 --> 9603.36]  Let's move into After Dark.
[9603.82 --> 9608.28]  Holy crap, we never really just, like, talked about comms and how they work and stuff.
[9608.42 --> 9612.24]  So, if you're not familiar with the show, comms are a great way to interact with it.
[9612.32 --> 9615.26]  You order something at an LTT store and you leave a little message.
[9615.34 --> 9616.40]  It goes to Producer Dan.
[9617.86 --> 9619.26]  I assume he put himself on screen.
[9619.34 --> 9620.24]  Yay, there he is!
[9620.24 --> 9628.52]  Who will pop it up on screen, like that one that's up there now, or who will respond to it, or who will curate it for me and Luke to respond to.
[9628.62 --> 9630.52]  Dan, you want to hit us with a few of those?
[9630.76 --> 9631.32]  Yeah, sure.
[9631.36 --> 9633.34]  I've only got a couple to go here.
[9633.34 --> 9635.40]  Hi, LL and D.
[9635.52 --> 9636.48]  Greetings from Brazil.
[9636.94 --> 9639.74]  Picking up a tech sack and some TS cables.
[9640.08 --> 9647.08]  Since Linus is traveling, what's the weirdest item in your own tech sacks that gets you weird looks from airport security?
[9647.08 --> 9654.84]  Um, I accidentally brought these with me.
[9656.90 --> 9664.16]  And this got pulled out of my bag every single time to have the blade measured on it.
[9664.74 --> 9667.10]  Um, and I got through.
[9667.40 --> 9675.88]  I was able to carry these onto every plane, Trans-Pacific and domestic here in China.
[9675.88 --> 9681.36]  In spite of the fact that this is, like, quite weapon-y.
[9682.04 --> 9687.08]  Meanwhile, I think it was Jack's stubby screwdriver got confiscated.
[9687.90 --> 9691.52]  Can we just stop with the security theater at this point?
[9691.98 --> 9696.04]  Because it seems to be pretty much completely arbitrary.
[9696.78 --> 9701.22]  The fact that this is, yeah, sure, it's only like an inch and a half long.
[9701.22 --> 9708.16]  But if this inch and a half got into a neck, like, it's game over, brother.
[9709.04 --> 9711.04]  Um, meanwhile, that screwdriver.
[9711.78 --> 9713.38]  What are we even talking about?
[9713.42 --> 9714.40]  A stubby screwdriver?
[9714.88 --> 9720.02]  The blade, even if you put, like, you know, let's say a flathead.
[9720.18 --> 9723.98]  The skinny flathead could be pretty sharp if you were to go stabby-stabby with it.
[9724.02 --> 9725.06]  It would be, like, this long.
[9725.06 --> 9727.54]  What are we doing?
[9728.98 --> 9733.76]  And then meanwhile, ah, I accidentally, ah, I feel so stupid about this.
[9734.14 --> 9738.00]  I brought a prototype of the LTT battery bank with me.
[9738.68 --> 9741.90]  Because no one really cares.
[9742.58 --> 9743.50]  Most of the time.
[9743.88 --> 9744.90]  Except in China.
[9744.90 --> 9747.88]  They have their triple C certification for power banks.
[9748.04 --> 9751.02]  Because one power bank lit on fire on a train once or something.
[9751.72 --> 9753.66]  And so it got taken.
[9754.50 --> 9758.64]  And now I lost my prototype of our battery bank.
[9758.74 --> 9759.72]  I'm very upset about that.
[9759.88 --> 9762.96]  And, like, the triple C thing, it feels super arbitrary, too.
[9763.00 --> 9768.68]  Because you're allowed to fly internationally into China with a non-triple C battery bank.
[9768.88 --> 9773.68]  You're allowed to fly internationally out of China without a triple C battery bank.
[9773.68 --> 9775.94]  But you take a domestic flight in China?
[9776.12 --> 9777.80]  Ooh, you have to have to see.
[9778.96 --> 9779.44]  Okay.
[9780.24 --> 9786.52]  So you don't care if, like, a bunch of Chinese nationals who are flying overseas die in a plane fire.
[9786.70 --> 9790.26]  But you care if it happens if they're flying between Beijing and Shenzhen?
[9790.40 --> 9792.82]  Like, what are these rules?
[9793.98 --> 9794.20]  There.
[9794.46 --> 9795.74]  Thank you for coming to my TED Talk.
[9798.92 --> 9800.74]  And the last one today.
[9800.74 --> 9808.60]  Hey, LLD, currently not working because I'm waiting on FlyScan to send a tech from Canada to diagnose a PC issue.
[9808.96 --> 9813.64]  What difficulties or delays have you encountered working with out-of-country companies?
[9813.64 --> 9821.92]  We run into stuff on the float plane side all the freaking time, man.
[9821.96 --> 9824.04]  Where there's, like, oh, cool.
[9824.10 --> 9830.64]  We have this really awesome feature in Stripe where you can do some really cool things for your customers.
[9830.64 --> 9832.66]  Like, they're going to be stoked.
[9832.76 --> 9833.44]  You're going to be stoked.
[9833.54 --> 9834.38]  This is going to be awesome.
[9834.88 --> 9835.30]  Oh.
[9836.92 --> 9838.02]  You're a Canadian company.
[9839.02 --> 9839.36]  Nah.
[9839.36 --> 9840.82]  Never mind.
[9841.32 --> 9841.94]  Doesn't work.
[9842.04 --> 9842.38]  See ya.
[9843.52 --> 9845.02]  And it's not just Stripe.
[9845.08 --> 9850.82]  It's just that's the most recent one and most common, to be fair, because they deal with financial stuff and it's much more complicated.
[9850.98 --> 9851.74]  It's not really their fault.
[9851.88 --> 9852.54]  Blah, blah, blah, whatever.
[9853.16 --> 9854.06]  Disclaimer is out of the way.
[9856.74 --> 9857.14]  Yeah.
[9857.14 --> 9863.30]  Just things being like, oh, wow, this is getting a North American launch.
[9864.68 --> 9868.50]  And then it's just only in the States is like, oh, okay.
[9870.10 --> 9870.58]  Cool.
[9876.46 --> 9877.64]  Anything from your end?
[9879.56 --> 9880.74]  No, I don't think so.
[9881.02 --> 9882.22]  Not that I can think of.
[9883.32 --> 9884.20]  That's all I got?
[9884.20 --> 9886.96]  All right.
[9887.38 --> 9890.20]  Well, this was an absolute blast.
[9890.36 --> 9891.64]  Thank you all for tuning in.
[9891.72 --> 9892.94]  We will see you again next week.
[9893.40 --> 9894.24]  Same bad time.
[9894.36 --> 9895.06]  Same bad, Jim.
[9896.00 --> 9896.44]  Bye.
[9901.88 --> 9902.64]  Thank you, guys.
[9902.84 --> 9904.34]  You're welcome to dip if you want.
[9905.26 --> 9905.68]  Thank you.
[9905.68 --> 9907.08]  I was there.
[9907.30 --> 9907.62]  Bye.
[9910.54 --> 9910.98]  Bye.
[9914.20 --> 9914.82]  Bye.
[9914.86 --> 9919.16]  Bye.
[9919.18 --> 9919.84]  Bye.
[9920.00 --> 9921.04]  Bye.
[9921.48 --> 9922.30]  Bye.
[9922.96 --> 9924.06]  Bye.
[9924.28 --> 9924.36]  Bye.
[9924.86 --> 9925.20]  Bye.
[9925.42 --> 9926.34]  Bye.
[9930.42 --> 9930.94]  Bye.
[9931.02 --> 9931.24]  Bye.
[9931.36 --> 9931.50]  Bye.
[9931.84 --> 9931.92]  Bye.
[9932.10 --> 9932.12]  Bye.
[9932.26 --> 9932.52]  Bye.
[9932.80 --> 9932.88]  Bye.
[9933.30 --> 9935.30]  Bye.
[9935.50 --> 9935.92]  Bye.
[9938.44 --> 9939.24]  Bye.
[9939.34 --> 9939.98]  Bye.
[9940.08 --> 9940.36]  Bye.
[9940.46 --> 9942.10]  Bye.
[9942.24 --> 9942.26]  Bye.
[9942.32 --> 9942.38]  Bye.
[9942.48 --> 9943.32]  Bye.
[9943.32 --> 9943.40]  Bye.
