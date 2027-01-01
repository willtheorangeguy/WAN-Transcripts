[0.00 --> 5.06]  Everybody happy Friday and welcome to an early WAN show.
[5.38 --> 5.72]  Whoa.
[5.88 --> 7.22]  Whoever saw that one coming?
[7.40 --> 7.74]  Not me.
[7.86 --> 15.38]  And who saw it coming that HDMI's HDCP 2.x copy protection would be bypassed,
[15.38 --> 19.08]  opening the door to high quality 4K rips.
[19.26 --> 22.10]  This is actually kind of huge.
[22.24 --> 24.92]  Also, in other huge media related news,
[24.92 --> 32.82]  ratings discovered that TV firmware has been designed to recognize the test patterns it uses in its reviews.
[35.10 --> 39.90]  Can't say I'm really that shocked, but I'm still disappointed.
[40.24 --> 41.90]  Way to go, TV manufacturers.
[42.64 --> 43.64]  We'll talk about that more later.
[43.66 --> 44.12]  What else we got?
[44.36 --> 46.46]  AI can't do your laundry yet, really.
[46.60 --> 48.72]  It can't clean up after you cook for you.
[48.96 --> 51.28]  It can do art and make music.
[51.28 --> 55.74]  And now, don't you worry, OpenAI has made sure that it unveiled Skydive,
[55.84 --> 57.78]  the thing that can play video games for you.
[58.40 --> 60.22]  So we'll talk about that later on.
[60.54 --> 63.66]  And also, there was another one I wanted to talk about.
[63.76 --> 64.34]  Where is it?
[64.76 --> 66.50]  HDMI's HDCP 2.x.
[66.50 --> 67.44]  I got that one already.
[67.54 --> 68.02]  Oh, darn it.
[68.18 --> 69.20]  I wasn't really listening.
[70.00 --> 73.24]  OpenAI's GPT 6.3 Astra reconstructs shredded documents.
[73.74 --> 76.70]  How can we expect them to listen if you can't even listen?
[76.76 --> 78.14]  So now you can't have secrets either.
[81.28 --> 84.68]  You guys ready to start the show?
[99.00 --> 104.68]  The show is brought to you today by AMD, War Thunder, Fly Digi, and Motion Grey.
[104.68 --> 110.96]  Alongside, of course, our wrap partner, Dbrand, our laptop partner, Dell, and our chair partner, Razer.
[111.26 --> 114.38]  Let's jump right into the headline topic today.
[114.86 --> 119.30]  Zhuxeng Li of Vector35, the company that makes Binary Ninja,
[119.72 --> 123.74]  was using ChatGPT to check whether monitors track what people watch.
[123.80 --> 126.96]  That's been kind of a topic of conversation lately.
[127.12 --> 129.96]  Displays snapshotting what exactly it is that you're up to.
[129.96 --> 134.60]  And anyway, he was digging around, and in one firmware file,
[135.00 --> 141.84]  it turned up a valid HDCP 2.x certificate and the private key that goes with it.
[142.16 --> 147.32]  An AI agent then went through 814 public firmware downloads
[147.32 --> 154.76]  and found 12 working keys in firmware for 303 monitor models from 31 brands.
[155.34 --> 158.12]  Samsung and LG have the most models on the list.
[158.12 --> 163.54]  Lee says, HDCP's encryption held up and the keys got out
[163.54 --> 168.80]  because manufacturers shipped them in update files that anyone can download.
[168.98 --> 174.44]  So, once again, as usual, the flaw in the technology is...
[174.44 --> 175.52]  You guessed it!
[175.78 --> 176.26]  People!
[177.56 --> 178.06]  Yeah!
[178.72 --> 179.00]  Yeah!
[179.56 --> 180.18]  Way to go, people!
[180.18 --> 180.72]  Go, people!
[180.96 --> 181.36]  Yeah!
[182.14 --> 182.62]  Thank you!
[182.62 --> 186.58]  Now, a key cannot decrypt video by itself
[186.58 --> 194.24]  because HDCP 2.x also uses a secret value that every licensed device shares.
[194.76 --> 198.00]  Well, Lee got his hands on that too,
[198.44 --> 202.82]  using a second-hand OnePlus 7 Pro that he rooted,
[203.32 --> 209.44]  and then he found that same value in 627 of the firmware files.
[209.44 --> 211.72]  This is a great article, by the way.
[211.82 --> 213.14]  Go read it on Binary Ninja,
[213.26 --> 215.96]  because there's lots of extra details that are not in our notes here.
[216.46 --> 219.42]  But one of the things that I thought was really interesting is he was like,
[219.46 --> 222.64]  oh, yeah, now that I knew what I was looking for,
[223.00 --> 225.52]  it was so obviously there in all of them.
[225.60 --> 225.78]  Yeah.
[226.20 --> 229.20]  But if you didn't know what you were looking for,
[229.26 --> 230.72]  then it wasn't obvious at all.
[230.72 --> 236.62]  From there, he built his own HDCP receiver on an FPGA board,
[236.78 --> 241.42]  and an AI agent wrote the HDPC logic for it from scratch.
[242.08 --> 245.52]  All 12 keys passed the handshake with a MacBook Pro,
[245.72 --> 248.64]  and the board decrypted the video coming out of it.
[249.18 --> 252.38]  Lee also says that he captured 4K Netflix from Safari,
[252.64 --> 254.90]  but he held back the details.
[255.78 --> 258.02]  Lee has not published the keys,
[258.02 --> 260.20]  and he reported the leak to monitor makers.
[260.34 --> 264.80]  Actually, he's got a really great timeline of sort of his outreach
[264.80 --> 267.36]  and who he heard back from and what they said.
[267.80 --> 270.22]  And as usual with these kinds of leaks,
[270.70 --> 276.88]  the responses ranged from disappointing to non-existent.
[277.56 --> 277.76]  Yeah.
[278.08 --> 280.28]  I'm assuming some of them were relatively aggressive.
[280.58 --> 283.30]  It's worth noting that their legal liability,
[283.30 --> 287.30]  I think I saw this in sort of some of the public discourse around this,
[287.34 --> 288.32]  so take this for what it is.
[288.40 --> 290.40]  It's 14th-hand information.
[290.78 --> 294.50]  But their legal liability for being responsible for this leak
[294.50 --> 296.40]  could be astronomical.
[296.82 --> 297.12]  Oh.
[297.56 --> 299.44]  Because otherwise,
[299.98 --> 303.30]  what would prevent them from having published these,
[303.62 --> 304.84]  and leaked them 10 years ago?
[305.30 --> 305.56]  Right?
[305.68 --> 309.42]  There's enormous, enormous money on the line
[309.42 --> 311.72]  for this kind of media.
[311.72 --> 314.26]  It's probably good for them, then,
[314.50 --> 316.44]  that it's kind of a range of companies.
[317.26 --> 318.14]  I guess.
[320.22 --> 327.18]  The more companies with which to seek legal recompensation from,
[327.50 --> 329.06]  I mean, I don't think it changes much.
[330.32 --> 331.00]  Anyway,
[331.84 --> 334.72]  on October 10th,
[334.72 --> 338.44]  he reported the leak to DCP,
[338.44 --> 340.02]  and DCP told him,
[340.10 --> 342.02]  so this is the group that licenses HDCP,
[342.46 --> 346.96]  told him that it will not be able to answer any questions regarding this matter.
[347.92 --> 348.40]  HDCP,
[348.86 --> 350.04]  like the organization DCP,
[350.12 --> 352.58]  does have a way to revoke leaked keys,
[353.22 --> 357.94]  but Lee found that DCP's revocation list for 2.x is empty.
[358.72 --> 360.08]  And what could happen,
[360.18 --> 361.78]  if they revoke these keys,
[362.18 --> 366.72]  is that protected playback could be cut off on monitors that people already own.
[366.72 --> 368.82]  There does not appear to be any,
[368.94 --> 369.46]  at least,
[369.60 --> 370.74]  convenient way
[370.74 --> 376.08]  to update the firmware of many displays.
[376.22 --> 377.20]  Some of them support it,
[377.24 --> 378.08]  but many don't.
[378.52 --> 379.80]  Or at least not easily.
[382.06 --> 382.40]  Anyway,
[382.54 --> 383.88]  LG told him,
[384.00 --> 386.96]  they were the first to reply that the keys were unused to faults,
[387.10 --> 389.18]  then they confirmed the problem and set a fix as planned,
[389.26 --> 391.54]  and Pixio confirmed it, too.
[391.92 --> 393.24]  Our discussion question here is,
[393.24 --> 395.64]  do you think HDCP 2x is savable at this point,
[395.66 --> 396.46]  or does it need a new version?
[396.74 --> 397.04]  Frankly,
[397.22 --> 401.38]  I am not technically qualified to answer that question,
[401.50 --> 403.40]  but it's a great discussion question,
[403.54 --> 404.60]  and someone should have it.
[404.80 --> 407.26]  As for what this means going forward,
[407.36 --> 409.28]  I've had quite a few people in the chat saying,
[409.40 --> 409.50]  hey,
[409.90 --> 410.22]  you know,
[410.28 --> 412.68]  we have 4K rips already.
[412.68 --> 418.14]  This makes it way easier,
[418.48 --> 419.96]  and way more flexible.
[420.16 --> 422.56]  You could take any source,
[423.10 --> 423.30]  right,
[423.54 --> 427.54]  run it through this HDCP stripper effectively,
[427.86 --> 430.88]  and then output it into any capture device,
[431.20 --> 432.72]  and then now you could just capture,
[432.80 --> 433.04]  like,
[433.70 --> 437.66]  bit perfect 4K from literally anything.
[437.66 --> 441.84]  It's pretty mind-blowing.
[444.34 --> 445.86]  TorpedoBench in Floatplane Chat asks,
[445.96 --> 446.66]  being a media source,
[446.74 --> 449.02]  has Floatplane ever needed to interact with HDCP?
[449.28 --> 449.44]  No.
[449.60 --> 451.40]  Let me show you something really cool on Floatplane.
[451.86 --> 454.14]  If you were a member of Floatplane,
[454.24 --> 455.78]  lmg.gg slash floatplane,
[455.86 --> 457.28]  where there's lots of extras,
[457.50 --> 458.38]  and behind the scenes,
[458.58 --> 460.02]  and exclusive content,
[460.02 --> 464.32]  you would know that all you gotta do
[464.32 --> 467.00]  to download content from Floatplane
[467.00 --> 468.14]  is click this button,
[468.56 --> 470.74]  and then you pick a resolution up to 4K,
[471.02 --> 472.36]  and you download the file.
[472.60 --> 474.80]  We don't have any kind of copy protection
[474.80 --> 475.48]  on the platform,
[475.68 --> 477.24]  so I've had a lot of people reach out to me,
[477.52 --> 477.84]  well, okay,
[477.88 --> 478.90]  we do have copy protection,
[479.06 --> 479.36]  but not,
[479.72 --> 481.60]  once you are authenticated,
[481.88 --> 484.54]  the content itself is not protected in any way.
[484.58 --> 486.98]  You just download a DRM-3 file.
[486.98 --> 491.60]  That is a toggleable option by a creator,
[492.06 --> 493.98]  so it's not necessarily true for every single creator.
[494.30 --> 496.20]  Linus Media Group has it on for all of their channels.
[496.76 --> 497.62]  That's a really good point.
[497.90 --> 498.34]  So anyway,
[498.54 --> 501.36]  I've often told people in countries
[501.36 --> 503.18]  where their currency is not as strong
[503.18 --> 505.10]  who want to subscribe to Floatplane
[505.10 --> 506.98]  but can't afford the monthly subscription,
[507.40 --> 508.98]  hey, why don't you just subscribe for a month,
[510.02 --> 511.70]  download everything that you want to watch,
[512.16 --> 513.84]  and then unsubscribe,
[514.02 --> 515.14]  rinse and repeat a year later.
[515.14 --> 515.78]  Because people,
[516.04 --> 517.76]  there was like a GitHub project somewhere
[517.76 --> 518.46]  that was like,
[518.54 --> 518.74]  hey,
[518.98 --> 521.88]  download every single video all at once
[521.88 --> 522.66]  from Floatplane,
[522.86 --> 525.10]  and it was getting like actually really annoying
[525.10 --> 526.44]  to deal with on the infrastructure side,
[526.50 --> 528.42]  so we do throttle downloads like decently hard.
[529.42 --> 529.66]  All right.
[529.88 --> 532.44]  It's a lot harder
[532.44 --> 536.42]  to serve one person downloading 5,000 videos
[536.42 --> 537.66]  all at the exact same time
[537.66 --> 541.00]  than it is to support a bunch of people
[541.00 --> 542.56]  watching videos in small chunks
[542.56 --> 543.32]  as they stream through.
[543.32 --> 545.66]  So we try to balance things out a little bit.
[545.82 --> 546.44]  Right now,
[546.56 --> 548.62]  it's balanced mostly
[548.62 --> 550.62]  for the people that have like Plex servers
[550.62 --> 552.68]  that auto-download videos in the background.
[553.02 --> 554.52]  So it like kind of slow trickles,
[554.60 --> 555.28]  but you get the download.
[557.18 --> 557.78]  There you go.
[558.08 --> 559.00]  It's not perfect.
[559.26 --> 559.92]  You can do it,
[560.00 --> 561.26]  but apparently it will be slow.
[561.62 --> 562.26]  Yeah, kind of.
[562.58 --> 562.78]  Yep.
[562.90 --> 563.08]  Yep.
[563.26 --> 565.42]  Well, we never claimed to not be a little slow here.
[565.42 --> 568.80]  What do you want to talk about next?
[570.72 --> 571.46]  Let's see.
[572.50 --> 575.62]  There's a bunch of crazy AI topics.
[576.64 --> 578.98]  There's so many crazy cybersecurity topics.
[579.20 --> 582.48]  I didn't even like put a lot of them in here
[582.48 --> 583.54]  because I was just like,
[583.62 --> 585.06]  okay, so the world's on fire.
[585.06 --> 585.14]  Sure.
[586.70 --> 587.66]  This will be it then.
[587.72 --> 590.08]  We'll just address it in one go here.
[590.14 --> 591.02]  The world's on fire.
[592.12 --> 593.20]  Is that what we're doing with the AI topics?
[593.26 --> 594.16]  Because that's like half the doc.
[594.52 --> 595.38]  No, no, no, no, no.
[595.42 --> 596.94]  That was the cybersecurity topics.
[597.32 --> 598.92]  Like all the breaches and hacks.
[598.92 --> 601.54]  Oh, I mean, that's like a lot of the doc.
[601.60 --> 601.86]  Yeah.
[602.48 --> 602.80]  All right.
[604.40 --> 604.76]  Yeah.
[604.84 --> 606.92]  Critical Windows vulnerabilities getting hammered.
[607.68 --> 609.22]  Fresh attacks continue to target
[609.22 --> 610.76]  the so-called nemesis vulnerability
[610.76 --> 613.78]  on Microsoft's IIS web server
[613.78 --> 615.08]  revealed last week,
[615.08 --> 617.38]  which allows arbitrary code execution,
[617.62 --> 619.48]  which is bad,
[619.58 --> 621.44]  in case you did not know.
[621.74 --> 624.94]  Research has found at least 90 .gov websites
[624.94 --> 625.54]  in the U.S.
[625.54 --> 626.62]  currently serving up
[626.62 --> 628.94]  persistent administrator shells open.
[629.68 --> 631.80]  I like my code like I like my women.
[632.60 --> 633.16]  Arbitrary.
[633.40 --> 634.30]  Persistently open.
[635.22 --> 637.54]  More than 600 non-government servers
[637.54 --> 638.74]  similarly compromised.
[639.22 --> 640.78]  And more than...
[640.78 --> 642.60]  Look, I'm not Ethan, okay?
[647.42 --> 648.76]  That's multi-server.
[649.34 --> 651.44]  Yeah, there was like piss involved, I think.
[651.80 --> 652.24]  What?
[652.86 --> 654.10]  Yeah, don't worry about it.
[654.30 --> 656.56]  I don't care enough about
[656.56 --> 657.52]  either of those situations
[657.52 --> 658.48]  to be up to date.
[662.02 --> 664.20]  Attacks against 17 U.S.-based
[664.20 --> 665.40]  unemployment systems
[665.40 --> 666.86]  prompted seven state governments
[666.86 --> 668.52]  to take down web-facing systems
[668.52 --> 669.44]  and the U.S.
[669.44 --> 670.48]  Social Security system
[670.48 --> 671.72]  terminated its connections
[671.72 --> 672.94]  with the states
[672.94 --> 674.16]  to prevent further
[674.16 --> 675.58]  infection.
[676.90 --> 678.22]  Do you think they were
[678.22 --> 679.16]  preventing infection?
[679.40 --> 679.70]  Yes.
[680.46 --> 682.36]  I think there's a lot of affection
[682.36 --> 684.08]  and infection
[684.08 --> 685.30]  going around.
[685.76 --> 687.54]  Nemesis is particularly dangerous
[687.54 --> 688.52]  because of an unfortunate
[688.52 --> 689.78]  combination of traits.
[689.78 --> 691.64]  It impacts all supported
[691.64 --> 693.00]  versions of Windows
[693.00 --> 694.70]  when IIS is installed
[694.70 --> 696.16]  and with all the default
[696.16 --> 697.64]  security mitigations enabled.
[698.14 --> 699.78]  It requires no pre-configuration
[699.78 --> 701.30]  and requires no misuse
[701.30 --> 702.16]  of system memory.
[702.52 --> 703.50]  It works when websites
[703.50 --> 704.86]  are using large enterprise
[704.86 --> 705.68]  web apps like
[705.68 --> 706.34]  Exchanger,
[706.70 --> 707.96]  Microsoft RD Web,
[708.32 --> 709.32]  Citrix Workspace,
[709.74 --> 711.24]  and Symantec Enterprise Vault.
[711.24 --> 713.46]  According to W3 Techs
[713.46 --> 714.82]  and Netcraft surveys,
[715.02 --> 716.32]  IIS is in use
[716.32 --> 717.02]  on between
[717.02 --> 718.44]  two to six percent
[718.44 --> 719.72]  of public domains.
[720.76 --> 721.20]  If you're running
[721.20 --> 722.54]  an IIS server somewhere,
[723.02 --> 723.96]  please go check it
[723.96 --> 725.02]  for signs of compromise
[725.02 --> 726.34]  and patch it immediately.
[726.84 --> 727.52]  And then there's a note
[727.52 --> 728.12]  here in brackets
[728.12 --> 730.12]  that is pretty good.
[730.48 --> 731.24]  And it says,
[731.36 --> 731.92]  and then go learn
[731.92 --> 732.44]  about Linux.
[733.28 --> 733.72]  Yeah.
[734.00 --> 734.64]  Thanks, Jordan.
[735.26 --> 735.90]  That's good.
[736.08 --> 736.70]  That's excellent.
[737.62 --> 737.78]  Yeah.
[737.78 --> 739.52]  Okay, what else?
[739.60 --> 739.90]  What else?
[740.02 --> 741.08]  Oh, hey, hey, hey, hey!
[741.64 --> 744.80]  I am on Microsoft Teams!
[745.68 --> 746.26]  Logged in.
[746.48 --> 747.30]  Hack the mainframe.
[747.52 --> 748.40]  Oh, yeah, yeah, yeah, yeah.
[748.42 --> 749.14]  It turns out
[749.14 --> 751.30]  the answer to the question
[751.30 --> 752.08]  was...
[752.08 --> 752.22]  Be nice to those.
[752.22 --> 753.22]  ...was...
[753.22 --> 755.34]  He's just product testing.
[755.34 --> 755.64]  What was it?
[755.68 --> 757.08]  Nebraska or something?
[757.32 --> 758.58]  Which one was it?
[758.82 --> 759.30]  Arizona.
[760.00 --> 761.16]  The answer to the question
[761.16 --> 762.10]  is Arizona.
[762.34 --> 763.46]  But not other places
[763.46 --> 764.94]  in the same time zone.
[765.26 --> 767.32]  So I had so many people
[767.32 --> 767.80]  telling me,
[767.86 --> 768.96]  is your time zone correct?
[769.12 --> 769.54]  And it was.
[769.56 --> 770.54]  Is your time zone running?
[770.62 --> 771.18]  You should go out
[771.18 --> 771.66]  and catch it.
[771.72 --> 772.64]  I'm like, yeah, yeah, yeah, yeah.
[772.66 --> 773.06]  I got it.
[773.10 --> 774.06]  But the time zone, okay?
[774.08 --> 775.12]  I'm on the right time zone.
[775.44 --> 776.70]  Because Windows has
[776.70 --> 778.06]  like a new BC
[778.06 --> 779.16]  doesn't have
[779.16 --> 781.20]  daylight savings time time zone.
[781.38 --> 783.08]  And then I also tried
[783.08 --> 784.34]  setting it to...
[784.34 --> 784.74]  I forget.
[784.80 --> 785.64]  It was either Alberta
[785.64 --> 786.56]  or Yukon,
[786.72 --> 787.84]  which is the same
[787.84 --> 789.76]  minus seven time zone.
[789.90 --> 790.00]  Yeah.
[790.14 --> 791.84]  And that did not fix it.
[792.36 --> 793.34]  Well, you specifically
[793.34 --> 794.74]  have to set it
[794.74 --> 796.66]  to Arizona minus seven.
[796.66 --> 798.86]  And then magically
[798.86 --> 799.74]  you can log in
[799.74 --> 800.76]  and then you can set it back.
[801.78 --> 802.36]  Why me?
[803.54 --> 805.02]  Why not the rest of you?
[806.06 --> 807.64]  We already had to set it to Arizona.
[807.78 --> 808.42]  Why me?
[808.58 --> 809.46]  You did not.
[809.68 --> 810.24]  You did not.
[810.38 --> 811.96]  That's a damn lie.
[812.12 --> 813.12]  I actually did.
[813.58 --> 813.96]  Really?
[814.14 --> 814.34]  What?
[814.54 --> 814.90]  Yeah.
[815.26 --> 815.52]  Why?
[815.52 --> 817.50]  Because it was causing
[817.50 --> 818.68]  all sorts of problems.
[819.20 --> 820.36]  Because everything else
[820.36 --> 820.90]  had updated
[820.90 --> 822.50]  to be the BC time zone,
[822.62 --> 823.04]  but, you know,
[823.08 --> 823.96]  the computer didn't.
[823.96 --> 825.28]  And this was before
[825.28 --> 826.50]  we had the ability
[826.50 --> 827.60]  to change the time zone.
[827.80 --> 829.42]  But you had a new laptop
[829.42 --> 831.54]  that was in this middle ground
[831.54 --> 834.16]  of it set the BC time zone,
[834.24 --> 835.64]  but we had to do that beforehand.
[836.02 --> 837.44]  You already logged into Teams
[837.44 --> 838.48]  on your other computers
[838.48 --> 839.38]  before the time zone.
[839.42 --> 840.12]  So it's like,
[840.12 --> 841.10]  you know,
[841.18 --> 842.06]  comedy of errors.
[842.44 --> 843.96]  Well, I am...
[843.96 --> 848.32]  I'm still over Microsoft 365.
[848.58 --> 849.56]  I'm still ready to move on
[849.56 --> 850.60]  because if they had just
[850.60 --> 852.50]  given me a meaningful error,
[852.98 --> 853.86]  system date...
[853.86 --> 854.96]  Remember when
[854.96 --> 857.12]  system date and time mismatches
[857.12 --> 858.24]  used to just give you that error?
[858.58 --> 859.12]  And you'd be like,
[859.24 --> 860.44]  okay, that's the only reason
[860.44 --> 861.78]  I know how to troubleshoot that
[861.78 --> 862.94]  is because things
[862.94 --> 864.18]  used to give you that error.
[864.26 --> 864.64]  They'd be like,
[864.68 --> 865.94]  hey, is your system time correct?
[866.48 --> 867.58]  You should go out and catch it.
[867.96 --> 869.70]  People are already mad at me,
[869.78 --> 870.30]  by the way.
[870.84 --> 871.54]  For what?
[871.78 --> 872.84]  Abandoning Office 365.
[874.10 --> 874.50]  Oh.
[875.00 --> 875.72]  It is what it is.
[876.04 --> 876.26]  Cool.
[876.26 --> 877.24]  We have to drop one of them.
[877.64 --> 878.38]  Okay, you know what?
[878.38 --> 880.22]  I support those people.
[880.32 --> 881.36]  I support those people.
[881.86 --> 882.58]  I...
[882.58 --> 883.28]  Do it anyway.
[883.34 --> 883.68]  Do it anyway.
[883.78 --> 885.00]  I'll hide behind Luke as a shield.
[886.86 --> 889.26]  My line that I've been giving people is
[889.26 --> 891.96]  we have three things plugged in, basically.
[892.48 --> 893.60]  Just Microsoft, Slack.
[893.72 --> 894.52]  Slack's not so much,
[894.60 --> 895.40]  but still technically.
[895.76 --> 896.60]  Microsoft, Slack,
[896.74 --> 898.26]  and Google Workspace.
[898.74 --> 899.10]  And I'm like,
[899.14 --> 901.02]  we have to result with one plug.
[901.40 --> 901.68]  Yeah.
[901.78 --> 902.52]  Which one...
[902.52 --> 903.54]  Which two do you unplug?
[903.54 --> 904.38]  And then he's like,
[904.42 --> 904.98]  oh, okay.
[905.54 --> 906.04]  I'm like, yeah,
[906.12 --> 907.04]  so what do you want?
[907.04 --> 908.74]  Come on.
[910.24 --> 914.02]  This man sassing the employees live on stream, Luke.
[916.46 --> 917.66]  I see no evil.
[917.92 --> 918.28]  Fight me.
[918.44 --> 919.02]  Hear no evil.
[919.16 --> 920.00]  They're open back.
[920.08 --> 920.70]  They're open back.
[920.80 --> 921.46]  I hear everything.
[922.74 --> 924.48]  Hey, this is cool.
[924.80 --> 926.50]  Oh, I've got so much cool stuff
[926.50 --> 927.76]  to show you guys.
[928.70 --> 929.14]  Okay.
[929.72 --> 931.54]  Want to check out some headphones?
[931.54 --> 932.96]  Yeah.
[933.52 --> 934.74]  LMG.GG.
[934.74 --> 935.74]  What?
[936.00 --> 937.12]  I want more info.
[937.56 --> 938.60]  Is there more info?
[939.14 --> 940.50]  Well, yeah, there's some.
[941.02 --> 941.34]  Nice.
[941.46 --> 941.80]  Hold on.
[941.88 --> 943.52]  Just chill.
[943.66 --> 944.62]  Just relax for a second.
[944.72 --> 944.88]  Okay.
[945.18 --> 946.92]  I'm trying to figure out how this works.
[946.96 --> 947.14]  Okay.
[947.18 --> 947.36]  Okay.
[947.36 --> 947.60]  Okay.
[947.74 --> 948.10]  Okay.
[948.16 --> 948.38]  Okay.
[948.46 --> 948.70]  Okay.
[948.74 --> 949.56]  Check this out.
[949.56 --> 950.12]  Okay.
[950.18 --> 952.04]  So we've got renders.
[952.20 --> 954.32]  We've got renders of the headphones that I'm wearing.
[954.46 --> 955.04]  Are you going to do it?
[955.06 --> 955.60]  These are the LTT.
[955.60 --> 956.90]  Of course I'm going to do it.
[956.96 --> 957.98]  These are the LTT headphones.
[958.52 --> 959.62]  So this was just,
[959.74 --> 962.16]  this was vibe coded by one of our guys.
[962.62 --> 964.10]  He whipped it up pretty quickly,
[964.10 --> 965.76]  but it's pretty cool.
[965.86 --> 966.82]  It works just fine.
[966.98 --> 968.02]  And check this out.
[968.08 --> 968.44]  Check this out.
[968.58 --> 969.44]  You're wearing them though.
[969.70 --> 969.90]  Okay.
[969.92 --> 970.18]  Hold on.
[970.20 --> 970.44]  Hold on.
[970.48 --> 970.76]  Hold on.
[971.12 --> 971.78]  Oh, right.
[971.84 --> 973.32]  Well, that might mess it up a little bit,
[973.36 --> 974.36]  but don't worry about that.
[974.48 --> 974.86]  Don't worry about that.
[974.86 --> 975.24]  It'll still work.
[975.24 --> 975.42]  Okay.
[975.46 --> 975.70]  Hold on.
[975.72 --> 975.92]  Hold on.
[975.92 --> 976.74]  I got to move the mic.
[977.66 --> 978.86]  Oh, dang.
[980.98 --> 982.76]  So it lets you try them on,
[982.84 --> 983.80]  which as you can see,
[983.90 --> 985.54]  which as you can see is,
[985.60 --> 986.74]  you know,
[986.96 --> 987.84]  is working.
[989.26 --> 990.72]  You can adjust the fit too.
[990.88 --> 993.90]  So I find it tends to ride like too far forward on your head.
[994.88 --> 995.24]  Okay.
[995.40 --> 996.14]  So you can,
[996.26 --> 996.40]  yeah,
[996.40 --> 997.94]  you can adjust like the size and the height.
[998.36 --> 998.76]  Okay.
[998.76 --> 1000.14]  That's probably not healthy.
[1000.34 --> 1002.00]  That's a pretty intense headphone dent.
[1002.96 --> 1003.56]  There you go.
[1003.62 --> 1004.06]  Right there.
[1004.18 --> 1004.52]  Right there.
[1004.58 --> 1004.90]  So yeah,
[1004.90 --> 1007.50]  we can use the real headphones to align.
[1008.54 --> 1008.82]  I mean,
[1008.86 --> 1009.00]  no,
[1009.04 --> 1009.78]  I think the size,
[1009.86 --> 1011.24]  I think the size was pretty bang on.
[1011.42 --> 1012.04]  Size is pretty good.
[1012.12 --> 1012.26]  Yeah.
[1012.30 --> 1012.52]  Pretty,
[1012.64 --> 1013.28]  pretty solid.
[1014.10 --> 1014.50]  Yeah.
[1014.50 --> 1016.02]  You can just see like the bottom of the band,
[1016.42 --> 1016.98]  but you know,
[1016.98 --> 1017.20]  yeah,
[1017.66 --> 1017.92]  yeah,
[1017.96 --> 1019.08]  whatever you guys,
[1019.18 --> 1019.82]  you guys get it.
[1020.08 --> 1022.76]  I've also got some other cool stuff to show you guys.
[1023.24 --> 1023.64]  Um,
[1025.08 --> 1025.58]  oh man,
[1025.58 --> 1026.48]  this is going to take a,
[1026.48 --> 1028.64]  you can go to that link and try it out yourself.
[1030.34 --> 1030.92]  Oh yeah,
[1030.96 --> 1031.62]  sure you can.
[1033.14 --> 1033.54]  Hmm.
[1033.54 --> 1033.98]  Hmm.
[1034.24 --> 1036.22]  I just got the cleanest link in the world,
[1036.32 --> 1037.16]  but you can go to it.
[1037.24 --> 1038.48]  I just got a little bit of,
[1038.70 --> 1038.98]  Oh,
[1039.02 --> 1039.42]  nevermind.
[1039.56 --> 1039.82]  Really?
[1040.00 --> 1040.98]  We actually did that.
[1041.08 --> 1041.44]  Nice.
[1041.78 --> 1044.76]  So it's LMG dot GG slash Omega design.
[1045.44 --> 1045.76]  Yes.
[1046.36 --> 1046.82]  There we go.
[1046.92 --> 1047.06]  Yeah.
[1047.06 --> 1048.34]  So you guys can play around with it too.
[1048.50 --> 1050.54]  I was about to show you guys some,
[1050.54 --> 1052.46]  some alternate colorways.
[1053.02 --> 1053.42]  Uh,
[1053.42 --> 1056.50]  but I am no longer going to be doing that.
[1056.66 --> 1057.06]  Oh,
[1057.42 --> 1062.56]  because it turns out a couple of the things that I had wanted to do may not be possible.
[1062.56 --> 1062.82]  Okay.
[1062.82 --> 1063.42]  There's one,
[1063.62 --> 1065.28]  there's one that I can show you guys.
[1066.10 --> 1066.54]  Uh,
[1066.54 --> 1066.98]  but don't,
[1067.06 --> 1068.12]  don't hold me to this.
[1069.56 --> 1070.00]  Oh,
[1070.16 --> 1071.80]  Sebastian's watching right now.
[1071.80 --> 1071.96]  Yeah.
[1071.96 --> 1078.26]  This is what happens when we go live during the work day is everybody forgets that watching
[1078.26 --> 1079.50]  WAN show is not work.
[1079.90 --> 1080.46]  And,
[1080.50 --> 1080.80]  uh,
[1081.04 --> 1083.34]  it's just apparently have WAN show.
[1083.34 --> 1085.78]  You can,
[1085.90 --> 1087.88]  you can get really close to the model.
[1088.30 --> 1088.92]  Look at that.
[1089.30 --> 1090.16]  Look at that screw.
[1092.38 --> 1092.82]  Wow.
[1094.66 --> 1095.14]  Uh,
[1095.18 --> 1095.42]  yeah,
[1095.42 --> 1096.02]  you can show,
[1096.16 --> 1097.30]  you can show these two,
[1097.40 --> 1097.56]  Dan.
[1097.92 --> 1098.22]  I'm,
[1098.22 --> 1099.06]  I'm sending you two.
[1099.80 --> 1105.02]  So in addition to the all black colorway that I'm wearing right now.
[1105.02 --> 1105.88]  So here's the,
[1106.06 --> 1107.30]  here's the Linus cam with the,
[1107.48 --> 1107.64]  actually,
[1107.78 --> 1107.90]  no,
[1107.96 --> 1108.16]  this,
[1108.26 --> 1109.08]  this would be black.
[1109.34 --> 1109.56]  So this,
[1109.70 --> 1110.54]  but not black,
[1110.64 --> 1110.92]  black,
[1111.00 --> 1111.58]  like,
[1111.66 --> 1111.90]  like,
[1111.90 --> 1113.02]  like dark metal brushes.
[1113.34 --> 1115.14]  Like black metal,
[1115.34 --> 1115.60]  you know?
[1115.90 --> 1116.26]  Uh,
[1116.26 --> 1116.74]  so this is,
[1116.90 --> 1117.64]  this is black.
[1118.28 --> 1118.68]  And,
[1118.76 --> 1118.98]  uh,
[1118.98 --> 1120.72]  Dan's got a couple more for you guys.
[1122.52 --> 1126.18]  So that's going to be like the LTT edition,
[1126.48 --> 1126.72]  you know,
[1126.72 --> 1128.32]  like kind of the black and orange,
[1128.32 --> 1129.78]  like black and orange,
[1129.78 --> 1130.20]  uh,
[1130.20 --> 1131.88]  screwdriver kind of equivalent.
[1132.12 --> 1135.68]  So I'm hoping to have this guy available at launch.
[1136.76 --> 1137.24]  Um,
[1137.42 --> 1141.66]  and then the other one that I can show you guys is a retro.
[1141.66 --> 1143.54]  So these are,
[1143.62 --> 1144.52]  these are just renders,
[1144.60 --> 1144.80]  right?
[1144.84 --> 1147.24]  So the actual materials will look a little bit different.
[1147.72 --> 1148.92]  What colors is that?
[1149.06 --> 1149.96]  That's it's,
[1150.02 --> 1150.32]  um,
[1150.32 --> 1152.86]  so that's the actual headband color that I have.
[1152.86 --> 1153.30]  Okay.
[1153.74 --> 1154.32]  So silver.
[1154.52 --> 1154.72]  Yeah.
[1154.72 --> 1158.68]  And then we would do brushed silver on the ear cups to match.
[1158.86 --> 1159.26]  Okay.
[1159.92 --> 1160.40]  Brushed.
[1160.50 --> 1161.06]  If we can,
[1161.56 --> 1162.24]  we will,
[1162.34 --> 1162.54]  we'll,
[1162.70 --> 1164.20]  so I'm sure about the perforated.
[1164.50 --> 1166.32]  I'm sure about the brushness and the,
[1166.38 --> 1166.48]  yeah,
[1166.52 --> 1166.82]  whatever.
[1166.82 --> 1169.56]  But the point is silver on the grills,
[1170.12 --> 1171.02]  silver on the top.
[1171.12 --> 1172.40]  You should do a knock to a collab.
[1172.84 --> 1173.16]  Um,
[1173.28 --> 1175.26]  that would be so far,
[1175.26 --> 1176.74]  so far down the road.
[1176.90 --> 1180.72]  And there are some challenges around doing certain colors on the headband.
[1180.86 --> 1181.34]  That makes sense.
[1181.34 --> 1184.00]  We have durability concerns around the,
[1184.06 --> 1184.44]  um,
[1184.82 --> 1186.18]  like the adjustment dutes.
[1186.44 --> 1186.68]  Yeah.
[1186.68 --> 1188.18]  I mean,
[1188.26 --> 1190.30]  literally my headphones that I have at home,
[1190.40 --> 1197.86]  every single person that I know of that has had those headphones anywhere near as long as me has cracks right down the middle of where that band connects.
[1198.08 --> 1198.28]  Yeah.
[1198.38 --> 1199.24]  So actually,
[1199.40 --> 1199.66]  ah,
[1199.68 --> 1199.88]  man,
[1199.96 --> 1200.74]  certain things like that.
[1200.84 --> 1201.10]  Maybe I'll,
[1201.10 --> 1203.56]  maybe I'll give you guys a few more details about them right now.
[1203.56 --> 1205.60]  Cause there is some pretty cool stuff to talk about.
[1205.74 --> 1206.74]  If you're hearing the squeakiness,
[1206.82 --> 1207.96]  apparently that's just a prototype.
[1208.28 --> 1208.60]  Early tooling.
[1208.84 --> 1209.00]  Yeah.
[1209.08 --> 1209.34]  Yes.
[1209.34 --> 1210.46]  We're aware of the squeakiness.
[1210.46 --> 1211.60]  That's not going to be a thing.
[1211.98 --> 1212.40]  Um,
[1212.42 --> 1213.10]  so in here,
[1213.10 --> 1216.50]  so that piece that you were saying that you've had like cracking issues with,
[1216.50 --> 1217.36]  um,
[1217.52 --> 1217.88]  can be,
[1217.96 --> 1220.64]  we left the screws exposed so you can,
[1220.86 --> 1221.38]  can kind of,
[1221.44 --> 1221.66]  Oh yeah.
[1221.66 --> 1223.02]  You can kind of see them in there.
[1223.02 --> 1225.14]  I also just showed it in the model earlier.
[1225.26 --> 1225.38]  Oh,
[1225.40 --> 1225.56]  right.
[1225.64 --> 1225.80]  Yeah.
[1225.80 --> 1227.18]  So there's two screws right there.
[1227.46 --> 1227.82]  Uh,
[1227.82 --> 1229.42]  taking those two,
[1229.42 --> 1234.34]  those two clamshell pieces off is as simple as just removing those two screws.
[1234.46 --> 1235.34]  Just pop off.
[1235.40 --> 1236.70]  If you remove your ear,
[1236.90 --> 1237.20]  uh,
[1237.20 --> 1237.84]  your ear pad,
[1238.12 --> 1238.82]  um,
[1239.20 --> 1240.46]  the screws are just there.
[1241.02 --> 1243.62]  So while it's not like modular,
[1244.36 --> 1244.66]  you know,
[1244.70 --> 1246.48]  it's not like a modular headphone or anything,
[1246.50 --> 1247.12]  like that,
[1247.12 --> 1251.06]  it's highly like service user serviceable.
[1251.20 --> 1251.42]  Yeah.
[1251.46 --> 1253.04]  Cause of course it would be,
[1253.10 --> 1253.46]  you know,
[1253.78 --> 1254.02]  uh,
[1254.02 --> 1254.38]  it's us.
[1254.46 --> 1254.66]  Right.
[1255.24 --> 1255.68]  Um,
[1256.44 --> 1259.24]  and one of the really cool things about these side pieces,
[1259.24 --> 1260.64]  we're actually going to be updating them.
[1260.74 --> 1264.50]  So the right now we have kind of minus cam,
[1264.62 --> 1268.26]  we got kind of like three dots on here for the right side orientation.
[1268.58 --> 1270.14]  So we're not going to do that.
[1270.38 --> 1273.50]  We're going to move it back here on these.
[1273.50 --> 1275.22]  So we're going to have the dots here instead.
[1275.38 --> 1279.10]  And the reason for doing that is because that'll make these two pieces.
[1279.26 --> 1279.84]  Non-unique.
[1280.52 --> 1280.88]  Symmetrical.
[1281.10 --> 1281.28]  Yeah.
[1281.58 --> 1282.36]  Or not symmetrical,
[1282.46 --> 1282.84]  identical.
[1283.16 --> 1283.30]  Yeah.
[1283.50 --> 1285.56]  So by using the same mold for these,
[1285.68 --> 1287.62]  it would mean that if say,
[1287.70 --> 1288.24]  for example,
[1288.34 --> 1289.30]  another creator,
[1289.94 --> 1291.86]  I don't want to put words in anyone's mouth,
[1291.86 --> 1294.06]  but say another creator was like,
[1294.54 --> 1294.72]  Oh,
[1294.78 --> 1296.88]  I want to do a like colorway.
[1297.12 --> 1297.40]  Uh,
[1297.40 --> 1301.66]  well not just that because the only LTT branding on it is right here.
[1301.76 --> 1302.16]  That's it.
[1302.42 --> 1305.90]  So if they wanted to put their own branding on the headphones altogether,
[1305.90 --> 1308.84]  in addition to doing a different colorway,
[1308.94 --> 1310.82]  then that could be done for,
[1310.92 --> 1316.92]  I think it's like between five and $10,000 of two lane cost to redo this piece.
[1316.92 --> 1320.44]  So they could conceivably do this with like a,
[1320.74 --> 1321.18]  you know,
[1321.42 --> 1321.78]  10,
[1322.28 --> 1329.20]  a five to $10 adder on as few as a thousand pieces,
[1329.46 --> 1331.56]  which is pretty cool.
[1332.14 --> 1332.62]  Um,
[1332.74 --> 1333.46]  I can think of,
[1333.58 --> 1333.80]  uh,
[1334.60 --> 1336.94]  I can definitely think of some names,
[1337.10 --> 1339.90]  which is exactly why I'm not naming any names.
[1339.90 --> 1340.38]  Yeah.
[1340.70 --> 1341.18]  Um,
[1341.18 --> 1344.16]  and that definitely won't happen at launch.
[1344.28 --> 1344.44]  No,
[1344.52 --> 1344.64]  no,
[1344.64 --> 1344.80]  no,
[1344.80 --> 1344.98]  no.
[1344.98 --> 1348.40]  But there's quite a few pieces that can have the colors altered.
[1348.60 --> 1348.96]  Is this,
[1349.08 --> 1351.72]  I don't think I've seen this version actually.
[1352.38 --> 1352.98]  Probably not.
[1353.10 --> 1353.52]  That you're wearing right now.
[1353.70 --> 1354.18]  This one,
[1354.32 --> 1355.26]  this was Aaron's.
[1355.50 --> 1356.90]  So I stole it from him.
[1356.92 --> 1357.02]  Oh,
[1357.02 --> 1357.36]  okay.
[1357.64 --> 1357.88]  Yeah.
[1357.88 --> 1361.44]  This is not the one that DMS has been carrying around religiously.
[1361.46 --> 1361.48]  Yeah,
[1361.48 --> 1362.96]  because he has the like orange thing.
[1363.08 --> 1363.28]  Yeah.
[1363.40 --> 1363.60]  Yeah,
[1363.60 --> 1363.78]  yeah,
[1363.78 --> 1363.96]  yeah.
[1364.20 --> 1364.42]  Yeah.
[1365.76 --> 1366.20]  Um,
[1366.20 --> 1367.20]  if you want to,
[1367.50 --> 1368.44]  do we have a place?
[1368.56 --> 1371.62]  I think we do have a place for people to register their interest.
[1372.26 --> 1372.60]  Yeah.
[1372.92 --> 1373.36]  Um,
[1373.36 --> 1375.32]  is it just LG slash headphones?
[1375.54 --> 1375.82]  Yes.
[1376.62 --> 1376.90]  Yes,
[1376.90 --> 1377.24]  it is.
[1377.32 --> 1379.24]  So you go here and then,
[1379.32 --> 1379.86]  well,
[1379.98 --> 1382.42]  I wouldn't say almost here next year.
[1383.12 --> 1384.90]  They are almost here next year.
[1384.96 --> 1386.14]  It'll be a bit at some point.
[1386.18 --> 1387.00]  It's going to be a little while,
[1387.00 --> 1388.22]  but this is going to be crazy.
[1389.64 --> 1390.58]  They sound so good.
[1390.58 --> 1391.76]  Like,
[1391.92 --> 1393.24]  it's crazy.
[1393.78 --> 1394.38]  I'm excited.
[1394.70 --> 1394.94]  It's,
[1395.00 --> 1395.62]  it's crazy.
[1395.70 --> 1396.00]  I'm excited.
[1396.22 --> 1396.38]  Dude,
[1396.48 --> 1398.80]  everyone internally at our last all hands,
[1398.84 --> 1399.28]  I was like,
[1399.32 --> 1399.48]  yeah,
[1399.48 --> 1401.06]  we're going to like order a ton of these.
[1401.14 --> 1402.84]  We're banking extremely heavily on them.
[1402.88 --> 1403.10]  It's,
[1403.32 --> 1405.60]  we're like planning for cashflow so we can like,
[1405.96 --> 1407.08]  like order a ton of these.
[1407.08 --> 1407.74]  And people are like,
[1407.82 --> 1408.08]  uh-huh,
[1408.16 --> 1408.48]  uh-huh,
[1408.58 --> 1408.90]  uh-huh,
[1409.00 --> 1409.26]  uh-huh.
[1409.76 --> 1410.12]  And,
[1410.18 --> 1410.62]  um,
[1411.16 --> 1414.50]  every single person that I,
[1414.64 --> 1417.36]  that has actually gotten the opportunity to put them on.
[1417.40 --> 1417.86]  It was like,
[1417.88 --> 1418.10]  okay,
[1418.10 --> 1418.90]  I'm converted now.
[1418.90 --> 1419.94]  I get it.
[1420.26 --> 1420.46]  Yeah.
[1420.50 --> 1420.82]  I'm like,
[1420.92 --> 1421.26]  okay,
[1421.52 --> 1421.72]  cool.
[1422.02 --> 1422.84]  Even Yvonne,
[1423.02 --> 1428.12]  she's actually one of our biggest critics,
[1428.26 --> 1428.68]  I would say.
[1428.74 --> 1430.06]  And I think she does it just because.
[1430.60 --> 1431.18]  You need someone.
[1431.26 --> 1434.44]  You need someone to be willing to unflinchingly say,
[1434.56 --> 1434.70]  hey,
[1434.72 --> 1435.46]  it's not good enough,
[1435.48 --> 1435.68]  right?
[1435.94 --> 1436.10]  Yeah.
[1436.24 --> 1436.68]  Um,
[1436.92 --> 1438.30]  and when it comes to the products,
[1438.30 --> 1439.70]  like she will find a flaw,
[1440.22 --> 1440.66]  um,
[1440.66 --> 1441.18]  which is good.
[1441.38 --> 1442.10]  It's a good thing.
[1442.64 --> 1444.04]  But she was listening to them.
[1444.10 --> 1444.54]  She goes,
[1445.72 --> 1446.12]  man,
[1446.20 --> 1446.44]  I can,
[1446.62 --> 1446.84]  like,
[1447.04 --> 1448.88]  I can listen to any individual instrument,
[1448.90 --> 1450.62]  if I want to,
[1451.30 --> 1451.54]  like,
[1451.60 --> 1452.60]  if I focus on that,
[1452.96 --> 1453.46]  I could like,
[1453.52 --> 1454.66]  just listen to that.
[1454.80 --> 1455.20]  Like the,
[1455.20 --> 1456.68]  the clarity of these things is,
[1456.78 --> 1457.62]  it's crazy.
[1458.10 --> 1458.54]  And,
[1458.64 --> 1458.80]  uh,
[1458.80 --> 1459.82]  the other thing was like,
[1460.48 --> 1460.98]  she was like,
[1461.06 --> 1461.28]  oh,
[1461.38 --> 1463.38]  some of my music is pretty bad.
[1469.12 --> 1469.56]  Yeah.
[1469.56 --> 1469.92]  Yeah.
[1469.92 --> 1470.22]  Yeah.
[1470.22 --> 1470.72]  It's like,
[1470.72 --> 1471.26]  it's like,
[1471.26 --> 1471.28]  it's like,
[1471.28 --> 1474.50]  it's like putting on glasses and realizing that you're like,
[1474.86 --> 1476.64]  seven 68 P,
[1477.66 --> 1478.02]  you know,
[1478.12 --> 1478.60]  TN,
[1478.84 --> 1478.96]  I,
[1479.32 --> 1481.62]  TN display is not very clear.
[1482.28 --> 1482.72]  Um,
[1483.40 --> 1484.52]  she's got some gaming headset.
[1484.70 --> 1485.16]  It's decent.
[1485.26 --> 1485.94]  It's like Sennheiser.
[1486.08 --> 1486.46]  It's like,
[1486.64 --> 1486.86]  Oh,
[1486.92 --> 1487.78]  nice gaming headset.
[1487.98 --> 1488.24]  Yeah.
[1488.68 --> 1489.72]  I'm like way back in the day.
[1489.88 --> 1490.18]  Yeah.
[1490.56 --> 1491.50]  Pretty stoked though.
[1491.50 --> 1494.68]  Uh,
[1494.74 --> 1495.04]  yeah.
[1495.44 --> 1498.14]  S John Trombley says as a metal fan,
[1498.24 --> 1501.96]  nice headphones do make it painfully obvious how bad some mixes are.
[1502.92 --> 1503.40]  Yeah.
[1504.48 --> 1505.00]  Yeah.
[1505.72 --> 1508.10]  I remember when I went from like junk,
[1508.44 --> 1508.90]  like,
[1509.90 --> 1510.28]  you know,
[1510.94 --> 1513.24]  mid two thousands,
[1513.24 --> 1515.02]  early two thousands gaming headphones,
[1515.28 --> 1516.24]  like nice,
[1516.40 --> 1516.72]  terrible.
[1516.84 --> 1519.24]  Those like Triton crazy things.
[1519.92 --> 1520.70]  That's a name.
[1520.70 --> 1522.40]  I've not heard in a long time.
[1522.44 --> 1526.74]  They had some demo at PAX where if you like broke your headphones,
[1527.20 --> 1529.22]  they would give you Tritons or something.
[1529.32 --> 1529.44]  Right.
[1529.48 --> 1531.16]  So if you turned your headphones into garbage,
[1531.16 --> 1532.66]  they would exchange them for garbage.
[1533.44 --> 1533.70]  Yeah.
[1533.86 --> 1534.16]  Cool.
[1534.30 --> 1534.50]  Cool.
[1534.58 --> 1534.74]  Cool.
[1534.82 --> 1535.04]  Cool.
[1535.14 --> 1539.52]  So my whole friend group ran and grabbed like the worst things they could find
[1539.52 --> 1541.00]  like earbuds and stuff.
[1541.18 --> 1541.42]  Yeah.
[1541.58 --> 1543.82]  Terrible mid two thousands earbuds.
[1544.04 --> 1544.24]  Right.
[1544.30 --> 1544.58]  Okay.
[1544.58 --> 1545.32]  And we're just like,
[1545.42 --> 1546.00]  there you go.
[1546.16 --> 1546.78]  Give me Tritons,
[1546.94 --> 1547.24]  please.
[1547.38 --> 1549.40]  So we like all had the same Tritons.
[1549.40 --> 1551.26]  They're all horrible.
[1551.46 --> 1551.72]  Right.
[1551.80 --> 1552.08]  Yeah.
[1552.12 --> 1555.62]  So we went from like those to HD five nine fives.
[1555.82 --> 1559.00]  And I had the same experience where I was like getting my whole family to
[1559.00 --> 1559.70]  listen to the headphones.
[1559.80 --> 1562.76]  Cause like you can hear things and songs that you couldn't hear before.
[1563.10 --> 1563.96]  It's crazy.
[1564.96 --> 1566.56]  Baz L asks,
[1566.56 --> 1570.62]  are these games are these aimed for gaming or media or more of a balance of both?
[1571.52 --> 1577.38]  What they're aimed for is people who want a really,
[1577.60 --> 1579.10]  really high fidelity,
[1579.32 --> 1580.70]  open backed headphone.
[1581.38 --> 1583.36]  There will be a microphone,
[1583.70 --> 1585.24]  like a boom mic cable.
[1585.24 --> 1588.90]  So it'll have an integrated boom mic mic that plugs in right here.
[1589.00 --> 1590.06]  I didn't know that at all.
[1590.22 --> 1590.34]  Yeah.
[1590.34 --> 1590.72]  That's cool.
[1591.08 --> 1592.10]  So you will be,
[1592.26 --> 1595.42]  you'll absolutely optional adder or not sure yet.
[1595.54 --> 1595.82]  Okay.
[1595.90 --> 1597.26]  There's still a lot TBD.
[1597.38 --> 1598.56]  You're too far on the outside.
[1598.70 --> 1599.02]  I got you.
[1599.02 --> 1599.42]  Yeah.
[1599.42 --> 1603.42]  So you will absolutely be able to use these for gaming.
[1603.98 --> 1607.82]  But a lot of gamers do prefer a closed back design.
[1608.20 --> 1612.04]  Like these are highly transparent to the,
[1612.04 --> 1613.10]  the noise around me.
[1613.10 --> 1614.10]  And you know,
[1614.10 --> 1614.78]  if I was,
[1614.84 --> 1619.36]  if I was listening to something less appropriate than Luke or Dan talking to
[1619.36 --> 1620.50]  me on the WAN show right now,
[1620.52 --> 1622.82]  it would probably leak into my microphone a little bit,
[1622.82 --> 1624.80]  which would be awkward.
[1624.80 --> 1629.28]  Um,
[1629.84 --> 1630.66]  yeah,
[1630.72 --> 1633.88]  usually your headphones have to be pretty loud for it to come back through your
[1633.88 --> 1634.12]  mic.
[1634.24 --> 1635.26]  It can happen.
[1635.38 --> 1635.62]  Yeah.
[1636.00 --> 1636.38]  But like,
[1636.42 --> 1638.66]  I've been on open headphones for years and I,
[1638.74 --> 1640.12]  I don't really have that experience.
[1640.12 --> 1644.20]  And so I also have been on open headphones for years.
[1644.32 --> 1649.88]  I use HD six hundreds at my desk at home and it's not been a problem for me.
[1650.04 --> 1654.64]  I personally prefer open back headphones for gaming.
[1654.80 --> 1654.96]  Yeah.
[1655.08 --> 1659.70]  But I've got to be really careful about how I recommend these because that's
[1659.70 --> 1659.96]  totally,
[1660.08 --> 1662.18]  that's not everybody's preference.
[1662.30 --> 1662.72]  A hundred percent.
[1662.88 --> 1663.26]  Um,
[1663.38 --> 1664.16]  and it is,
[1664.42 --> 1665.76]  it is pretty easy.
[1666.00 --> 1666.68]  Like I've,
[1666.70 --> 1667.10]  I've been,
[1667.22 --> 1667.42]  you know,
[1667.42 --> 1672.36]  in our like computer room thing and Emma can like tell who I'm on discord with
[1672.36 --> 1673.48]  cause she can hear them.
[1674.20 --> 1674.64]  Um,
[1674.96 --> 1675.98]  so yeah.
[1676.12 --> 1676.32]  Yeah.
[1676.32 --> 1677.68]  As for whether they're,
[1677.78 --> 1680.08]  but as for whether they're for media or gaming,
[1680.20 --> 1682.96]  they're for anything that needs to sound good.
[1683.52 --> 1683.96]  Yeah.
[1683.96 --> 1684.58]  Like when,
[1684.68 --> 1685.78]  when someone tells you,
[1685.90 --> 1686.06]  Oh,
[1686.86 --> 1692.12]  these headphones are the gaming is tuned to gaming headphones.
[1692.82 --> 1693.56]  Like that.
[1693.66 --> 1695.70]  That's like actual bullshit.
[1695.86 --> 1696.70]  Usually BS.
[1696.86 --> 1697.28]  Um,
[1697.60 --> 1698.88]  because you know,
[1698.90 --> 1701.22]  if you want to go in and you want to,
[1701.30 --> 1701.54]  you know,
[1701.54 --> 1706.58]  play around with your EQ because there's particular sounds in a particular game
[1706.58 --> 1707.82]  that you want to emphasize,
[1707.82 --> 1708.70]  then,
[1708.80 --> 1711.02]  then you could do that.
[1711.08 --> 1712.10]  There's been any headphones.
[1712.20 --> 1715.10]  There's been headphones that will have like different mixes to,
[1715.18 --> 1718.44]  to try to pull out the footsteps and in different games.
[1718.44 --> 1720.88]  And you'll have a profile per game and all this kind of stuff.
[1721.02 --> 1721.18]  Sure.
[1721.54 --> 1723.96]  But all of that would be done in software.
[1724.14 --> 1724.98]  You don't want to,
[1725.16 --> 1727.20]  you don't want to make bad hardware.
[1727.20 --> 1733.72]  That's improperly balanced so that someone can emphasize like a sound in one game.
[1733.72 --> 1734.72]  That's crazy.
[1735.44 --> 1735.56]  Like,
[1735.66 --> 1735.84]  no,
[1735.92 --> 1736.96]  you do that in software.
[1737.26 --> 1740.02]  You wear proper headphones and then you can play around with your EQ.
[1740.86 --> 1741.26]  Um,
[1741.72 --> 1744.54]  not ready to give a price range yet.
[1744.86 --> 1746.78]  People also asked if it would come with software.
[1746.88 --> 1748.00]  I think that's unnecessary.
[1748.48 --> 1749.18]  You can just use.
[1749.44 --> 1749.66]  Yeah.
[1750.10 --> 1750.30]  Yeah.
[1750.34 --> 1751.24]  You don't need that.
[1751.36 --> 1751.58]  Yeah.
[1751.84 --> 1753.10]  Like maybe you do need that,
[1753.12 --> 1754.12]  but you don't need us to make that.
[1754.22 --> 1754.34]  Yeah,
[1754.36 --> 1754.74]  exactly.
[1755.04 --> 1757.02]  You can get some other thing.
[1757.16 --> 1757.32]  Uh,
[1757.32 --> 1758.28]  radon 428 asks,
[1758.38 --> 1758.94]  dumb question.
[1759.00 --> 1761.56]  If they're repairable and modular enough,
[1761.56 --> 1763.30]  can they be converted to closed back?
[1763.48 --> 1763.92]  Also Bluetooth.
[1764.72 --> 1765.28]  I mean,
[1765.28 --> 1768.02]  nothing would prevent someone from doing a crazy thing,
[1768.08 --> 1770.22]  but they wouldn't be tuned anymore.
[1770.22 --> 1770.60]  They're not tuned for that.
[1770.72 --> 1770.86]  Yeah.
[1770.90 --> 1771.90]  They're not made for that.
[1771.96 --> 1772.64]  And what I've,
[1772.72 --> 1773.70]  what I've really learned,
[1773.80 --> 1777.42]  because in early conversations with DMS and Aaron,
[1777.54 --> 1778.22]  who are the,
[1778.22 --> 1778.56]  the,
[1778.56 --> 1781.54]  the two that are really like leading the charge on this product.
[1782.06 --> 1782.54]  Um,
[1783.18 --> 1784.46]  I just assumed,
[1784.56 --> 1784.80]  like,
[1784.82 --> 1785.18]  I was like,
[1785.22 --> 1785.80]  okay guys,
[1786.32 --> 1788.64]  we're going to like do what we do.
[1788.74 --> 1790.20]  We're going to make a better product.
[1790.34 --> 1793.50]  We're going to use the margin that we have by going direct to consumer,
[1793.50 --> 1794.12]  uh,
[1794.12 --> 1796.88]  rather than having to deal with like the retailers cut.
[1796.96 --> 1799.24]  That is the reason that everything is cheap garbage.
[1799.24 --> 1802.74]  As far as I can tell is so that everyone at every stage of,
[1802.74 --> 1803.20]  you know,
[1803.26 --> 1807.26]  warehousing and distribution and retail can take their pound of flesh before you
[1807.26 --> 1808.40]  actually get to buy the thing.
[1808.40 --> 1809.30]  Um,
[1809.62 --> 1811.66]  so we're going to do what we do and we're just going to,
[1811.74 --> 1814.78]  we're going to put like the best drivers in it and we're going to put,
[1814.86 --> 1817.22]  we're going to make it out of the best materials and we're going to do this and
[1817.22 --> 1817.84]  we're going to do that.
[1818.32 --> 1820.78]  And they kind of came back to me and they were like,
[1821.60 --> 1821.84]  um,
[1821.92 --> 1822.92]  actually Linus,
[1823.04 --> 1824.82]  that's not really how it works.
[1824.98 --> 1825.62]  And I go,
[1825.74 --> 1825.88]  well,
[1825.90 --> 1826.36]  what do you mean?
[1826.40 --> 1827.26]  That's not how it works.
[1827.26 --> 1829.10]  Like a better driver should give a better sound.
[1829.10 --> 1829.48]  And they're like,
[1829.50 --> 1829.62]  yeah,
[1829.62 --> 1830.28]  to a degree,
[1830.28 --> 1832.34]  but how it actually,
[1832.44 --> 1835.76]  and how it actually works is that the materials are not that expensive.
[1835.76 --> 1840.28]  Like it's made out of like a high quality injection molded plastic because it
[1840.28 --> 1841.72]  turns out Apple taught the world.
[1841.82 --> 1845.12]  You don't actually want metal headphones cause they're way too heavy.
[1845.60 --> 1846.08]  Um,
[1846.16 --> 1846.62]  and then,
[1846.62 --> 1847.74]  and like metal and stuff.
[1847.78 --> 1849.52]  And that doesn't actually cost that much.
[1849.52 --> 1851.00]  And the drivers too,
[1851.12 --> 1855.68]  it turns out the actual like per driver cost is not that crazy.
[1855.68 --> 1856.20]  Um,
[1856.50 --> 1859.16]  but it all comes down to the R and D and the tuning.
[1859.38 --> 1864.50]  And that's why these have taken so long and would have taken much longer if we
[1864.50 --> 1865.44]  hadn't had the expertise.
[1865.44 --> 1869.24]  of DMS to come in and do that tuning for us.
[1869.30 --> 1873.22]  So what you're paying for when you buy a product like this is really the
[1873.22 --> 1873.66]  science.
[1874.28 --> 1874.48]  You're,
[1874.48 --> 1875.28]  you're not actually,
[1875.28 --> 1876.90]  you're not paying for plastic and metal.
[1877.08 --> 1880.26]  So if you were to take a product like this and you were to go put like a
[1880.26 --> 1880.96]  closed back,
[1881.08 --> 1881.44]  you know,
[1881.54 --> 1882.46]  you're going to throw it off.
[1882.58 --> 1882.74]  You're,
[1882.74 --> 1885.48]  you're basically destroying your own investment.
[1885.48 --> 1887.72]  So I'm not going to tell you you're not allowed to do it,
[1887.72 --> 1889.34]  but I'll tell you that,
[1889.34 --> 1889.94]  uh,
[1890.02 --> 1891.66]  please do pretty,
[1891.78 --> 1894.24]  pretty please don't wreck it.
[1894.36 --> 1894.80]  Yeah.
[1894.80 --> 1896.32]  You will make DMS cry.
[1897.32 --> 1898.66]  Please don't do that.
[1898.66 --> 1900.84]  Um,
[1901.90 --> 1902.54]  all right.
[1902.96 --> 1903.42]  Anywho,
[1903.54 --> 1907.92]  Mecha Tortoise asks titanium version for people with money,
[1908.00 --> 1908.40]  not me.
[1909.02 --> 1909.50]  Uh,
[1910.22 --> 1911.46]  I doubt it.
[1911.72 --> 1912.94]  So I've,
[1912.98 --> 1913.34]  I've,
[1913.34 --> 1914.70]  I've asked a ton of questions.
[1915.06 --> 1916.30]  Can we change this?
[1916.38 --> 1917.32]  Can we tune that?
[1917.40 --> 1918.62]  Can we alter the material here?
[1918.68 --> 1919.20]  Can we do this?
[1919.24 --> 1919.80]  Can we do that?
[1919.80 --> 1922.40]  And pretty much everything comes back to me with,
[1922.40 --> 1925.06]  that will change the acoustic profile.
[1925.18 --> 1925.94]  We're not doing that.
[1926.02 --> 1926.36]  And I go,
[1926.46 --> 1926.70]  okay.
[1927.34 --> 1927.76]  And you know,
[1927.78 --> 1929.96]  what's really funny is it turns out,
[1929.96 --> 1930.50]  um,
[1930.56 --> 1932.62]  so DMS did his project Omega.
[1932.80 --> 1934.46]  So that's his experience making headphones.
[1934.52 --> 1935.42]  It was very hand built,
[1935.50 --> 1936.88]  literally like very hand built,
[1936.88 --> 1940.44]  but he has experience with like the tuning side of it.
[1940.96 --> 1941.36]  Um,
[1941.70 --> 1942.16]  and,
[1942.40 --> 1942.66]  but he,
[1942.76 --> 1944.40]  but he doesn't have experience with mass production.
[1945.20 --> 1945.72]  Aaron does.
[1946.04 --> 1946.48]  He's,
[1946.56 --> 1950.62]  he's got a long history of like doing mass production work.
[1950.62 --> 1951.10]  And,
[1951.16 --> 1951.42]  um,
[1952.08 --> 1953.84]  one of the first things that I said to him,
[1954.00 --> 1955.74]  hopefully he doesn't mind me telling this story,
[1955.84 --> 1957.10]  Aaron apologies in advance.
[1957.10 --> 1958.48]  If you mind me telling this story,
[1958.48 --> 1960.42]  but one of the first things I said to him was,
[1960.50 --> 1960.64]  Hey,
[1961.16 --> 1961.56]  um,
[1961.86 --> 1962.22]  yeah,
[1962.22 --> 1965.10]  most of the headphones you've ever made kind of suck.
[1965.34 --> 1966.94]  So why should I hire you?
[1967.60 --> 1968.42]  And he goes,
[1968.48 --> 1968.76]  well,
[1968.92 --> 1971.02]  I'm so glad you asked because,
[1971.02 --> 1972.10]  um,
[1972.10 --> 1975.42]  the reason that I want to work here is so that I'll,
[1975.48 --> 1979.36]  I'll have the leeway and I'll have the flexibility to actually build
[1979.36 --> 1982.82]  something that I want to build that I could be proud of.
[1982.90 --> 1983.50]  And I go,
[1983.56 --> 1984.64]  that's a really good answer.
[1985.18 --> 1985.66]  Um,
[1985.66 --> 1988.36]  and it's so funny how much of,
[1988.88 --> 1993.94]  of the leadership that results in good quality products like our
[1993.94 --> 1994.38]  screwdriver,
[1994.58 --> 1995.72]  like our true spec cable,
[1995.72 --> 1996.66]  um,
[1996.86 --> 2000.84]  comes from just shutting up and getting out of the way of people who know
[2000.84 --> 2001.76]  what they're doing.
[2002.34 --> 2007.82]  Cause like he was explaining to me like what ruined previous products or
[2007.82 --> 2010.72]  what resulted in compromises that he wasn't happy with.
[2010.72 --> 2016.14]  And it was almost always someone non-technical,
[2016.78 --> 2017.16]  whether,
[2017.38 --> 2017.68]  you know,
[2017.72 --> 2020.80]  a finance person or a design person or,
[2020.96 --> 2021.10]  you know,
[2021.12 --> 2021.48]  someone,
[2021.62 --> 2025.62]  someone who really is more focused on their area of expertise,
[2025.74 --> 2025.86]  right?
[2025.90 --> 2027.86]  Cause when you've got a hammer,
[2027.96 --> 2029.06]  everything looks like a nail,
[2029.12 --> 2029.36]  right?
[2029.70 --> 2030.54]  So if I'm,
[2030.60 --> 2030.86]  you know,
[2030.90 --> 2032.62]  a vice president of,
[2032.74 --> 2035.38]  of design language or whatever,
[2035.38 --> 2035.76]  right?
[2036.26 --> 2038.16]  I want to come in and I want to,
[2038.24 --> 2041.56]  I want to put my thingies on every product to make sure that,
[2041.68 --> 2044.78]  and sometimes that's really valid because you have to have like a cohesive
[2044.78 --> 2046.32]  look to your,
[2046.48 --> 2047.92]  to your product portfolio or,
[2048.04 --> 2048.16]  you know,
[2048.26 --> 2048.68]  whatever.
[2049.30 --> 2054.90]  But could you just not do it in a way that impacts the performance of the
[2054.90 --> 2055.24]  product?
[2055.42 --> 2055.68]  You know,
[2056.18 --> 2056.48]  we,
[2056.48 --> 2058.22]  we build something that sounds really good.
[2058.28 --> 2060.26]  Can you not screw it up?
[2060.26 --> 2061.22]  Um,
[2062.14 --> 2062.56]  so yeah,
[2062.62 --> 2063.20]  I'm super,
[2063.48 --> 2065.18]  super proud of the work the team's doing on it,
[2065.20 --> 2066.52]  which is kind of why we've come out of stealth.
[2066.64 --> 2067.08]  Like I'm,
[2067.16 --> 2068.60]  I'm at the point now where I'm just,
[2068.84 --> 2070.52]  I'm going to be promoting these in like every video.
[2070.74 --> 2071.42]  Just wearing them all the time.
[2071.64 --> 2071.80]  Cause,
[2072.48 --> 2074.74]  ah,
[2074.86 --> 2075.72]  I'm going to say it.
[2076.18 --> 2081.28]  I was really close to calling these like,
[2081.40 --> 2081.90]  like the,
[2081.90 --> 2082.16]  the,
[2082.16 --> 2082.40]  the,
[2082.40 --> 2083.78]  the product name of it,
[2083.98 --> 2088.52]  the CK something like the CK01 open or something like that.
[2088.52 --> 2089.52]  Um,
[2090.04 --> 2092.12]  because I think they're an absolute category killer.
[2092.66 --> 2093.06]  Oh,
[2093.70 --> 2094.62]  they talked me down.
[2094.72 --> 2095.34]  They talked me down.
[2095.40 --> 2095.74]  They were like,
[2095.78 --> 2096.16]  look,
[2096.20 --> 2097.08]  we want to be confident.
[2097.20 --> 2098.08]  We don't want to be arrogant.
[2098.08 --> 2098.46]  I'm like,
[2098.48 --> 2098.74]  okay,
[2098.80 --> 2099.04]  okay.
[2099.18 --> 2099.48]  You know what?
[2099.60 --> 2100.68]  You're right.
[2100.76 --> 2101.36]  You're yeah.
[2101.88 --> 2102.16]  See,
[2102.40 --> 2103.58]  final most to fight.
[2104.10 --> 2104.52]  You know,
[2104.84 --> 2108.94]  you paint yourself into a bit of a corner with branding like that.
[2109.26 --> 2109.54]  Yeah.
[2109.56 --> 2110.00]  How about,
[2110.10 --> 2114.32]  how about a third final most final most underscore version three underscore final
[2114.32 --> 2115.00]  underscore final.
[2115.80 --> 2116.28]  Um,
[2116.46 --> 2117.30]  I found them by the way.
[2119.52 --> 2119.92]  Wow.
[2120.66 --> 2122.38]  Those were expensive back in the day.
[2122.48 --> 2123.62]  You got those for free.
[2123.80 --> 2124.80]  I'm pretty sure it was free.
[2124.96 --> 2125.18]  I mean,
[2125.20 --> 2125.86]  they were crap,
[2125.96 --> 2126.78]  but they were expensive.
[2127.00 --> 2128.36]  It was a crazy deal.
[2128.44 --> 2130.82]  I remember like everyone at PAX that had head.
[2130.94 --> 2136.58]  I remember people running out to buy cheap headphones at nearby stores to bring them in to
[2136.58 --> 2137.96]  can them in for these.
[2138.10 --> 2139.48]  I remember that being a thing.
[2139.76 --> 2140.88]  That's crazy.
[2141.16 --> 2141.42]  Yeah.
[2141.42 --> 2145.84]  Crystal says,
[2145.96 --> 2147.16]  just call them the headphones.
[2147.70 --> 2148.12]  No.
[2149.32 --> 2150.70]  Are we saying the name?
[2151.26 --> 2151.74]  Uh,
[2152.24 --> 2153.72]  have we announced it?
[2155.06 --> 2156.30]  I don't remember.
[2156.48 --> 2159.78]  I know it's in that script that you're getting written.
[2159.78 --> 2160.18]  Um,
[2160.18 --> 2164.60]  you did last show.
[2164.70 --> 2165.80]  Can you say what it was?
[2166.46 --> 2166.94]  Um,
[2168.18 --> 2168.38]  yeah,
[2168.46 --> 2168.96]  prove it.
[2169.20 --> 2169.64]  Yeah.
[2169.94 --> 2170.62]  Cause if you,
[2170.72 --> 2170.86]  if you,
[2170.92 --> 2171.10]  I mean,
[2171.12 --> 2172.24]  if chat knows what it is,
[2172.24 --> 2173.38]  then we're good.
[2174.78 --> 2175.22]  Um,
[2175.36 --> 2176.18]  true spec something.
[2176.36 --> 2176.82]  That's not,
[2177.02 --> 2177.70]  that's not enough.
[2179.82 --> 2180.30]  Uh,
[2180.30 --> 2180.94]  hold on.
[2181.10 --> 2181.88]  Two cans.
[2182.72 --> 2183.44]  Two cans.
[2184.60 --> 2185.04]  Okay.
[2185.06 --> 2185.82]  That's pretty funny.
[2187.00 --> 2187.44]  Uh,
[2187.60 --> 2188.12]  hold on.
[2188.76 --> 2189.24]  Uh,
[2189.28 --> 2189.46]  okay.
[2189.68 --> 2190.12]  P58.
[2190.24 --> 2190.42]  Yeah,
[2190.46 --> 2190.86]  that's right.
[2191.00 --> 2191.16]  Yeah.
[2191.16 --> 2192.54]  It's true spec P58 open.
[2193.12 --> 2194.24]  So chat got it.
[2194.64 --> 2195.24]  All right.
[2195.34 --> 2195.74]  Let's,
[2195.82 --> 2196.26]  uh,
[2196.40 --> 2197.80]  let's spec P58 open.
[2198.70 --> 2199.14]  Nice.
[2199.66 --> 2199.86]  Well,
[2199.88 --> 2201.20]  you never know what the future holds.
[2202.54 --> 2203.34]  Underscore final.
[2203.52 --> 2204.36]  We don't want to,
[2204.52 --> 2206.12]  we don't want to paint ourselves.
[2206.18 --> 2206.78]  Into a Corner.
[2206.90 --> 2207.48]  You know what I'm saying?
[2207.80 --> 2208.02]  Yeah.
[2208.22 --> 2208.52]  Yeah.
[2209.60 --> 2210.84]  Why not P68?
[2210.98 --> 2212.24]  P58 is a reference.
[2212.66 --> 2212.88]  Yeah.
[2214.44 --> 2214.84]  Yeah.
[2217.18 --> 2217.62]  Okay.
[2221.62 --> 2223.80]  It's named after my relationship with,
[2224.16 --> 2224.48]  you know,
[2224.52 --> 2225.70]  the headphone category.
[2226.66 --> 2227.74]  Keeping my options,
[2228.00 --> 2228.28]  you know.
[2228.88 --> 2229.10]  Oh,
[2229.10 --> 2229.36]  wow.
[2229.48 --> 2229.64]  Yeah.
[2230.38 --> 2232.40]  Just like Jensen's Wang.
[2232.72 --> 2232.96]  Uh,
[2233.06 --> 2236.00]  Nvidia reportedly pauses AI chip shipments to China,
[2236.00 --> 2241.04]  but Jensen Huang's Wang goes global as CEO admits to more foreign affairs.
[2241.52 --> 2244.90]  Nvidia has reportedly suspended shipments of several AI chips to China,
[2245.22 --> 2249.48]  including products that technically comply with U.S. export restrictions.
[2250.00 --> 2255.40]  The decision marks a reversal of CEO Jensen Huang's strategy of maintaining access to the Chinese market.
[2255.40 --> 2256.52]  Of course,
[2256.52 --> 2267.58]  this move comes amid mounting scrutiny over allegations that Nvidia chips were illegally diverted to China and also happens while Nvidia's stock market is...
[2267.58 --> 2267.60]  Oh,
[2267.64 --> 2268.84]  they've gone up the last couple of days.
[2269.16 --> 2269.44]  Really?
[2269.44 --> 2269.86]  Uh,
[2269.86 --> 2270.62]  they haven't like,
[2270.88 --> 2271.80]  like fully recovered.
[2271.80 --> 2272.20]  Cause it was,
[2272.32 --> 2273.50]  it was back to like,
[2274.22 --> 2275.98]  well over a year ago last time I checked.
[2276.12 --> 2276.34]  Oh,
[2276.36 --> 2276.86]  it still is.
[2277.24 --> 2277.56]  Yeah.
[2277.58 --> 2277.86]  Okay.
[2278.52 --> 2279.12]  I'm just saying.
[2279.22 --> 2280.00]  It has been going up though.
[2280.00 --> 2280.28]  You're right.
[2280.28 --> 2280.68]  I'm just saying they're,
[2280.72 --> 2280.90]  they're,
[2280.98 --> 2282.26]  they're back over the last like,
[2282.26 --> 2282.48]  sure.
[2282.56 --> 2283.48]  couple of days here.
[2283.70 --> 2284.04]  Go to,
[2284.28 --> 2284.82]  go to,
[2284.94 --> 2286.80]  I mean,
[2286.80 --> 2287.26]  there's still,
[2287.38 --> 2287.66]  you know,
[2287.74 --> 2289.06]  you look at the six month view,
[2289.08 --> 2290.18]  like we're still not,
[2290.20 --> 2290.56]  you know,
[2290.56 --> 2291.08]  so back,
[2291.18 --> 2291.38]  but.
[2291.72 --> 2292.04]  Yeah.
[2292.04 --> 2292.68]  Yeah.
[2293.50 --> 2293.90]  Yeah.
[2294.06 --> 2294.24]  Yeah.
[2294.24 --> 2298.32]  Back to like the peaks of 2024.
[2299.24 --> 2299.64]  Yeah.
[2300.36 --> 2300.72]  Yeah.
[2302.48 --> 2302.92]  Okay.
[2302.92 --> 2304.38]  I need to get back to the thing.
[2304.38 --> 2304.76]  Uh,
[2304.76 --> 2305.40]  speaking of scrutiny,
[2305.56 --> 2306.60]  Jensen has faced a bunch,
[2306.90 --> 2307.28]  uh,
[2307.28 --> 2309.82]  as a result of his affair with Alice Wong,
[2309.98 --> 2314.46]  who has faced allegations from U S officials of links to Chinese intelligence.
[2314.78 --> 2317.08]  Now in a classified congressional hearing,
[2317.42 --> 2321.92]  Jensen reportedly acknowledged additional sexual encounters with foreign nationals.
[2322.04 --> 2324.08]  Including a woman in Taiwan,
[2324.50 --> 2324.90]  surprise,
[2325.04 --> 2325.30]  surprise.
[2325.60 --> 2327.54]  And at least one other woman.
[2328.28 --> 2332.22]  The soap opera is entangled with questions about foreign intelligence,
[2332.60 --> 2333.68]  sensitive business connections,
[2333.68 --> 2336.68]  and the international movement of technology.
[2337.62 --> 2341.88]  Just wait until the American government finds out about all the other CEOs.
[2342.34 --> 2343.44]  That'll be a fun time.
[2343.44 --> 2344.00]  Yeah.
[2344.20 --> 2346.52]  So our discussion question here is,
[2346.88 --> 2347.38]  um,
[2348.68 --> 2351.72]  can we just take for granted that the leaders of,
[2352.04 --> 2359.50]  like huge companies with billions of dollars and who are constantly traveling and not at home are probably
[2359.50 --> 2360.94]  whanging it?
[2361.28 --> 2362.76]  Like you think Bezos wasn't banging?
[2365.06 --> 2366.00]  There's no way.
[2366.00 --> 2367.82]  I feel like,
[2368.70 --> 2368.90]  well,
[2369.04 --> 2369.60]  I mean,
[2369.70 --> 2369.88]  wait,
[2369.96 --> 2370.22]  didn't he,
[2370.28 --> 2370.38]  no,
[2370.46 --> 2371.10]  didn't he cheat?
[2371.36 --> 2373.32]  Isn't that why they got divorced?
[2374.22 --> 2374.44]  Yeah.
[2374.48 --> 2376.50]  Now he's like with a helicopter pilot lady.
[2376.88 --> 2377.12]  Yeah.
[2377.40 --> 2377.68]  I thought,
[2377.68 --> 2377.86]  like,
[2377.90 --> 2379.34]  I thought he's established already.
[2379.48 --> 2380.28]  Probably others.
[2380.28 --> 2382.16]  I'm just going to go out there and say it.
[2383.62 --> 2384.58]  As far as I can tell,
[2384.66 --> 2385.42]  Zuckerberg doesn't.
[2390.28 --> 2390.76]  Yeah.
[2391.66 --> 2392.10]  Yeah.
[2392.10 --> 2395.04]  He seems like awkward and lizard enough that maybe not.
[2395.12 --> 2395.30]  Maybe.
[2395.46 --> 2396.98]  I actually think he's not.
[2400.16 --> 2400.60]  Yeah.
[2400.60 --> 2401.34]  You can't.
[2401.42 --> 2402.28]  With that time,
[2402.34 --> 2403.64]  he's in his egg laying room.
[2404.52 --> 2405.06]  This would be,
[2405.14 --> 2406.14]  this would be a fun,
[2406.30 --> 2406.96]  this would be,
[2407.08 --> 2408.82]  this would be like a fun mini game.
[2409.30 --> 2409.56]  Like,
[2409.74 --> 2411.72]  did that CEO fuck,
[2411.80 --> 2412.08]  you know?
[2412.36 --> 2412.64]  Yeah.
[2412.80 --> 2413.14]  Like,
[2413.18 --> 2413.80]  like the,
[2413.80 --> 2414.98]  like the Silicon Valley,
[2415.08 --> 2415.52]  like this,
[2415.62 --> 2416.46]  this guy fucks,
[2416.50 --> 2416.68]  you know?
[2417.16 --> 2417.40]  Yeah.
[2417.52 --> 2418.64]  The Zuck don't fuck.
[2421.46 --> 2421.86]  Um,
[2422.26 --> 2423.42]  you know,
[2423.54 --> 2424.26]  maybe we should,
[2424.74 --> 2426.02]  I don't want to,
[2426.06 --> 2427.86]  I don't want to get derailed on this for too long.
[2427.94 --> 2428.40]  New segment.
[2428.40 --> 2430.52]  We could let chat vote.
[2431.04 --> 2431.32]  We'll just.
[2433.64 --> 2434.68]  Cause even with,
[2434.76 --> 2438.58]  even with the ones with tons of kids like Elon with like all the different women,
[2438.58 --> 2439.38]  uh,
[2439.40 --> 2439.64]  you know,
[2439.72 --> 2442.40]  allegedly some of them were artificial insemination,
[2442.40 --> 2443.48]  but then,
[2443.58 --> 2443.86]  uh,
[2443.86 --> 2446.40]  but then he was in court with one of his baby mamas.
[2446.50 --> 2448.28]  I think it was either this week or last week.
[2448.60 --> 2451.38]  And she said that they did do the deed.
[2451.56 --> 2452.86]  So maybe,
[2453.04 --> 2453.28]  so,
[2453.28 --> 2454.26]  you know,
[2454.26 --> 2455.70]  whatever allegations of,
[2455.70 --> 2457.66]  of that maybe are not true,
[2457.78 --> 2459.20]  but we don't know what went on the timeline.
[2459.34 --> 2461.32]  I also just so,
[2461.64 --> 2463.28]  I don't like to think about that.
[2463.64 --> 2465.60]  It's just not interesting.
[2465.74 --> 2466.10]  I don't know,
[2466.16 --> 2466.30]  man.
[2466.36 --> 2466.78]  The whole,
[2466.90 --> 2467.72]  the whole,
[2467.72 --> 2474.12]  the whole like famous people gossip thing has been so ruined for me.
[2474.76 --> 2476.02]  Was it ever not?
[2476.26 --> 2476.50]  Well,
[2476.58 --> 2477.74]  sometimes it was like funny,
[2478.10 --> 2478.36]  right?
[2478.76 --> 2480.20]  But like at this point,
[2480.20 --> 2480.78]  it's just like,
[2480.84 --> 2481.00]  I've,
[2481.00 --> 2483.66]  I've seen how much of it is made up because like,
[2483.70 --> 2487.52]  I have my life that I lived and I know what did or didn't happen.
[2487.64 --> 2487.90]  Sure.
[2487.90 --> 2490.98]  And I read about what apparently happened and I'm like,
[2491.04 --> 2491.18]  Oh,
[2491.18 --> 2491.66]  okay.
[2491.78 --> 2492.44]  So we're just,
[2492.44 --> 2495.44]  so we're just completely making things up at this point.
[2495.68 --> 2496.12]  Okay,
[2496.16 --> 2496.46]  cool.
[2496.82 --> 2497.04]  Yeah.
[2497.38 --> 2497.82]  Um,
[2498.18 --> 2498.84]  so I,
[2498.98 --> 2499.20]  yeah,
[2499.20 --> 2500.60]  anyway,
[2500.74 --> 2501.04]  Zuck.
[2502.44 --> 2502.88]  Yeah.
[2502.88 --> 2503.18]  I,
[2503.30 --> 2503.60]  I,
[2503.60 --> 2503.92]  I,
[2503.92 --> 2505.32]  I believe he's just doesn't,
[2505.46 --> 2505.74]  I'm,
[2505.80 --> 2507.44]  I'm surprised that he has kids at all.
[2507.44 --> 2509.04]  I would believe that he doesn't mess around.
[2509.48 --> 2510.42]  I would believe that.
[2510.42 --> 2512.28]  but then remember,
[2512.40 --> 2512.56]  okay,
[2512.62 --> 2513.48]  hold on.
[2513.56 --> 2513.72]  Hold on.
[2513.72 --> 2513.76]  Hold on.
[2513.82 --> 2515.96]  Because he could be like a crazy,
[2516.06 --> 2517.30]  awkward lizard weirdo,
[2517.30 --> 2519.20]  but then like his assistant,
[2519.98 --> 2520.20]  you know,
[2520.24 --> 2523.10]  if they're like a proactive assistant could just,
[2523.22 --> 2523.42]  you know,
[2523.46 --> 2526.02]  enable without him having to have any Riz whatsoever.
[2526.40 --> 2526.74]  Oh no,
[2526.84 --> 2527.48]  he wouldn't have,
[2527.58 --> 2528.82]  I'm not saying he needs Riz.
[2529.02 --> 2529.36]  Oh,
[2529.44 --> 2529.86]  I see.
[2529.92 --> 2533.14]  He is in a category where Riz is extremely not required.
[2533.60 --> 2535.14]  No one cares about that anymore.
[2535.62 --> 2535.88]  Really?
[2536.24 --> 2536.50]  No.
[2536.62 --> 2537.34]  What does that mean?
[2537.82 --> 2538.12]  What do you mean?
[2538.12 --> 2539.84]  What does nobody cares about Riz mean?
[2539.84 --> 2540.62]  Infinite money.
[2540.90 --> 2541.12]  Oh,
[2541.18 --> 2541.48]  I see.
[2541.62 --> 2543.22]  It is completely irrelevant.
[2543.64 --> 2543.86]  Right.
[2543.96 --> 2544.84]  It does not matter.
[2546.16 --> 2546.82]  There are,
[2546.92 --> 2547.82]  there are a category of people.
[2547.82 --> 2548.90]  So you think he's principled?
[2549.12 --> 2549.50]  There are,
[2549.58 --> 2549.80]  uh,
[2549.88 --> 2550.28]  no.
[2550.50 --> 2550.74]  Oh,
[2550.98 --> 2551.24]  okay.
[2551.28 --> 2551.40]  Well,
[2551.44 --> 2551.88]  what is it?
[2552.02 --> 2553.38]  I just think he's just not doing it.
[2553.38 --> 2554.74]  You just think he's more of like a plant.
[2555.70 --> 2556.14]  Uh,
[2556.22 --> 2556.48]  yeah,
[2556.58 --> 2556.98]  kind of.
[2557.22 --> 2557.52]  Right.
[2557.80 --> 2560.14]  Just maybe he asexually reproduced.
[2560.14 --> 2562.60]  I think he is like,
[2562.64 --> 2564.06]  I think this is part of the reason he's,
[2564.08 --> 2565.00]  he's a little bit different.
[2565.14 --> 2567.86]  I think this is part of the reason why he still retains control of Facebook.
[2568.28 --> 2568.52]  Hmm.
[2568.52 --> 2573.52]  And I think he's genuinely more interested in just like driving the company.
[2573.62 --> 2574.60]  I'm not a Zuck shill.
[2574.70 --> 2576.58]  You are misunderstanding what I'm saying.
[2576.88 --> 2577.04]  No,
[2577.10 --> 2578.28]  I think they're just trolling you.
[2578.40 --> 2578.52]  I don't,
[2578.66 --> 2582.64]  I don't think anyone in float plane chat thinks you're a Zuck shill.
[2582.76 --> 2583.00]  Yeah.
[2583.42 --> 2583.90]  Um,
[2583.94 --> 2584.14]  I,
[2584.22 --> 2584.40]  I,
[2584.40 --> 2588.54]  I think he's like genuinely obsessed enough with things like,
[2588.54 --> 2589.16]  uh,
[2589.16 --> 2590.00]  the metaverse.
[2590.16 --> 2590.52]  Sure.
[2590.66 --> 2591.14]  VR.
[2591.98 --> 2592.42]  Whatever.
[2592.42 --> 2592.90]  Right.
[2593.10 --> 2593.56]  I don't think,
[2593.56 --> 2597.40]  I don't think there's much that's like more in cell than the metaverse,
[2597.48 --> 2598.00]  quite frankly.
[2598.28 --> 2598.46]  So,
[2598.60 --> 2599.60]  and I think he's going to,
[2599.72 --> 2602.08]  whatever the new tech thing to chase is,
[2602.12 --> 2603.96]  I think he just kind of wants to do that.
[2604.02 --> 2605.64]  So you think he's more likely.
[2605.92 --> 2607.94]  He's more of a company man than any of the other ones.
[2608.08 --> 2608.30]  Oh,
[2608.40 --> 2608.76]  okay.
[2608.76 --> 2609.56]  I could see that.
[2609.72 --> 2610.34]  I could see that.
[2610.34 --> 2612.80]  I think his life's work is that.
[2612.86 --> 2614.42]  I think it will be that the whole way down.
[2614.56 --> 2615.44]  You see Bezos,
[2615.62 --> 2617.64]  like once he kind of really made it,
[2617.68 --> 2619.18]  he started getting a little distracted.
[2619.66 --> 2620.90]  He got into the rockets.
[2621.18 --> 2622.56]  He got into the helicopter lady.
[2622.78 --> 2624.60]  He started doing those rockets.
[2624.76 --> 2626.14]  There was the shape of them rockets.
[2626.42 --> 2626.82]  There's,
[2626.82 --> 2627.66]  there's all that kind of stuff.
[2627.72 --> 2628.22]  You see,
[2628.56 --> 2631.54]  Musk has always been all over the place,
[2631.54 --> 2633.46]  but Zuckerberg has always,
[2634.26 --> 2634.46]  Oh,
[2634.46 --> 2635.46]  there's this metaverse thing.
[2635.52 --> 2637.06]  We're going to do everything for it.
[2637.12 --> 2637.22]  Oh,
[2637.22 --> 2638.24]  there's this VR thing.
[2638.30 --> 2639.52]  We're going to do everything for it.
[2639.56 --> 2639.66]  Oh,
[2639.66 --> 2640.44]  there's this AI thing.
[2640.50 --> 2641.74]  We're going to do everything for it.
[2641.82 --> 2644.98]  And he's been like full dive fully in the whole time.
[2646.86 --> 2647.36]  Hold on.
[2647.42 --> 2647.88]  There was a,
[2647.94 --> 2648.98]  there was a funny one here.
[2649.08 --> 2650.12]  Jiu-jitsu and MMA and stuff.
[2650.22 --> 2651.78]  I think all of that is PR.
[2652.54 --> 2653.24]  Also Beltran.
[2653.30 --> 2653.50]  I mean,
[2653.50 --> 2654.20]  he was in good shape.
[2654.24 --> 2655.50]  He was clearly actually doing it.
[2655.60 --> 2656.18]  I believe it.
[2656.78 --> 2657.98]  Also Beltran here.
[2658.24 --> 2659.12]  It all happened at once.
[2659.12 --> 2659.42]  If you,
[2659.50 --> 2660.14]  if you look back,
[2660.26 --> 2661.54]  it all happened at once.
[2661.70 --> 2661.84]  Oh,
[2661.90 --> 2663.00]  just like the image change.
[2663.08 --> 2663.14]  Well,
[2663.22 --> 2664.22]  the image completely changed.
[2664.28 --> 2665.36]  He started working out like crazy.
[2665.44 --> 2666.38]  He started doing PR stuff.
[2666.46 --> 2666.62]  I mean,
[2666.66 --> 2667.96]  that could just be a midlife crisis.
[2667.96 --> 2669.28]  Maybe.
[2669.48 --> 2672.56]  As someone who has had several midlife crises at this point,
[2672.62 --> 2674.96]  I could tell you that that all kind of checks out.
[2675.04 --> 2675.72]  That doesn't necessarily.
[2675.72 --> 2678.46]  I think it's PR stuff and I think it happened with the presidency change.
[2679.02 --> 2679.60]  You think so?
[2679.68 --> 2680.62]  I fully think so.
[2681.40 --> 2681.80]  Interesting.
[2682.00 --> 2682.28]  Okay.
[2682.48 --> 2685.90]  His vibe changed extremely with the political climate in the US.
[2686.12 --> 2686.52]  I like,
[2686.52 --> 2689.34]  I like Beltricks's comment in float plane chat here.
[2690.12 --> 2690.66]  Dang it.
[2690.72 --> 2691.46]  I found it again.
[2691.54 --> 2694.20]  And then I unfound it for crying out loud.
[2694.86 --> 2696.00]  Steve says it was a patch.
[2696.24 --> 2696.44]  Yeah.
[2697.12 --> 2697.56]  Honestly,
[2697.84 --> 2699.38]  it feels kind of like that.
[2700.14 --> 2701.52]  He got patched.
[2701.52 --> 2705.34]  I'm never going to find this.
[2706.46 --> 2708.18]  That was the first time he changed like that though.
[2708.34 --> 2709.42]  I don't pay enough attention.
[2709.62 --> 2710.18]  So sure.
[2710.28 --> 2710.50]  Maybe.
[2712.82 --> 2715.24]  Metaf**k its users enough that he's always spent.
[2715.24 --> 2720.44]  Oh man.
[2720.94 --> 2721.34]  I'm,
[2721.54 --> 2723.12]  I have not tried Muse.
[2723.34 --> 2724.22]  Have you tried Muse?
[2724.42 --> 2724.62]  No.
[2725.12 --> 2729.70]  I have heard from people whose opinion I respect that it's very cool,
[2730.04 --> 2731.62]  but I just refuse to use it.
[2732.40 --> 2733.96]  It's kind of where I'm at right now.
[2733.96 --> 2734.98]  I,
[2735.18 --> 2742.04]  and I'm really worried about a future where everyone locks their platforms and
[2742.04 --> 2746.62]  features and functions behind their own particular AI agent.
[2746.74 --> 2747.22]  It won't matter.
[2747.36 --> 2747.66]  So,
[2747.90 --> 2748.86]  I mean,
[2749.58 --> 2750.10]  even,
[2750.48 --> 2750.66]  okay.
[2750.74 --> 2754.20]  I still have more work to do on it to kind of unlock more doors,
[2754.20 --> 2759.48]  but like my local agent complains about hitting walls a lot of the time,
[2759.54 --> 2761.02]  like certain services that are just like,
[2761.10 --> 2761.20]  no,
[2761.24 --> 2761.94]  you can't use that.
[2762.32 --> 2762.80]  And I'm like,
[2762.80 --> 2764.04]  do it or I'll fire you.
[2764.68 --> 2766.02]  You'll be able to get past that.
[2766.36 --> 2766.96]  But it's,
[2766.96 --> 2768.40]  it's going to be a constant arms race.
[2768.52 --> 2768.76]  Yes.
[2768.86 --> 2773.30]  Whereas I think for a lot of users who are not willing to constantly deal with
[2773.30 --> 2773.76]  their stuff,
[2773.88 --> 2776.58]  stopping working and then working again as,
[2776.80 --> 2780.46]  as the defenses against these tools ramp up,
[2780.82 --> 2781.50]  you know,
[2781.50 --> 2785.48]  you could end up in a situation where you like have to have a Muse agent to
[2785.48 --> 2788.46]  handle your Facebook marketplace and you have to have whatever Amazon's
[2788.46 --> 2790.60]  agent is to buy stuff for you on Amazon.
[2790.84 --> 2790.86]  Like,
[2791.14 --> 2791.72]  okay.
[2791.72 --> 2794.44]  So that might actually just transition us into another topic.
[2794.44 --> 2795.84]  Cause have you seen the,
[2795.94 --> 2797.84]  I think it's called skydance stuff from open AI.
[2798.32 --> 2799.04]  Oh dude.
[2799.20 --> 2799.60]  Skydive.
[2799.80 --> 2801.14]  Skydive is really cool.
[2801.30 --> 2803.74]  So this is the kind of thing that I'm talking about where I'm like,
[2803.76 --> 2806.08]  I don't think it's going to matter because we're going to have systems like
[2806.08 --> 2806.62]  skydive.
[2806.62 --> 2807.22]  And then,
[2807.28 --> 2807.62]  right.
[2807.62 --> 2808.72]  It's not going to be able to differentiate.
[2808.72 --> 2809.10]  Okay.
[2809.10 --> 2809.14]  Okay.
[2809.34 --> 2810.76]  Open AI unveils skydive,
[2810.84 --> 2816.38]  a persistent audio visual agent that controls your entire computer by voice in
[2816.38 --> 2817.28]  near real time.
[2817.96 --> 2819.98]  Skydive is built directly into chat.
[2820.04 --> 2821.92]  GPT desktop app for Mac OS.
[2822.34 --> 2822.64]  I,
[2822.84 --> 2824.68]  is that it?
[2824.74 --> 2825.32]  Only Mac OS.
[2825.44 --> 2825.62]  Okay.
[2825.82 --> 2826.14]  Uh,
[2826.14 --> 2830.14]  it will watch a user's screen and operate their mouse and keyboard in real time.
[2830.58 --> 2830.98]  Images,
[2831.40 --> 2831.72]  videos,
[2831.72 --> 2836.24]  and audio captured by skydive are never stored or retained.
[2836.66 --> 2837.68]  That's in quotes,
[2837.68 --> 2838.34]  uh,
[2838.34 --> 2840.46]  powered by GPT 6.1 Terra.
[2840.86 --> 2841.50]  It's fast,
[2841.72 --> 2841.92]  fluid,
[2841.92 --> 2846.26]  and intelligent in how it parses natural speech and executes complex multi-step
[2846.26 --> 2848.20]  workflows across local applications.
[2848.20 --> 2850.36]  There are in quotes,
[2850.78 --> 2853.34]  no other plans to allow a model choice.
[2853.78 --> 2857.60]  And Terra is quite optimal for these workloads limited to chat,
[2857.60 --> 2857.90]  chat,
[2857.96 --> 2860.64]  GPT pro subscribers and business premium subscribers.
[2860.64 --> 2866.00]  Pro 100 gets you five hours a week of usage and pro 500 is at default speed.
[2866.08 --> 2866.64]  Uh,
[2866.64 --> 2870.00]  we'll get you a maximum of 25 hours per week.
[2870.98 --> 2871.54]  Okay.
[2872.08 --> 2875.04]  There are already videos of people having it play video games.
[2875.14 --> 2875.82]  There was,
[2875.82 --> 2877.98]  I think somebody had it play legal legends and it won.
[2878.20 --> 2878.74]  Check this out.
[2896.56 --> 2899.56]  This blew my mind.
[2903.98 --> 2904.22]  Like,
[2904.22 --> 2908.10]  I know that a corporation is manipulating.
[2908.10 --> 2908.50]  Oh yeah.
[2908.50 --> 2909.16]  Emotionally.
[2909.40 --> 2909.72]  Yeah.
[2910.14 --> 2911.12]  But still cool,
[2911.26 --> 2913.10]  but that's still cool.
[2913.38 --> 2917.28]  These guys clearly life changing for them.
[2917.34 --> 2917.74]  Actually,
[2917.94 --> 2920.46]  even though I'm being manipulated by marketing.
[2920.58 --> 2920.92]  Oh yeah.
[2922.34 --> 2931.32]  And I feel super good for anyone who's able to enhance their quality of life.
[2931.32 --> 2931.94]  Yeah.
[2932.00 --> 2932.48]  Um,
[2933.08 --> 2934.30]  through tools like this,
[2934.82 --> 2935.52]  like that,
[2935.60 --> 2937.52]  man,
[2938.20 --> 2939.96]  just when you,
[2940.12 --> 2940.48]  you know,
[2940.88 --> 2944.64]  just when you hate open AI and Sam Altman,
[2944.74 --> 2945.46]  the right amount,
[2945.86 --> 2947.56]  they go and like,
[2948.28 --> 2949.86]  show you a glimpse of like,
[2949.94 --> 2950.14]  no,
[2950.24 --> 2954.92]  what this stuff was actually supposed to build and supposed to be used for.
[2954.92 --> 2956.34]  And it's so cool.
[2956.50 --> 2957.26]  And it's like,
[2957.32 --> 2957.48]  right.
[2957.58 --> 2959.88]  But can we just use it for that?
[2959.94 --> 2960.06]  Like,
[2960.10 --> 2962.68]  can we all as a species get together and agree to,
[2962.68 --> 2965.50]  to just use it for that?
[2970.70 --> 2972.38]  I'm in your government servers now.
[2975.20 --> 2975.64]  Oops.
[2975.72 --> 2976.68]  All the banks are gone.
[2978.44 --> 2980.10]  We hacked it and added more debt.
[2981.72 --> 2982.68]  I'm buying gold.
[2984.30 --> 2984.84]  It's like,
[2984.92 --> 2985.72]  so are they.
[2986.16 --> 2988.50]  The banks get hacked and everyone's mortgage doubles.
[2988.92 --> 2989.18]  It's like,
[2989.26 --> 2989.46]  wait,
[2989.56 --> 2989.84]  wait,
[2989.90 --> 2990.36]  wait,
[2990.36 --> 2990.66]  wait,
[2990.66 --> 2990.86]  wait,
[2990.86 --> 2991.04]  wait,
[2991.04 --> 2991.30]  wait.
[2991.54 --> 2993.32]  You're supposed to do the other thing.
[2993.40 --> 2993.84]  It's me.
[2993.98 --> 2994.64]  Hobbit root.
[2996.62 --> 2997.76]  It hallucinated.
[2998.42 --> 2999.78]  What about second credit card?
[3002.44 --> 3002.80]  Yeah.
[3003.18 --> 3003.32]  The,
[3003.32 --> 3005.48]  the what of what says gold is down.
[3005.48 --> 3007.74]  I know everything's down.
[3011.92 --> 3012.60]  I mean,
[3012.64 --> 3015.08]  I would say it's at the peak for the next decade.
[3015.42 --> 3015.68]  Dude,
[3015.74 --> 3016.64]  I was looking at,
[3017.40 --> 3017.82]  dude,
[3017.90 --> 3018.88]  I was looking at,
[3019.40 --> 3019.74]  I mean,
[3019.78 --> 3019.96]  I,
[3019.96 --> 3022.48]  I don't think it's a secret that ever since we,
[3022.58 --> 3027.52]  we split our operation across multiple buildings that I've been looking for a
[3027.52 --> 3027.92]  potential,
[3028.32 --> 3028.76]  you know,
[3028.80 --> 3029.16]  one,
[3029.28 --> 3030.58]  one home for,
[3030.88 --> 3031.36]  for the,
[3031.48 --> 3032.38]  for the whole operation.
[3032.38 --> 3032.78]  Um,
[3032.78 --> 3033.86]  and I was,
[3033.86 --> 3037.62]  I was poking around at the various real estate listings prices.
[3037.86 --> 3038.90]  The other dude,
[3038.90 --> 3043.98]  we are crazy far down off the peak.
[3044.02 --> 3045.64]  I'm talking like we are,
[3045.64 --> 3050.14]  we are like $250 a square foot down off the peak.
[3050.92 --> 3051.44]  Um,
[3051.80 --> 3052.46]  insane.
[3052.78 --> 3058.88]  And the amount of like court ordered sales is crazy.
[3058.88 --> 3060.98]  And I know I've said this multiple times.
[3061.12 --> 3067.82]  This is my new reaction to how far down it is and how many court ordered sales there are compared to last time.
[3067.88 --> 3068.30]  I was like,
[3068.36 --> 3068.52]  Whoa,
[3068.60 --> 3068.80]  bro,
[3068.90 --> 3070.40]  there's so many court ordered sales.
[3070.48 --> 3071.10]  It's crazy.
[3071.50 --> 3072.52]  Is that one?
[3072.64 --> 3073.02]  It's crazy.
[3073.66 --> 3074.74]  Still for sale?
[3075.10 --> 3075.78]  The one down the road.
[3076.20 --> 3076.38]  Oh,
[3076.42 --> 3077.14]  I wasn't going to specify,
[3077.30 --> 3077.58]  but yeah,
[3077.74 --> 3078.14]  uh,
[3078.14 --> 3078.92]  I think so.
[3079.22 --> 3080.14]  I don't think it's sold.
[3080.14 --> 3081.88]  So what happened was,
[3081.98 --> 3082.54]  um,
[3083.52 --> 3084.28]  it was,
[3084.36 --> 3084.74]  it was,
[3084.90 --> 3091.08]  it was listed by the owner knowing that they had to like sell it.
[3091.08 --> 3091.80]  And then,
[3091.80 --> 3092.48]  I don't know,
[3092.58 --> 3097.24]  lease back or figure something out because they couldn't sell it.
[3097.36 --> 3098.32]  And then,
[3098.32 --> 3099.16]  um,
[3099.16 --> 3103.46]  more recently it has been like repoed.
[3103.72 --> 3105.96]  So it now belongs to the lender.
[3106.76 --> 3107.26]  Um,
[3107.36 --> 3110.20]  and we have like,
[3110.26 --> 3111.80]  we've basically said like,
[3111.86 --> 3114.30]  we think that this property is a dumpster fire.
[3114.62 --> 3115.18]  Um,
[3115.18 --> 3117.20]  kind of is for a lot of reasons.
[3117.20 --> 3117.64]  Yeah.
[3117.64 --> 3120.74]  And if you want anywhere close to market for it,
[3120.78 --> 3122.98]  we think that you are high on the reefer.
[3123.14 --> 3124.04]  I think they would be.
[3124.04 --> 3124.86]  And so,
[3124.86 --> 3125.50]  um,
[3125.54 --> 3131.32]  we're more than happy to make a way under market offer if you're serious about actually selling it.
[3131.68 --> 3132.16]  And,
[3132.36 --> 3132.68]  um,
[3132.94 --> 3134.72]  so far they have not been interested in that.
[3135.44 --> 3135.92]  Yep.
[3137.00 --> 3139.88]  And that's fine because it'll just lose more value.
[3139.94 --> 3140.08]  Yeah.
[3140.16 --> 3140.48]  See the,
[3140.56 --> 3142.66]  like the thing is where we've been,
[3142.78 --> 3144.66]  this may surprise people,
[3144.66 --> 3147.20]  but we've been very fiscally responsible.
[3147.20 --> 3148.18]  Over the years.
[3148.18 --> 3151.88]  So we're in a position right now where we can afford to play the waiting game.
[3151.98 --> 3154.62]  And this may surprise people in the grand scheme of things.
[3154.62 --> 3155.82]  I'm still very young.
[3155.98 --> 3156.88]  So I can,
[3157.00 --> 3157.72]  I know,
[3158.04 --> 3159.16]  I know I,
[3159.16 --> 3159.64]  I can,
[3159.74 --> 3163.20]  I can wait out a generation long downturn if I really need to.
[3163.76 --> 3164.18]  Um,
[3164.18 --> 3165.20]  so I'm just gonna,
[3165.78 --> 3166.32]  I'm just gonna,
[3166.46 --> 3167.08]  I'm just gonna wait.
[3167.58 --> 3168.94]  I'm gonna play the waiting game.
[3169.18 --> 3169.66]  And,
[3169.74 --> 3170.10]  um,
[3170.54 --> 3170.82]  when,
[3171.06 --> 3171.82]  when the time's right,
[3171.90 --> 3172.16]  you know,
[3172.16 --> 3173.02]  maybe we'll do something.
[3173.02 --> 3173.60]  And if not,
[3173.68 --> 3174.50]  we're operating,
[3174.50 --> 3175.46]  we're operating now.
[3175.78 --> 3177.12]  We have facilities that are working.
[3177.20 --> 3179.98]  I can be patient.
[3180.78 --> 3181.66]  I can be patient.
[3187.02 --> 3187.34]  Uh,
[3187.38 --> 3189.52]  I don't know if we need to do more topics now,
[3189.58 --> 3189.68]  Dan.
[3189.72 --> 3191.24]  I think we need to get some sponsor spots done.
[3191.26 --> 3192.04]  I can do a short one.
[3192.40 --> 3192.72]  Okay,
[3192.80 --> 3193.12]  let's do it.
[3193.12 --> 3193.32]  Okay.
[3193.32 --> 3199.38]  Are we in trouble?
[3199.46 --> 3199.62]  Go,
[3199.76 --> 3199.90]  no,
[3199.98 --> 3200.18]  go.
[3200.24 --> 3200.34]  Oh,
[3200.34 --> 3201.52]  it just sounded like we were in trouble.
[3201.70 --> 3202.24]  From who?
[3202.36 --> 3202.44]  Me?
[3202.44 --> 3202.90]  From Dan.
[3203.02 --> 3203.26]  Oh.
[3203.38 --> 3204.48]  It sounded like he was mad at me.
[3204.48 --> 3205.10]  I think he is.
[3205.34 --> 3206.20]  I think he is too.
[3206.20 --> 3206.76]  I think he is.
[3206.76 --> 3207.98]  I actually think he's mad at you.
[3208.04 --> 3208.08]  No,
[3208.16 --> 3208.28]  no,
[3208.36 --> 3209.38]  other stuff going on.
[3209.58 --> 3210.56]  It's probably both of us.
[3210.64 --> 3210.76]  I mean,
[3210.78 --> 3211.16]  look at him.
[3211.34 --> 3212.68]  I'm not mad at anybody.
[3212.96 --> 3214.76]  I'm just disappointed.
[3215.02 --> 3215.94]  He doesn't sound mad.
[3215.94 --> 3216.02]  Oh,
[3216.02 --> 3216.26]  oh,
[3216.26 --> 3216.58]  oh,
[3216.58 --> 3216.62]  oh,
[3216.62 --> 3216.76]  oh,
[3216.76 --> 3217.08]  oh,
[3217.08 --> 3217.18]  oh,
[3217.18 --> 3217.80]  oh,
[3217.80 --> 3217.92]  oh,
[3217.92 --> 3218.02]  oh,
[3218.02 --> 3218.14]  oh,
[3218.14 --> 3218.58]  oh,
[3218.58 --> 3218.92]  oh,
[3218.92 --> 3219.02]  oh,
[3219.02 --> 3219.52]  oh,
[3219.52 --> 3219.58]  oh,
[3219.58 --> 3220.04]  oh,
[3220.04 --> 3220.08]  oh,
[3220.08 --> 3220.12]  oh,
[3220.12 --> 3220.14]  oh,
[3220.14 --> 3220.16]  oh,
[3220.16 --> 3220.26]  oh,
[3220.26 --> 3220.30]  oh,
[3220.30 --> 3220.32]  oh,
[3220.32 --> 3220.42]  oh,
[3220.42 --> 3220.44]  oh,
[3220.44 --> 3220.46]  oh,
[3220.46 --> 3220.52]  oh,
[3220.52 --> 3221.02]  oh,
[3221.02 --> 3221.08]  oh,
[3221.08 --> 3222.58]  oh,
[3222.58 --> 3223.24]  this week,
[3223.36 --> 3227.60]  AMD helped us upgrade the setup of someone who has really earned it at this point.
[3227.72 --> 3232.22]  Reese has been there helping with every other upgrade.
[3232.44 --> 3234.14]  He builds Ikea furniture.
[3234.52 --> 3237.14]  He brings his calm aura to the shoot.
[3237.14 --> 3239.52]  He does hardware store runs.
[3239.68 --> 3243.80]  He is the helper that every project needs.
[3243.96 --> 3252.06]  He's also a creative person with some hobbies that you might not expect just, you know, looking at him like tufting.
[3253.16 --> 3256.38]  And that shows in some of the things that he had on his upgrade list.
[3256.46 --> 3260.62]  So if you haven't checked out that video yet, make sure you head over and watch it after the WAN show.
[3261.30 --> 3262.54]  Also, what's up?
[3262.76 --> 3264.18]  Is that, what logo is that?
[3264.20 --> 3264.78]  It's an AMD logo.
[3264.88 --> 3265.60]  Yeah, that's pretty cool.
[3265.60 --> 3267.84]  Yeah, it's backwards though because you've got to work from the back.
[3267.94 --> 3268.16]  Yeah, yeah, yeah.
[3268.16 --> 3268.66]  You know what I'm saying?
[3268.92 --> 3269.12]  Oh.
[3269.32 --> 3269.70]  Oh, yeah.
[3269.72 --> 3272.68]  Yeah, you just gotta, you gotta, you know, do that.
[3273.26 --> 3273.60]  Yeah.
[3274.00 --> 3274.60]  From the backside.
[3275.16 --> 3275.34]  Yeah.
[3275.72 --> 3281.18]  AMD also wants to hook up someone from our audience with a Lenovo Legion Go 2 gaming handheld.
[3281.18 --> 3285.20]  Powered by AMD's Ryzen Z2 Extreme processor.
[3285.68 --> 3289.82]  There should be a link attached to the AMD upgrade or to today's WAN show.
[3289.90 --> 3291.60]  You can go enter for a chance to win.
[3291.98 --> 3298.50]  And our AMD discussion is, Luke, with more and more powerful handheld systems becoming available,
[3299.00 --> 3302.68]  how close are we getting to desktop level performance?
[3302.68 --> 3306.46]  Could you see yourself pivoting to more gaming on the go?
[3307.34 --> 3313.00]  I mean, I don't think we're super close to desktop level performance, but I do think
[3313.00 --> 3317.52]  there is a massive wave of people that are shifting over to that because a ton of games
[3317.52 --> 3320.32]  that people play, it just doesn't matter.
[3320.52 --> 3321.44]  And they run good enough.
[3321.64 --> 3321.86]  Yeah.
[3322.00 --> 3325.08]  You don't need your Star Citizen box on the go.
[3325.40 --> 3327.78]  Most people don't need their Star Citizen box at all.
[3327.96 --> 3328.26]  Ouch.
[3328.26 --> 3330.76]  They took that personally, all three of them.
[3330.90 --> 3331.84]  All three of them.
[3332.48 --> 3336.58]  The like, hey, this is a Bellatro machines of the world.
[3337.76 --> 3343.14]  They can basically all run that and most of them can run some actually pretty solid games
[3343.14 --> 3343.44]  anyways.
[3343.56 --> 3345.34]  I mean, tape to tape is my go-to.
[3345.50 --> 3346.70]  I'm sure it runs great.
[3346.70 --> 3349.70]  It's the vast majority of my gaming hours this year.
[3349.88 --> 3350.04]  Yeah.
[3350.08 --> 3352.76]  And I play, I don't even have, I don't even have a Z2 Extreme.
[3353.74 --> 3357.02]  Like I have a Z1 generation processor.
[3357.16 --> 3362.08]  I have an OG Ally with just the battery upgrade and it is more than good enough.
[3362.22 --> 3367.60]  A ton of games are coming out with art styles that really just don't require pushing the
[3367.60 --> 3368.90]  needle to an extreme degree.
[3369.08 --> 3371.34]  Not every game that comes out is GTA 6.
[3371.34 --> 3378.12]  And yeah, for a massive portion of your gaming, I think handhelds are solid.
[3378.38 --> 3382.26]  And there's a decent amount of developers that are targeting handheld level performance
[3382.26 --> 3383.28]  for game releases.
[3383.56 --> 3388.18]  For not necessarily the highest fidelity settings, but playable.
[3388.54 --> 3390.68]  And then when the screen's that small, it's not too bad anyways.
[3391.18 --> 3391.66]  So...
[3391.66 --> 3393.18]  I thought I did silence this.
[3393.18 --> 3393.66]  All right.
[3393.76 --> 3397.48]  Our next sponsor is MotionGrey.
[3397.48 --> 3402.38]  If you're looking to update your home office, MotionGrey has plenty of options, including
[3402.38 --> 3405.02]  their Ergo2 Pro sit-stand desk.
[3405.48 --> 3409.48]  It's an affordable option that doesn't force a bunch of unneeded features on you, so you
[3409.48 --> 3411.84]  can keep those extra bills in your wallet.
[3412.46 --> 3417.36]  If you like extra bells and whistles, though, you can always add them to your order or buy
[3417.36 --> 3418.64]  them later as you need them.
[3418.96 --> 3423.50]  You just get a desk that meets your needs and your budget with room to grow.
[3423.50 --> 3430.02]  It supports up to 176 pounds, has a height range of 28 to 46 inches, and uses dual German
[3430.02 --> 3432.56]  Bosch motors for smooth lifting and lowering of the desk.
[3432.82 --> 3436.00]  You can create presets for your desk, so it can adjust to the perfect height with just
[3436.00 --> 3440.50]  the press of a button, whether that's sitting for an eight-hour shift or standing for a late-night
[3440.50 --> 3441.54]  gaming session with your friends.
[3441.80 --> 3444.88]  And everything ships in a single box, including the tools you need for assembly.
[3445.02 --> 3449.02]  So you don't need to stress about the desktop arriving, but then, like, wondering when
[3449.02 --> 3450.12]  your legs will show up.
[3450.12 --> 3456.20]  So save some money and grab your Motion Ergo 2 Pro today with our link in the video description.
[3457.20 --> 3457.88]  All right.
[3458.86 --> 3460.70]  I want to talk about something.
[3463.22 --> 3464.10]  What is it?
[3464.92 --> 3469.96]  I want to talk about Project Vellum, because I feel like we haven't hated on...
[3469.96 --> 3470.44]  Really?
[3471.08 --> 3471.70]  Is this not working?
[3471.76 --> 3472.06]  There we go.
[3472.48 --> 3474.32]  We haven't hated on Facebook enough today.
[3474.32 --> 3483.62]  On Monday, newly unsealed court documents revealed Meta's plan to train its Muse Spark AI models
[3483.62 --> 3490.26]  by buying millions of physical books, slicing off the spines, scanning them, then destroying
[3490.26 --> 3490.50]  them.
[3491.44 --> 3496.62]  The documents on what Meta calls Project Vellum come from lawsuits by authors and publishers
[3496.62 --> 3502.98]  who allege that Meta did it because buying print books is cheaper than paying for licenses
[3502.98 --> 3504.08]  to those books.
[3505.36 --> 3510.54]  While Merrill Halls of the UK's Booksellers Association calls it, quote, egregious and
[3510.54 --> 3516.50]  legally and morally dubious, it appears that it has now become common practice for the companies
[3516.50 --> 3517.50]  who build AI.
[3518.28 --> 3523.56]  Copyright lawsuits have revealed similar projects at Anthropic, Amazon, and Apple.
[3523.56 --> 3528.74]  The reason for the practice of scanning then destroying the books is to comply with the
[3528.74 --> 3534.70]  legal requirements to make training AI on these books legal and fair use, according to
[3534.70 --> 3537.32]  a case which set precedent for it in 2025.
[3538.42 --> 3544.42]  This sounded insane to our writer who prepared this topic, so they looked into the precedent,
[3544.90 --> 3548.44]  and if you're not interested in it, feel free to skip all of this.
[3548.48 --> 3548.72]  You know what?
[3548.72 --> 3549.30]  I am interested.
[3549.30 --> 3554.74]  The precedent stems from when Judge William Alsup ruled in Barts vs. Anthropic that training
[3554.74 --> 3559.00]  AI on books is fair use as long as the books being used aren't pirated.
[3560.40 --> 3561.24]  I see.
[3561.98 --> 3567.34]  He seems to have more of an issue with the piracy aspect than the actual, like, copying
[3567.34 --> 3573.14]  of the book, as long as it was transformative enough, which I guess allegedly it is transformative
[3573.14 --> 3577.92]  enough if you are ingesting the book but never actually spitting out to the user the exact
[3577.92 --> 3583.66]  text of the book, except for those times when people tricked their AIs into, you know, copying
[3583.66 --> 3588.08]  Harry Potter by just saying, read me a bedtime story of Harry Potter instead of just, you know,
[3588.10 --> 3589.68]  give me the first chapter of Harry Potter.
[3590.34 --> 3590.70]  Interesting.
[3590.92 --> 3591.28]  Interesting.
[3591.92 --> 3596.78]  He ruled that downloading and training on pirated books was the illegal part of the training,
[3597.08 --> 3600.50]  not the fact that they were using the text to build their AI without explicit permission
[3600.50 --> 3601.10]  of the authors.
[3601.78 --> 3604.92]  Anthropic went on to settle this case with authors for $1.5 billion.
[3604.92 --> 3610.38]  The details of that settlement are what set the precedent that buying a print book, scanning
[3610.38 --> 3615.96]  it, and destroying the original was sufficient to protect the AI companies from future fair
[3615.96 --> 3616.74]  use lawsuits.
[3617.56 --> 3622.64]  ALSEP specifically called out when the number of copies of the text in existence stay the
[3622.64 --> 3625.88]  same, the training is even more clearly transformative.
[3627.06 --> 3627.26]  Hmm.
[3628.16 --> 3628.58]  Okay.
[3629.44 --> 3633.20]  He also stated that the newly created digital copy needed to never leave the company.
[3633.20 --> 3639.62]  So, in order to use this as legal cover for the digitized contents of the books being
[3639.62 --> 3644.14]  on their servers, they decided they need to make sure the physical copy no longer exists.
[3645.72 --> 3646.20]  Wow.
[3649.28 --> 3655.74]  So, Matt's plan was to scan and destroy up to 20 million books within months.
[3655.74 --> 3660.70]  And the unsealed documents are only able to confirm that about 1.2 million had been scanned
[3660.70 --> 3662.78]  and pulped by October 2025.
[3663.50 --> 3667.00]  Meta was reportedly slowed down because they hit the physical limits of book scanning.
[3667.62 --> 3672.50]  Staff told executives Meta had maxed out what the commercial book scanning industry could
[3672.50 --> 3672.76]  do.
[3673.10 --> 3676.82]  And between Meta and its vendors, they had bought or reserved all new scanner inventory for
[3676.82 --> 3677.56]  the next two months.
[3677.56 --> 3681.36]  And staff wrote, we're also starting to impact global supply of scanners.
[3683.20 --> 3688.46]  So, Meta proposed doing much of it in-house with a scanning super site in Texas for at
[3688.46 --> 3689.40]  least 3 million books.
[3689.48 --> 3691.76]  Our discussion question is, what the hell are we doing?
[3696.16 --> 3699.52]  Lagging behind with legislature.
[3699.52 --> 3701.86]  I think that's what we're doing.
[3702.08 --> 3702.26]  Whoa.
[3703.26 --> 3710.44]  Man, I mean, this is a, this is a, this is definitely a, a challenging one.
[3711.14 --> 3722.68]  Um, cause this is like, this is such a classic case of what seems like the right outcome of
[3722.68 --> 3726.82]  a, of a court case resulting in unexpected.
[3726.82 --> 3729.74]  You don't, I mean, you don't know what's coming.
[3729.86 --> 3731.50]  Like, this is like monkey paw stuff.
[3731.54 --> 3733.66]  It's like, no, you can't pirate those books.
[3734.02 --> 3734.38]  Okay.
[3734.38 --> 3736.62]  I will buy them all and turn them to pulp.
[3737.38 --> 3739.98]  It's like, well, well, well, well, well, well, well, well, well, well, well, hold on.
[3740.04 --> 3744.26]  I mean, and like, you know, for some of it, it, it honestly doesn't really matter that
[3744.26 --> 3744.52]  much.
[3744.52 --> 3749.60]  Like if they, if they pulp a copy of Curious George goes to the zoo, quite frankly, Curious
[3749.60 --> 3751.78]  George is shit and no one should read it to their kids.
[3752.00 --> 3752.86]  So whatever.
[3753.00 --> 3755.52]  Also there's like millions of them in print, right?
[3755.52 --> 3762.36]  But there are, but there are rare books out there that from my understanding, they are
[3762.36 --> 3768.18]  going out and specifically seeking because they are untainted sources, not slopified,
[3768.64 --> 3776.58]  like ground truth, you know, fact, proper, you know, proper written word, um, that they're
[3776.58 --> 3779.78]  going to go, they're going to obtain hopefully, you know, quickly.
[3779.78 --> 3781.06]  So nobody else gets it.
[3781.06 --> 3784.38]  And if there's like five copies of this book in existence, then even just the companies
[3784.38 --> 3788.22]  we're talking about here would be enough to get that down to one or two or zero.
[3788.22 --> 3788.78]  Yeah.
[3792.38 --> 3800.48]  Um, yeah.
[3800.76 --> 3802.44]  Farno makes a really interesting point.
[3802.50 --> 3804.52]  I'd like to point out that news also lags behind.
[3804.68 --> 3808.74]  So journalism makes the public aware, which then makes the legislature aware.
[3808.74 --> 3814.20]  Um, and that's just like how democracy works and it's, it's slow.
[3814.20 --> 3814.70]  Ah.
[3814.70 --> 3828.94]  Speaking of other things that are frustrating, but we have seen before, uh, ratings discovers
[3828.94 --> 3832.62]  TV firmware designed to recognize its review test patterns.
[3832.62 --> 3839.12]  A few months ago, a ratings member, uh, I, I believe this means like a subscriber to ratings,
[3839.12 --> 3844.90]  not a ratings team member, uh, sent in a tip that the names that the name ratings was buried
[3844.90 --> 3848.12]  in the firmware of an LG TV ratings.
[3848.12 --> 3854.62]  Then decompiled firmware from every major TV brand used AI to make the code readable and
[3854.62 --> 3856.80]  had one of its own specialists check the work.
[3856.86 --> 3862.50]  It found references to its tests in TVs from LG, Samsung, TCL, and Hisense.
[3862.50 --> 3864.34]  So basically all the big guys.
[3864.76 --> 3864.92]  Yeah.
[3865.06 --> 3870.64]  And it published the, no Sony, uh, and it published the findings in a video on December
[3870.64 --> 3871.26]  14th.
[3871.26 --> 3875.52]  We'll see based on Sony giving up their own manufacturing if they get added to the list
[3875.52 --> 3875.98]  soon enough.
[3876.36 --> 3881.02]  Uh, the LG and Samsung references were in code that handles judder.
[3881.54 --> 3885.96]  The, the stutter you get when a video's frame rate doesn't divide evenly into the TV's
[3885.96 --> 3886.46]  refresh rate.
[3886.58 --> 3891.86]  Uh, a lot of British and European shows run at 25 frames per second, which doesn't divide
[3891.86 --> 3894.46]  evenly into 60 or 120 Hertz.
[3894.46 --> 3900.78]  Ratings added 25 FPS video to its judder test after members complained and TV scores on that
[3900.78 --> 3902.70]  test then started improving.
[3903.22 --> 3910.34]  Samsung's judder code worked when ratings played, uh, real 25 FPS shows on several Samsung TVs,
[3910.50 --> 3917.56]  real 25 FPS shows juddered on the LG G6, even though the TV had almost no judder on the ratings
[3917.56 --> 3921.52]  test pattern, a white square moving across a black background.
[3921.52 --> 3928.08]  Ratings found a detector in the firmware that looks for the exact mix of brightness levels
[3928.08 --> 3929.10]  in that pattern.
[3929.56 --> 3934.32]  When the detector finds a match, the TV evens out how long each frame stays on screen.
[3934.80 --> 3939.78]  Ratings then changed the black background to a very dark gray and the improvement just
[3939.78 --> 3941.12]  disappeared.
[3943.12 --> 3944.14]  My goodness.
[3944.14 --> 3951.14]  After the video went up, LG said that the references came from using reviewers feedback in development
[3951.14 --> 3957.08]  and that they, in quotes, do not indicate features designed to operate solely in specific test
[3957.08 --> 3957.52]  environments.
[3957.52 --> 3963.58]  It also pointed to a firmware update from December 1st, which rating says appeared to fix judder
[3963.58 --> 3967.98]  in real shows and no longer names ratings in its judder code.
[3967.98 --> 3975.48]  Uh, notebook check points out that LG hasn't explained why the older firmware worked only on the test
[3975.48 --> 3978.50]  pattern and rating says it doesn't actually know either.
[3978.50 --> 3983.82]  Uh, ratings adds that the white balance and SDR brightness code still names it.
[3983.82 --> 3989.70]  One adjustment there improves white balance only when the test window, the box that gets measured,
[3990.04 --> 3992.06]  covers eight to 12% of the screen.
[3992.06 --> 3995.86]  The industry standard window covers 10%.
[3995.86 --> 4001.54]  So it's within that, uh, the TCL and Hisense references were in upscaling settings.
[4001.54 --> 4008.54]  Those settings worked when ratings sent a 4 ADP signal over HDMI, the way it's upscaling test
[4008.54 --> 4014.52]  does, but they seemed to do nothing when the same 4 ADP video came through an Apple TV outputting
[4014.52 --> 4015.04]  4K.
[4015.94 --> 4018.94]  Hisense told ratings that this was by design.
[4020.16 --> 4021.70]  Actually, that kind of makes sense.
[4022.06 --> 4030.06]  Because I would assume that a 4K input signal is already upscaled or done whatever.
[4030.16 --> 4035.08]  Like I wouldn't want to apply more upscaling because I, as a TV, I actually, this one seems
[4035.08 --> 4037.54]  kind of, kind of dumb unless I'm missing something here.
[4037.54 --> 4043.08]  Because I, as a TV only care about what the signal resolution I'm getting is.
[4043.14 --> 4045.30]  I don't care what the actual content resolution is.
[4045.38 --> 4050.84]  Like if you send me some blocky Yata video or something, but it's already been upscaled to
[4050.84 --> 4051.84]  4K.
[4051.84 --> 4053.84]  I'm not going to apply another level of upscaling to it.
[4053.84 --> 4054.84]  So.
[4054.84 --> 4060.84]  Uh, they also said that the, uh, the references were engineering notes from a round of tuning
[4060.84 --> 4061.84]  partially on ratings reviews.
[4061.84 --> 4063.84]  Uh, TCL didn't comment.
[4063.84 --> 4069.84]  In addition to that, ratings has changed its test patterns in response and it keeps some
[4069.84 --> 4073.86]  details private, such as the exact window sizes it uses under certain tests.
[4073.86 --> 4078.28]  It's so silly that we have to resort to this, but I feel like we've gone through this with
[4078.28 --> 4079.86]  so many categories of.
[4079.86 --> 4081.56]  Phones were a huge one.
[4081.56 --> 4083.82]  And then GPUs prior to that.
[4083.82 --> 4085.20]  Don't forget CPUs.
[4085.20 --> 4089.90]  There was the whole thing with Intel's compiler back in like the Pentium three days where they
[4089.90 --> 4096.92]  allegedly were, um, sabotaging like AMD CPU results or something like that.
[4096.92 --> 4100.88]  Like if you changed your CPU ID to say genuine Intel, like if you just spoofed it, it would
[4100.88 --> 4101.68]  like perform better.
[4102.46 --> 4105.68]  Um, allegedly, allegedly, hold on.
[4105.72 --> 4107.44]  Let me see if I can find a reference for that.
[4108.10 --> 4111.88]  Um, this, I mean, it's obviously bad.
[4111.96 --> 4117.50]  It's, I mean, huge props to the community member that, that noticed this and flagged it
[4117.50 --> 4117.96]  to ratings.
[4117.96 --> 4121.30]  And it'll be interesting to see how this I'm assuming continues to develop.
[4121.30 --> 4126.28]  Um, but yeah, we've, we've been here before and this will not be the last time.
[4126.28 --> 4129.68]  I'm sure there will be some other category that is found to be doing this.
[4129.98 --> 4134.58]  Um, the, the general song and dance and like kind of, you know, hopefully this happens again
[4134.58 --> 4136.68]  is the community gets really mad.
[4136.78 --> 4142.90]  The companies respond and stop doing the thing, or they'll try to do it again and hide it again.
[4142.90 --> 4147.18]  But because people are recently aware, they'll find it quickly and then hammer on them again.
[4147.18 --> 4152.52]  And then, and then, uh, you know, it'll just, it'll keep going around until it's temporarily
[4152.52 --> 4155.32]  solved, temporarily solved for that category.
[4155.32 --> 4158.12]  Uh, AI says, yes, this was a thing back in the two thousands.
[4158.54 --> 4163.12]  Uh, if you, if you change, if you spoofed your CPU ID vendor string to genuine Intel, it
[4163.12 --> 4166.40]  could boost performance by like 40 plus percent in certain tests.
[4167.30 --> 4168.40]  Um, that's wild.
[4168.50 --> 4168.90]  Pretty funny.
[4170.72 --> 4171.90]  That is wild.
[4172.36 --> 4172.80]  Yeah.
[4172.82 --> 4173.26]  Good job.
[4173.42 --> 4174.94]  Ratings responding to this.
[4175.58 --> 4176.30]  Keep going.
[4176.58 --> 4176.94]  Hell yeah.
[4177.54 --> 4180.58]  Nathaniel says elite dangerous used to lock better textures to Nvidia.
[4182.62 --> 4183.58]  That's pretty funny.
[4184.32 --> 4184.96]  That's gross.
[4184.96 --> 4190.52]  Speaking of gross, YouTube forced to pay back premium users after raising prices just without
[4190.52 --> 4191.00]  permission.
[4191.18 --> 4195.04]  Uh, in November of 2023, Google increased the price of YouTube premium.
[4195.20 --> 4199.68]  Instead of requiring users to accept the new price, Google just automatically charged it.
[4199.82 --> 4205.86]  Um, unless a user canceled the membership on December 9th, Poland's office of competition
[4205.86 --> 4212.34]  and consumer protection announced that Google would refund 33 million Polish Zloty.
[4213.14 --> 4213.98]  That's a guess.
[4214.20 --> 4215.02]  I have no idea.
[4215.52 --> 4218.50]  Um, they, they also stated they are taking no action.
[4218.64 --> 4218.98]  Well, yeah.
[4218.98 --> 4222.20]  They also stated that taking no action does not constitute consent.
[4224.14 --> 4224.54]  Agreed.
[4226.72 --> 4228.42]  Uh, we should, um, Poland.
[4228.42 --> 4233.16]  Uh, okay.
[4233.16 --> 4237.76]  I was trying to figure out why there was nothing in the comm dashboard, uh, and why it said
[4237.76 --> 4239.74]  we'd only been live for a few minutes.
[4239.88 --> 4240.08]  No, no.
[4240.14 --> 4240.44]  It's okay.
[4240.58 --> 4242.44]  Is that what you've been working on over there, Dan?
[4242.44 --> 4246.92]  So you were mad at the checkout message dashboard, not at me.
[4246.92 --> 4248.24]  I wasn't mad at anybody.
[4248.24 --> 4249.50]  Oh, you were disappointed in it.
[4249.72 --> 4251.02]  I wasn't even disappointed in that.
[4251.04 --> 4252.18]  I was disappointed in you.
[4252.92 --> 4257.78]  I was just working through something that happened.
[4258.78 --> 4259.22]  Okay.
[4259.56 --> 4260.22]  Probably me too.
[4260.30 --> 4261.22]  Yeah, probably you too.
[4261.34 --> 4261.54]  Yeah.
[4261.80 --> 4262.68]  Probably you more than me.
[4262.92 --> 4263.12]  Oh.
[4263.12 --> 4266.30]  We've got our feet in our house.
[4268.42 --> 4269.66]  No, he hates me more.
[4269.92 --> 4270.16]  No.
[4272.66 --> 4274.70]  I disappointed him the best.
[4275.56 --> 4277.20]  That does sound like a modern thing.
[4277.98 --> 4278.38]  Um.
[4279.78 --> 4280.18]  It's okay.
[4280.22 --> 4280.58]  I'm used to it.
[4280.64 --> 4284.32]  How do I usually, okay, it's time for, it's time for comms.
[4284.44 --> 4284.98]  There you go.
[4284.98 --> 4288.06]  I, how do I usually do this?
[4288.26 --> 4289.28]  I don't, how do I normally do this?
[4289.28 --> 4293.02]  Instead of sending in money, you go do a,
[4293.12 --> 4293.58]  buy thing.
[4293.58 --> 4294.62]  Let's let Dan do it.
[4294.82 --> 4297.02]  Uh, don't send in super chats.
[4297.46 --> 4299.04]  Um, don't send Twitch bits.
[4299.72 --> 4303.58]  Uh, when you throw money at your screen, we want you to get something.
[4303.78 --> 4305.48]  So go to lddstore.com.
[4305.88 --> 4308.08]  We've got a couple announcements today.
[4308.18 --> 4308.90]  Luke, pull up the thing.
[4308.94 --> 4309.50]  What the hell are you doing?
[4309.52 --> 4310.26]  We do this every week.
[4310.38 --> 4310.80]  There you go.
[4310.82 --> 4311.18]  There you go.
[4311.24 --> 4312.66]  Here's the spiel.
[4312.78 --> 4313.16]  I don't know.
[4313.24 --> 4314.12]  What do we have on this week?
[4314.48 --> 4317.06]  Uh, it's the final week for our current holiday deals.
[4317.06 --> 4320.00]  Quantities are getting low and free shipping is still going.
[4320.56 --> 4322.00]  Reminder on the shipping threshold.
[4322.00 --> 4324.24]  U S it's $150 Canada.
[4324.24 --> 4326.20]  It's 150 CAD and global.
[4326.36 --> 4328.18]  It's 275 CAD.
[4328.66 --> 4331.56]  Our holiday promotions last until December 25th.
[4331.56 --> 4332.80]  Head to LMG.
[4333.04 --> 4334.90]  GG slash holidays.
[4335.70 --> 4340.60]  Uh, also with the end of the year, we're making room for all of the awesome products launching
[4340.60 --> 4341.48]  in 2027.
[4341.48 --> 4348.10]  Check out the power outlet for many sweet deals, including some of our retired colorways and
[4348.10 --> 4352.96]  styles of apparel items that are end of life and returned and open boxed items.
[4352.96 --> 4357.78]  And just one fire truck and one environmental chamber left.
[4358.26 --> 4358.86]  Please.
[4359.02 --> 4359.26]  Yeah.
[4359.70 --> 4360.84]  Once they're gone, they're gone.
[4361.06 --> 4362.02]  Almost out of stock.
[4362.38 --> 4362.54]  Yeah.
[4362.62 --> 4363.36]  We have one.
[4363.54 --> 4364.40]  I was surprised by the red camera.
[4364.54 --> 4365.02]  That's crazy.
[4365.02 --> 4365.50]  Yeah.
[4366.04 --> 4370.66]  And so go to LMG.GG slash power outlet for those.
[4371.34 --> 4377.14]  Um, now I guess for a couple of comms, we'll go to Linus and he has to, now you do the wave.
[4378.42 --> 4379.26]  I don't know.
[4379.42 --> 4381.16]  You're supposed to cut away from me after a while.
[4381.74 --> 4382.76]  Oh, that didn't work.
[4383.64 --> 4385.48]  All the camera angles have me in the...
[4385.48 --> 4386.70]  Oh, thank goodness.
[4386.80 --> 4387.42]  My poor arm.
[4388.06 --> 4388.58]  No, it's your turn.
[4389.30 --> 4389.58]  No!
[4390.50 --> 4392.04]  I'm in control now.
[4392.46 --> 4393.74]  It's all going wrong.
[4393.80 --> 4395.36]  Whatever you do, this is a high wave.
[4395.48 --> 4397.66]  Don't say the other thing because then the show has to end.
[4398.20 --> 4398.86]  Okay, cool.
[4398.94 --> 4399.62]  Just making sure.
[4399.92 --> 4401.68]  All right, Dan, do you want to show us how...
[4401.68 --> 4401.80]  Oh, wait.
[4402.26 --> 4402.30]  Oh.
[4402.52 --> 4402.90]  No, no, no.
[4402.90 --> 4403.38]  You can continue.
[4403.46 --> 4404.32]  I don't remember this part.
[4406.46 --> 4410.66]  If you want to send a checkout message, the thing Dan talked about before, you know,
[4410.66 --> 4413.14]  they like come up down here and whatever.
[4413.32 --> 4415.30]  You just go to the store, add anything to your cart.
[4415.42 --> 4417.72]  Okay, Luke picked our precision end cap set.
[4417.90 --> 4423.22]  So there's a concave, a convex, and then a black straight end cap set for our precision
[4423.22 --> 4423.78]  screwdriver.
[4424.32 --> 4426.38]  You go ahead and go to checkout.
[4427.14 --> 4427.96]  Okay, yeah, there you go.
[4428.02 --> 4429.50]  And you can send a message into the show.
[4429.58 --> 4430.80]  It'll go to producer Dan who...
[4430.80 --> 4431.18]  No, we can't...
[4431.18 --> 4432.74]  Well, you can't wave because I already waved.
[4433.22 --> 4433.96]  Who will...
[4433.96 --> 4434.32]  Whatever.
[4434.48 --> 4435.00]  He'll carry it.
[4435.08 --> 4435.52]  We'll talk to you.
[4435.52 --> 4435.80]  Fine.
[4435.86 --> 4436.54]  Everyone's waving.
[4437.56 --> 4438.04]  Just...
[4438.04 --> 4439.72]  All right.
[4439.80 --> 4440.16]  Fine.
[4440.24 --> 4440.56]  Just...
[4440.56 --> 4441.12]  I'm over it.
[4442.34 --> 4443.44]  Buy something on the store.
[4443.54 --> 4444.14]  Send a message.
[4444.32 --> 4445.38]  Dan will read it to us.
[4445.48 --> 4446.58]  Dan, want to show them how it works?
[4447.52 --> 4447.90]  Okay.
[4448.60 --> 4449.50]  Hi, DLL.
[4449.72 --> 4452.44]  I got a surprise when a YouTube player...
[4452.44 --> 4457.46]  YouTube video about Warhammer 40K started and Linus's voice pours forth.
[4458.16 --> 4461.76]  Where is the most unexpected place AI Linus has piped up for you?
[4461.86 --> 4462.22]  What?
[4462.56 --> 4463.94]  I guess someone...
[4463.94 --> 4464.96]  There is a...
[4464.96 --> 4469.92]  40K has a lot of weird AI shorts and videos for some reason.
[4469.92 --> 4472.32]  I think the lore is so deep and so...
[4472.32 --> 4474.62]  They just like open the book and read passages from it.
[4475.00 --> 4478.22]  But I also think if they just make a ton of stuff up, nobody's gonna know.
[4478.48 --> 4478.72]  Yeah.
[4479.54 --> 4481.60]  So the hallucinations just like don't matter.
[4481.60 --> 4490.82]  The gene stealers broke off from the mechinaricus because the sweat pant stealers didn't like denim.
[4491.12 --> 4491.74]  Whoa, dude!
[4491.74 --> 4492.14]  Whoa!
[4492.28 --> 4492.48]  Whoa!
[4492.48 --> 4493.26]  That's crazy!
[4493.26 --> 4493.88]  That's crazy!
[4493.88 --> 4494.66]  So, yeah.
[4494.76 --> 4500.96]  There is a huge amount of Warhammer lore content on YouTube that is just fully AI.
[4501.14 --> 4501.78]  The whole thing.
[4502.08 --> 4504.52]  The art, the voiceover, everything.
[4505.42 --> 4506.10]  Oh, okay.
[4506.10 --> 4506.44]  Yeah.
[4506.56 --> 4507.78]  I see a thing here.
[4507.78 --> 4508.04]  The voice.
[4508.58 --> 4510.02]  AI channels are taking over.
[4510.10 --> 4513.82]  Warhammer 40K lore says major kill a year ago.
[4514.00 --> 4514.90]  That's unfortunate.
[4515.28 --> 4519.46]  Oh, and it's like, it's crazy because it's just even gotten more intense since that year
[4519.46 --> 4519.76]  ago.
[4520.40 --> 4521.30]  Yeah, that makes sense.
[4521.30 --> 4521.86]  That makes sense.
[4521.86 --> 4522.44]  Because it got really...
[4522.44 --> 4528.70]  So there was this incredible, like mind-bogglingly good animation that came out called Astartes.
[4529.66 --> 4530.48]  Oh, my God.
[4530.48 --> 4531.54]  I had never...
[4531.54 --> 4533.86]  I had zero interest in Warhammer ever.
[4534.62 --> 4536.80]  I still will never get into the figurine things.
[4537.76 --> 4538.32]  But...
[4538.32 --> 4539.62]  Looks expensive and time-consuming.
[4539.72 --> 4541.44]  They call it Warhammer 401K.
[4541.46 --> 4541.78]  So I guess not.
[4542.26 --> 4542.54]  Yeah.
[4542.78 --> 4542.98]  Yeah.
[4543.06 --> 4544.04]  So it's not going to happen.
[4544.04 --> 4549.50]  But Astartes was so incredible that I wanted to like learn more about the universe.
[4549.66 --> 4551.34]  Maybe I'll get into the books, something like that.
[4551.50 --> 4551.58]  Sure.
[4552.00 --> 4555.18]  And I started watching some Warhammer YouTube videos.
[4555.24 --> 4557.52]  And I think that happened for a lot of people.
[4557.52 --> 4561.48]  Just like how that Netflix show got a ton of people into chess.
[4561.86 --> 4565.22]  I think Astartes got a ton of people into Warhammer and the lore of Warhammer.
[4565.78 --> 4569.78]  And watching just lore videos on Warhammer became a big thing on YouTube.
[4569.78 --> 4576.42]  And I think people realized that a ton of those videos were just like an art piece kind
[4576.42 --> 4580.04]  of rotating to different art pieces and stuff with voiceover.
[4580.16 --> 4580.60]  Yeah.
[4580.68 --> 4582.58]  And they're like, wow, that's highly AI-able.
[4582.58 --> 4588.56]  So just tons of channels popped up and it's like kind of horrible and it's polluting the
[4588.56 --> 4589.24]  space like crazy.
[4590.06 --> 4591.06]  It's terrible.
[4591.30 --> 4592.38]  I do the whole thing.
[4593.00 --> 4595.08]  I like them as like background audio almost.
[4595.30 --> 4598.60]  I do the whole thing where when I load up a new one, if I don't know the channel, I'll
[4598.60 --> 4600.28]  control F space AI space.
[4600.42 --> 4602.06]  See if anyone else has noticed it.
[4602.18 --> 4604.56]  I'll listen really close, really closely.
[4604.72 --> 4609.32]  And it's a very high percentage chance that it's AI.
[4609.32 --> 4615.68]  My biggest AI disappointment recently was I was visiting a relative and another sort
[4615.68 --> 4622.18]  of almost relative kind of, it's complicated, dropped by to show off the children's book
[4622.18 --> 4623.52]  that they illustrated.
[4624.14 --> 4633.16]  And it was like a 50, 60 page children's book, like a thick boy.
[4633.16 --> 4641.26]  And yeah, a lot of AI-generated illustrations.
[4642.82 --> 4646.84]  Why anybody is printing this slop, I couldn't tell you.
[4647.32 --> 4650.52]  But my disappointment was immeasurable and my day was ruined.
[4650.80 --> 4652.16]  Dude, markets have been wrecked.
[4653.16 --> 4656.48]  I really enjoy going to like little market things.
[4656.50 --> 4657.60]  Oh, like literal markets.
[4657.60 --> 4659.36]  Like, yeah.
[4660.46 --> 4665.00]  Like bazaars, old marketplaces, Christmas markets or like, or whatever.
[4666.12 --> 4666.32]  Yeah.
[4666.50 --> 4666.68]  Yeah.
[4666.76 --> 4666.88]  Yeah.
[4666.88 --> 4667.16]  Yeah.
[4667.16 --> 4667.38]  Yeah.
[4667.98 --> 4677.10]  We went to a few this year and like half of it is just clearly like, oh, I bought 500 off
[4677.10 --> 4682.32]  these off Alibaba and I'm just going to all the different markets to flip them or clearly
[4682.32 --> 4684.32]  AI art or whatever else.
[4684.32 --> 4690.30]  And one thing that I did notice while I was there is that those booths seem to get less
[4690.30 --> 4690.74]  attention.
[4691.42 --> 4691.90]  Okay.
[4692.02 --> 4693.38]  So I think people are noticing.
[4693.50 --> 4694.28]  Maybe there's hope.
[4694.54 --> 4698.52]  The like little old lady that's literally actively knitting the things that she's selling behind
[4698.52 --> 4701.18]  the desk is still getting more attention than the other booths.
[4701.18 --> 4707.28]  Speaking of, there's been, there was a particular town in Nova Scotia or something like this Canadian
[4707.28 --> 4709.56]  town that's known for like their artisans.
[4709.90 --> 4712.84]  And these online stories have been popping up recently.
[4712.84 --> 4716.84]  It's my, it's, it's my going out of business sale.
[4716.92 --> 4717.18]  Oh yeah.
[4717.18 --> 4718.88]  Those scams are really common right now.
[4718.90 --> 4723.06]  These are my last 40 of these hand woven wicker baskets.
[4723.34 --> 4725.34]  Can you buy them from me?
[4725.50 --> 4727.48]  And it's all just AI crap.
[4727.62 --> 4728.76]  That person doesn't exist.
[4728.96 --> 4732.86]  That it's just some Alibaba garbage wicker basket.
[4732.86 --> 4738.02]  It's, and it's just, the whole thing is designed just to tug on your heartstrings and make you
[4738.02 --> 4743.12]  more likely to part with a higher amount of money for that and go fund me for like sick
[4743.12 --> 4743.88]  pets and stuff.
[4744.08 --> 4744.80]  Oh really?
[4745.00 --> 4746.08]  Oh, it's a huge thing right now.
[4746.30 --> 4747.28]  Oh, that makes sense.
[4747.36 --> 4747.50]  Yeah.
[4747.50 --> 4749.30]  Like YouTube shorts, Instagram shorts, whatever.
[4749.42 --> 4750.94]  It shows a really sick pet or we need help.
[4751.00 --> 4751.58]  We can't get them.
[4751.70 --> 4752.06]  Whatever.
[4752.62 --> 4753.66]  Got hit by a car.
[4754.16 --> 4755.24]  He's super sick.
[4755.34 --> 4755.88]  Something, whatever.
[4755.98 --> 4756.62]  Insert, whatever.
[4756.72 --> 4757.40]  Sad story.
[4757.40 --> 4761.46]  Um, there's, there's a ton of scams going on right now.
[4761.56 --> 4762.34]  It's wild.
[4763.62 --> 4764.02]  Yeah.
[4764.90 --> 4769.90]  The Warhammer stuff sucks because like, it seems like a really, really cool lore, very
[4769.90 --> 4770.92]  interesting thing.
[4770.92 --> 4773.80]  And then it's being tainted by all this AI stuff.
[4773.80 --> 4777.16]  And there's a ton of creators that you can tell.
[4777.28 --> 4778.82]  I mean, they've been going for 10 years.
[4778.82 --> 4780.02]  Like it's clearly not.
[4780.40 --> 4782.06]  Well, I mean, maybe now, who knows?
[4782.10 --> 4786.50]  Maybe they converted, but, um, at, at least one point in time, it clearly wasn't AI stuff
[4786.50 --> 4793.10]  and they are getting pushed out of business basically by this just insane wave of AI
[4793.10 --> 4793.96]  Warhammer content.
[4794.30 --> 4799.62]  Um, and then there's the markets where people who actually make things by hand are, are being
[4799.62 --> 4803.04]  pushed out, um, because you can't compete with the pricing.
[4803.52 --> 4806.60]  Um, and then there's rampant scams everywhere.
[4806.60 --> 4810.96]  It's, it's changing basically every industry to a certain degree.
[4812.14 --> 4813.18]  For the better, right?
[4813.36 --> 4813.78]  Maybe not.
[4814.02 --> 4814.90]  For the better, right?
[4814.90 --> 4818.68]  Maybe not a ton for some of them, but it is affecting basically everything.
[4819.88 --> 4820.32]  Great.
[4820.86 --> 4822.84]  How about another one about AI?
[4823.40 --> 4823.98]  Oh, cool.
[4824.24 --> 4824.80]  Oh yeah.
[4824.86 --> 4826.64]  Hi DLL, and Mary Exmus.
[4827.18 --> 4832.14]  With the rise of AI, cybersecurity is overwhelmed with new vulnerabilities that need patching.
[4832.14 --> 4837.78]  How would the hardware industry handle when AI comes to hardware vulnerabilities?
[4837.78 --> 4845.12]  I mean, hardware vulnerabilities have.
[4846.28 --> 4848.32]  Depends what you mean by hardware vulnerabilities.
[4848.32 --> 4850.34]  A lot of hardware vulnerabilities are.
[4850.44 --> 4852.34]  They're exploited by software anyway.
[4852.74 --> 4855.46]  I think of a, uh, HDCP headline topic.
[4855.84 --> 4861.08]  HDMI, uh, is quote unquote, a type of hardware thing.
[4861.08 --> 4861.52]  Yeah.
[4861.52 --> 4862.58]  Still software.
[4863.04 --> 4866.58]  Like the fridges are hardware, but they're controlled with software.
[4866.92 --> 4867.24]  Yeah.
[4867.24 --> 4874.24]  Like when I think like everything is AI, you know, AI hardware, you know, I, I would be
[4874.24 --> 4879.68]  thinking like, uh, like a, like an AI lock picker, you know, where it's just like a, like
[4879.68 --> 4881.76]  a thing that you just like stick in a thing.
[4882.14 --> 4887.12]  And then it just like, you know, looks around and basically like movie, movie, movie, mission
[4887.12 --> 4891.20]  impossible kind of, kind of level stuff where you just kind of put it in and it just kind
[4891.20 --> 4894.40]  of detects what kind of lock it is and just opens it or whatever.
[4894.40 --> 4899.08]  Like I, that's what I would think of in terms of like AI hardware.
[4899.08 --> 4903.74]  I think it's like AI red team where it hijacks a Waymo and just drives it through the side
[4903.74 --> 4904.40]  of the building.
[4905.68 --> 4906.60]  And then you're software again.
[4906.72 --> 4908.52]  And then you're running there with that software again.
[4908.78 --> 4909.10]  Big dog.
[4909.10 --> 4915.54]  His, his was a form of, uh, usage I had never thought of and definitely hardware and probably
[4915.54 --> 4916.78]  already with software.
[4917.92 --> 4919.24]  How would it get in there?
[4919.56 --> 4922.90]  But it's interacting with someone else's hardware in a hardware way.
[4923.10 --> 4923.70]  I get it.
[4923.82 --> 4924.38]  I get it.
[4924.44 --> 4924.66]  Yeah.
[4924.66 --> 4924.86]  Yeah.
[4925.42 --> 4925.66]  Yeah.
[4926.00 --> 4931.84]  A physical lock that would require a lock pick is, could not be a hardware scenario.
[4932.14 --> 4932.48]  Yeah.
[4932.80 --> 4933.06]  Yeah.
[4935.32 --> 4936.84]  That's how I'm interpreting at least.
[4936.84 --> 4938.24]  That's probably a good way to do it.
[4938.60 --> 4939.78]  That's a crazy idea.
[4939.90 --> 4942.84]  And, and again, I, I, I bet you that's real.
[4943.84 --> 4944.36]  A couple of months.
[4944.36 --> 4946.18]  I bet you it already exists.
[4946.82 --> 4947.98]  I bet somebody's done it.
[4948.52 --> 4953.18]  So, you know, the banking system is, the banking system is going to collapse because of red
[4953.18 --> 4953.42]  team.
[4955.40 --> 4955.76]  Yeah.
[4956.24 --> 4956.64]  Nice.
[4956.84 --> 4957.24]  Interesting.
[4958.24 --> 4960.32]  It's going to, it's going to be a fun year.
[4960.38 --> 4960.62]  Interesting.
[4960.78 --> 4961.02]  Cool.
[4961.10 --> 4961.48]  Let's go.
[4961.66 --> 4961.88]  Yeah.
[4962.42 --> 4965.26]  Uh, up next, I guess there's more topics if you want.
[4970.22 --> 4973.26]  Um, yeah, let's, let's do a couple more topics here.
[4973.26 --> 4973.98]  I'm sad.
[4974.06 --> 4974.98]  Let's find a fun topic.
[4976.24 --> 4977.40]  Oh, wait.
[4978.06 --> 4979.52]  Why was this one crossed off?
[4979.88 --> 4980.22]  Which one?
[4980.82 --> 4982.44]  The one at the very top of the rapid fire.
[4984.48 --> 4984.92]  Cool.
[4985.72 --> 4992.18]  YouTube is being forced to pay back premium users after they raised the price without
[4992.18 --> 4992.64]  permission.
[4993.06 --> 4993.66]  Ah, yes.
[4993.66 --> 4997.88]  In November of 2023, Google increased the price of YouTube premium.
[4998.16 --> 4998.72]  No, I did this.
[4998.84 --> 4999.28]  I did this whole topic.
[4999.28 --> 4999.44]  You did?
[4999.62 --> 4999.76]  Yeah.
[4999.96 --> 5002.42]  Oh, but did I just like completely space on it?
[5002.52 --> 5003.58]  I ended with, thanks Poland.
[5003.96 --> 5005.22]  I definitely did that whole thing.
[5005.22 --> 5005.72]  Oh, cool.
[5006.10 --> 5006.98]  You might've been doing something.
[5007.04 --> 5007.32]  All right.
[5007.32 --> 5008.12]  Gaslighting both of us.
[5008.12 --> 5008.30]  Thanks.
[5008.30 --> 5012.92]  Apple is hitting pause on always listening features due to community feedback.
[5013.60 --> 5019.14]  Apple is delaying the rollout of its new Apple Watch AI features, Siri recap and live rewind,
[5019.14 --> 5022.62]  which are designed to capture and summarize conversations.
[5023.02 --> 5024.80]  We talked about this a little while ago.
[5025.20 --> 5029.32]  Journalists testing the feature have raised privacy concerns with reports of watches picking
[5029.32 --> 5035.22]  up strangers conversations from nearby and summarizing chats that the users were not a part of.
[5035.76 --> 5041.48]  Apple directly cites consumer and community feedback as a reason for the delay, though
[5041.48 --> 5045.98]  it doesn't specifically say that the privacy concerns were the reason.
[5046.48 --> 5047.80]  Apple is not scrapping the features.
[5047.80 --> 5052.74]  They will remain available to developers and to beta testers while Apple works on improvements
[5052.74 --> 5054.96]  before a wider release.
[5055.06 --> 5057.64]  Man, I was pretty happy about this until I got to the last line.
[5057.64 --> 5060.06]  And so we're just we're still doing it.
[5060.58 --> 5060.98]  Yeah.
[5061.06 --> 5063.18]  And it's still out there right now.
[5063.18 --> 5068.08]  So anyone wearing an Apple watch who happens to have a developer account, which, by the
[5068.08 --> 5072.38]  way, is not that hard to get, could have their watch just always on, always listening,
[5072.64 --> 5074.92]  summarizing your conversations nearby.
[5075.76 --> 5077.32]  The microphones are everywhere.
[5079.74 --> 5081.26]  Big Apple is listening.
[5082.54 --> 5087.18]  Man, it's so funny because like it's always the ones you most expect.
[5087.64 --> 5090.78]  And then also the ones you least expect.
[5091.00 --> 5092.04]  It's just everyone.
[5092.30 --> 5092.40]  Right.
[5092.46 --> 5093.62]  Like Apple's whole thing.
[5093.76 --> 5095.04]  Blah, blah, blah.
[5095.36 --> 5095.76]  Privacy.
[5095.90 --> 5097.66]  Blah, blah, blah, blah, blah, blah, blah.
[5097.78 --> 5098.20]  Privacy.
[5098.32 --> 5098.88]  Blah, blah, blah.
[5099.32 --> 5105.08]  And and, you know, meanwhile, you've got everyone else that's like, yeah, yeah, I'll take all
[5105.08 --> 5107.26]  your shit and like, you know, use it to market to you.
[5107.54 --> 5109.76]  But they're just like they're just both.
[5110.16 --> 5112.08]  They're just both listening to everything.
[5112.18 --> 5113.42]  Everyone's listening to everything.
[5114.18 --> 5115.44]  You know what doesn't listen to you?
[5115.78 --> 5116.58]  These headphones.
[5117.48 --> 5118.22]  Coming soon.
[5118.58 --> 5120.24]  LMG.GG slash headphones.
[5121.00 --> 5121.76]  They could, though.
[5121.92 --> 5122.44]  They could.
[5122.56 --> 5123.50]  They will have a mic.
[5123.58 --> 5125.34]  But you would have to decide what it does.
[5125.38 --> 5126.20]  Even without the mic.
[5126.30 --> 5128.38]  It just has a it just has an audio jack.
[5128.48 --> 5129.74]  Every speaker is a mic and every mic.
[5129.78 --> 5130.46]  I mean, OK.
[5130.60 --> 5131.84]  Yeah, yeah, yeah, yeah, yeah, yeah.
[5131.84 --> 5134.60]  But you'd have to hook it up to something that would do that.
[5134.74 --> 5135.80]  Yeah, but then it would listen to you.
[5135.84 --> 5137.60]  You would have to make it listen to you.
[5137.60 --> 5141.78]  You don't have to have a developer account on your watch.
[5142.00 --> 5144.42]  You don't have to turn your headphones into a microphone.
[5145.16 --> 5146.86]  You know, consumer choice.
[5147.02 --> 5147.82]  Consumer choice.
[5147.82 --> 5148.70]  Consumer choice.
[5152.20 --> 5153.16]  Oh, man.
[5153.40 --> 5153.64]  OK.
[5153.80 --> 5154.10]  All right.
[5154.14 --> 5159.72]  Let's let's shift to talking about how things are going for our whole infrastructure migration.
[5160.94 --> 5161.26]  What?
[5161.78 --> 5162.06]  Yeah.
[5162.50 --> 5163.10]  Well, OK.
[5163.10 --> 5167.14]  The thing that precipitated this, I guess I should I've gotten ahead of us a little bit.
[5167.56 --> 5174.58]  Wikipedia is owner says their hardware costs have tripled in one year, pushing 13 million
[5174.58 --> 5179.04]  and that AI bots and scrapers are putting a big strain on its servers.
[5179.04 --> 5185.02]  So the Wikimedia Foundation runs Wikipedia and its other projects on about 2,500 servers
[5185.02 --> 5188.42]  that it owns instead of renting cloud capacity.
[5188.42 --> 5193.96]  It said in a December 11th blog post that the hardware for them cost four to five million
[5193.96 --> 5200.08]  dollars a year and will cost 13 million this fiscal year because it's now competing with
[5200.08 --> 5203.72]  AI data centers for RAM, storage and GPUs.
[5203.94 --> 5210.08]  The foundation says that bot and scraper traffic is also straining those servers and it still
[5210.08 --> 5213.60]  sees spikes of automated traffic after improving its filtering.
[5213.60 --> 5220.92]  It has bought more hardware tools such as the AI source verifier that oh, sorry, in bulk.
[5221.06 --> 5225.40]  It has bought more hardware in bulk ahead of further price increases and it plans to keep
[5225.40 --> 5230.06]  some older servers running for longer, but it expects the bill to keep rising as it buys
[5230.06 --> 5235.54]  GPUs for its own self-hosted AI tools such as the AI source verifier that volunteers have
[5235.54 --> 5235.98]  tested.
[5235.98 --> 5243.60]  Are they in other people's like colo center kind of deal or do they have their own stuff?
[5243.72 --> 5244.96]  I actually don't know.
[5245.06 --> 5248.46]  I'm not sure how the infrastructure for that could be a fun video.
[5248.64 --> 5254.42]  That would be I would I would love to see the you know, the guts of Wikipedia.
[5255.26 --> 5256.48]  I'd be super down.
[5256.56 --> 5260.36]  That would be that would be well worth traveling somewhere to go and check out.
[5260.36 --> 5262.08]  Yeah.
[5263.58 --> 5269.68]  It's just a USB drive plugged into Sun Microsystems switch in a closet somewhere.
[5269.88 --> 5271.86]  I bet it's way cooler than that.
[5271.92 --> 5273.18]  I bet it's amazing.
[5273.18 --> 5280.68]  And now would probably be like a good time for them to talk about it because I'm assuming
[5280.68 --> 5285.18]  if I know anything about Wikipedia, they're going to want to raise some moolah to help
[5285.18 --> 5286.22]  deal with this situation.
[5286.46 --> 5286.62]  Yeah.
[5286.70 --> 5288.76]  I mean, they would probably increase attention.
[5288.76 --> 5291.82]  I don't think they're saying that they don't have enough money to pay for it.
[5291.88 --> 5292.48]  They do.
[5292.60 --> 5293.52]  They got money.
[5293.68 --> 5294.14]  They definitely.
[5294.20 --> 5295.30]  They definitely got money.
[5295.38 --> 5297.34]  But they also do really like fundraising.
[5297.76 --> 5298.02]  Yep.
[5298.36 --> 5299.66]  And they bring attention to this situation.
[5299.66 --> 5301.22]  Do legitimately need money.
[5301.28 --> 5301.84]  They need money.
[5301.84 --> 5303.16]  To keep doing the money.
[5303.28 --> 5304.66]  That is a lot of things that they do.
[5304.80 --> 5307.70]  $13 million in infrastructure is crazy.
[5307.88 --> 5308.08]  Yeah.
[5308.48 --> 5309.00]  But like.
[5309.68 --> 5311.68]  I mean, if they need it, they need it.
[5311.72 --> 5317.72]  I'd rather them have their $13 million to buy infrastructure than not have Wikipedia at this
[5317.72 --> 5317.92]  point.
[5317.92 --> 5318.36]  Yeah.
[5318.62 --> 5319.32]  So you had questions?
[5320.14 --> 5320.58]  Yeah.
[5320.64 --> 5323.44]  I was just wondering how our, how our colo move is going.
[5323.44 --> 5325.92]  I mean, we're, we're working on a Friday as you know.
[5326.92 --> 5328.36]  So it's going.
[5328.88 --> 5330.36]  More and more stuff is moving over.
[5330.46 --> 5332.04]  More and more stuff is being activated over there.
[5332.86 --> 5335.96]  We are pushing against deadlines.
[5336.10 --> 5338.56]  There was a bit of a, bit of a delay at the beginning of the project.
[5338.56 --> 5340.16]  So we're, we're even tighter.
[5340.26 --> 5340.70]  What'd you call me?
[5340.70 --> 5341.14]  Deadlines.
[5341.14 --> 5346.58]  There were even tighter deadlines than we had originally thought.
[5347.02 --> 5349.72]  AJ was able to save us a bunch of money in a few different areas.
[5349.72 --> 5354.60]  So we, we used some of that money savings to buy ourselves a little bit more time.
[5354.60 --> 5361.10]  Um, not necessarily because we couldn't hit that deadline, but because we thought it would
[5361.10 --> 5363.74]  be safer to not hit that deadline with everything.
[5363.74 --> 5364.26]  There you go.
[5364.42 --> 5367.12]  Um, this is your crown vague post King.
[5367.12 --> 5369.22]  Is it vague?
[5369.56 --> 5369.92]  Yeah.
[5370.06 --> 5371.40]  I have no idea what you're talking about.
[5371.90 --> 5375.34]  Uh, so like moving over different things from OVH.
[5375.44 --> 5375.66]  Yeah.
[5375.66 --> 5379.20]  Instead of moving all of it at once, we moved part of it at once.
[5379.38 --> 5379.44]  Right.
[5379.58 --> 5384.12]  So that we could reduce potential impact because if we shut off a bunch of things at OVH, we
[5384.12 --> 5385.04]  couldn't fall back.
[5385.18 --> 5385.52]  Right.
[5385.82 --> 5390.40]  Uh, so we retained more of the stuff at OVH than we had originally planned for.
[5390.62 --> 5397.06]  And I think you said offline before that, um, some, some other stuff like there were
[5397.06 --> 5402.34]  some services and stuff that we might've had to renew for like multi-year contracts, but
[5402.34 --> 5406.10]  then we've tried to go month to month with them or something like that in order to buy
[5406.10 --> 5407.08]  ourselves a bit more time.
[5407.24 --> 5407.36]  Yeah.
[5407.48 --> 5410.66]  So that's effectively what I'm talking about with retaining some of it there.
[5410.74 --> 5415.38]  We didn't retain anything there that had to sign year plus long contact contracts.
[5415.52 --> 5420.14]  Uh, but we did, we did increase like when you go to a month to month contract, the price
[5420.14 --> 5422.90]  per effective month goes way up.
[5422.98 --> 5423.42]  Yeah.
[5423.46 --> 5425.72]  So like that was a part of the cost involved.
[5425.72 --> 5429.48]  Was this anything to do with why the forum was down earlier in the show?
[5429.62 --> 5429.88]  Oh yeah.
[5430.12 --> 5430.38]  Okay.
[5431.04 --> 5431.28]  Yeah.
[5431.70 --> 5431.98]  Okay.
[5432.02 --> 5435.10]  So they're like literally moving stuff now.
[5435.34 --> 5435.56]  Yeah.
[5436.18 --> 5436.44]  Okay.
[5436.48 --> 5437.28]  How close are we?
[5438.50 --> 5439.92]  Uh, it's not like you and me.
[5439.98 --> 5442.32]  We're very close, but it depends.
[5442.50 --> 5443.40]  It depends.
[5443.56 --> 5445.98]  And this is going to be an annoying, very annoying answer.
[5446.12 --> 5447.70]  I just want to say, I understand that.
[5447.78 --> 5449.72]  Uh, it depends where you draw the goalposts.
[5450.32 --> 5450.72]  Right.
[5450.72 --> 5452.42]  On some things we're already over the line.
[5452.42 --> 5453.10]  Right.
[5453.40 --> 5455.72]  Like we are, we are done migration of some stuff.
[5455.90 --> 5455.98]  Right.
[5456.02 --> 5456.42]  Like what?
[5457.04 --> 5458.04]  Uh, transcoding.
[5458.14 --> 5458.98]  I already told you that one.
[5459.18 --> 5459.38]  Ducks.
[5459.48 --> 5460.64]  Some other small services.
[5461.38 --> 5469.86]  Um, we're trying to get it done before or well, we're trying to get this current stage
[5469.86 --> 5473.18]  of it done before people want to go on Christmas holidays, which is why we're doing a bunch
[5473.18 --> 5473.84]  of stuff on a Friday.
[5474.00 --> 5474.66]  Oh, I see.
[5474.86 --> 5475.20]  I see.
[5475.20 --> 5475.96]  Um, okay.
[5476.36 --> 5479.22]  But there will be more work when we come back in the new year.
[5479.66 --> 5489.72]  Um, right now, a lot of storage is not planned to move because we're trying to keep the upfront
[5489.72 --> 5494.76]  cost relatively low for this project and we would have to buy storage right now.
[5494.76 --> 5495.02]  Yeah.
[5495.02 --> 5498.38]  I noticed that we like do not have any storage.
[5498.56 --> 5498.80]  Yeah.
[5499.06 --> 5499.70]  It's bad.
[5499.70 --> 5500.14]  Yeah.
[5500.40 --> 5506.76]  Like I was, I finally wanted to do the buddy server for people, uh, who work here to just
[5506.76 --> 5511.98]  like have a, an ad LMG buddy target to, to back up their hex OS or whatever.
[5512.30 --> 5516.80]  I've been, I've wanted to do that project basically since funding hex OS, which is, I didn't realize
[5516.80 --> 5517.18]  this so long.
[5517.20 --> 5518.32]  It was like three years ago or something.
[5518.84 --> 5524.04]  Um, and I was, I was picking through the scraps in inventory.
[5524.04 --> 5527.28]  I was like, holy crap, we don't have any hard drives.
[5527.28 --> 5531.22]  And then I was picking through the scraps that like server parts deals.
[5531.40 --> 5535.58]  And I was like, holy crap, hard drives are really expensive right now.
[5535.94 --> 5536.64]  This is not good.
[5537.12 --> 5543.96]  However, it does look like the wheels are starting to fall off the, the AI build out bus a little
[5543.96 --> 5544.22]  bit.
[5544.34 --> 5547.16]  I do think storage is going to be a bit more delayed.
[5547.66 --> 5550.40]  I think that they're still going to need lots and lots of storage.
[5550.86 --> 5551.26]  Sorry.
[5551.34 --> 5552.44]  Jonathan's talking full point.
[5552.44 --> 5552.58]  Yeah.
[5552.62 --> 5555.64]  This is like, this is why I was kind of being a little bit vague.
[5555.64 --> 5557.44]  He's like, I don't know if any of this is going to mean anything.
[5557.92 --> 5561.00]  Um, John has said big labs databases are moved to van three.
[5561.16 --> 5562.70]  Van three is the place that we're at.
[5562.96 --> 5566.74]  Um, ECK click house, big Loki and other databases are moved over.
[5568.18 --> 5569.08]  Was that helpful?
[5569.28 --> 5569.84]  Yeah, actually.
[5570.00 --> 5570.44]  Was it?
[5570.86 --> 5571.06]  Yeah.
[5571.06 --> 5571.84]  I don't believe you at all.
[5571.98 --> 5575.44]  Well, it means that I believe you're doing stuff because you used more specific.
[5575.62 --> 5578.50]  It's just like when you're, it's like, you ask your kids, like, you know, what were
[5578.50 --> 5580.24]  you doing while I was, while I was out tonight?
[5580.24 --> 5581.22]  And they're like, I was doing stuff.
[5582.04 --> 5582.70]  It's like, oh yeah.
[5582.70 --> 5583.40]  Are you done the stuff?
[5583.40 --> 5583.56]  Yeah.
[5583.58 --> 5584.56]  I'm done some of the stuff.
[5584.66 --> 5586.28]  I'm like less done some of the other stuff.
[5586.48 --> 5587.00]  It's like, what does that mean?
[5587.02 --> 5587.52]  It means nothing.
[5587.60 --> 5589.26]  But if they tell me like, oh yeah, I did my physics.
[5589.56 --> 5592.84]  I did my physics jumbledee assignment.
[5593.14 --> 5593.52]  I did this.
[5593.64 --> 5593.90]  I did that.
[5593.90 --> 5595.90]  It sounds more credible.
[5596.14 --> 5598.28]  I please do.
[5598.40 --> 5602.40]  I tried to tell, I tried to help my daughter with long division like the other, the other
[5602.40 --> 5602.68]  week.
[5602.74 --> 5604.62]  And I was like, I had to reteach myself how to do it.
[5604.64 --> 5609.44]  I was like, like fundamentally I understand the concept obviously, but like, I don't remember
[5609.44 --> 5615.08]  the details of like, where do you draw the like, the like carryover thing to organize
[5615.08 --> 5615.40]  it?
[5615.44 --> 5616.92]  Like, how do I teach her how to do it?
[5616.94 --> 5617.72]  I didn't remember.
[5618.12 --> 5618.32]  Yeah.
[5618.48 --> 5619.10]  That makes sense.
[5619.44 --> 5623.90]  Like, if you think I, if you think I can help my son with his math, get real.
[5624.02 --> 5627.78]  But I think you would understand like, Hey, I'm working on this physics project.
[5627.92 --> 5628.18]  Really?
[5628.46 --> 5629.08]  Oh, sorry.
[5629.12 --> 5630.62]  I thought you were going to say understand his math.
[5630.62 --> 5634.70]  And I was like, nah, no, no, he's doing like challenge level math.
[5635.00 --> 5638.62]  And I did not do well in calculus.
[5639.40 --> 5643.26]  I literally can't explain it to you because I don't understand it.
[5644.88 --> 5645.60]  It's math.
[5645.70 --> 5646.72]  That's too hard for me.
[5646.84 --> 5647.38]  But it's physics.
[5647.50 --> 5648.58]  So it's generally applied.
[5648.74 --> 5649.28]  So like what?
[5650.06 --> 5653.38]  Oh, none of my, none of my kids are old enough to have physics class anyway.
[5653.46 --> 5654.46]  I was just giving an example.
[5654.84 --> 5655.20]  Yeah.
[5655.26 --> 5655.46]  Okay.
[5655.62 --> 5655.88]  Sure.
[5656.86 --> 5657.22]  Yeah.
[5657.22 --> 5658.78]  They're just like, yeah, I practice my piano.
[5658.78 --> 5659.42]  I'm like, uh-huh.
[5659.42 --> 5663.42]  They're like, oh, I, you know, I'm almost done memorizing Claire de Lune.
[5663.54 --> 5665.78]  Like that means more to me because you're getting specific.
[5666.26 --> 5667.88]  That's, it's just, it's just, it's parenting.
[5668.18 --> 5670.32]  It's parenting and management 101.
[5670.68 --> 5674.18]  If someone is vague on the details, they probably aren't doing anything.
[5675.42 --> 5681.80]  It's, it's the, it takes a really skilled liar to give you like very specific details,
[5681.80 --> 5687.20]  like really quickly that hold up to even like the tiniest amount of scrutiny.
[5687.20 --> 5692.06]  So it's, it's, it's a pretty easy way to just like filter out most of the garbage.
[5692.36 --> 5692.76]  Sure.
[5694.46 --> 5696.16]  I'm just saying, I believe you're doing work.
[5696.28 --> 5696.70]  That's all.
[5697.20 --> 5697.48]  That's all.
[5697.54 --> 5698.40]  Don't take it the wrong way.
[5698.88 --> 5699.40]  No, it's fine.
[5699.48 --> 5699.66]  Yeah.
[5700.00 --> 5700.48]  It's fine.
[5700.66 --> 5701.06]  Don't be mad.
[5701.08 --> 5701.76]  I just didn't think.
[5701.88 --> 5702.28]  Don't be mad.
[5702.32 --> 5703.12]  It's not that deep, bro.
[5703.12 --> 5711.78]  That has become such a, just like, yeah, I'm a fucking piece of garbage human being.
[5712.08 --> 5713.78]  And I, it's not that deep.
[5713.94 --> 5714.10]  Yeah.
[5714.38 --> 5714.76]  Yeah.
[5714.86 --> 5715.80]  I kind of like it sometimes.
[5715.92 --> 5717.26]  No, it's dude.
[5717.34 --> 5724.42]  It's one of the most infuriating things that you can say or hear just it's, it's so dismissive.
[5724.42 --> 5726.94]  It is so utterly disrespectful.
[5727.26 --> 5728.62]  It's brutal.
[5728.80 --> 5729.16]  Nice.
[5729.32 --> 5729.86]  It's brutal.
[5730.06 --> 5730.70]  It's good to know.
[5730.84 --> 5731.04]  Yeah.
[5731.48 --> 5733.14]  It even has more power now.
[5734.26 --> 5735.04]  It's fantastic.
[5735.04 --> 5735.64]  It's not that deep.
[5738.28 --> 5739.98]  See, it's pretty good sometimes.
[5746.02 --> 5747.76]  Yeah, but it's going pretty okay.
[5748.00 --> 5752.02]  More people are using some of the local LM stuff.
[5752.52 --> 5752.68]  Yeah.
[5752.96 --> 5753.42]  The labs is set up.
[5753.58 --> 5755.28]  We'll probably do a video on that.
[5755.40 --> 5756.00]  Oh, definitely.
[5756.00 --> 5758.72]  There'll be lots of local AI videos coming.
[5759.00 --> 5764.06]  I want to do one on its, like, basically its current state before we start potentially
[5764.06 --> 5765.04]  doing colo stuff.
[5765.04 --> 5770.56]  Because right now it is there and useful and not coloified yet.
[5770.56 --> 5770.92]  Right.
[5771.06 --> 5774.76]  So I think it would be cool for people to see where it's at so that if we do another video
[5774.76 --> 5777.16]  down the line, they can see kind of how it evolved internally.
[5778.54 --> 5779.96]  I saw a really cool demo.
[5780.48 --> 5781.96]  Was it this morning or yesterday?
[5781.96 --> 5785.42]  They showed me the AI overclocking setup.
[5786.02 --> 5788.10]  So I asked a little while ago.
[5788.24 --> 5790.12]  It was actually after the last time Spleve was here.
[5790.20 --> 5796.74]  I was like, look, as fascinating as it is as a human to sit and dial in every stupid RAM
[5796.74 --> 5800.10]  timing or whatever, not acknowledging that.
[5801.70 --> 5807.48]  It's really boring, you know, to go and, like, change one setting and then go run a benchmark
[5807.48 --> 5809.64]  and then go change another setting and go run a benchmark.
[5809.82 --> 5810.72]  Oh, no, it crashed.
[5810.82 --> 5811.54]  Reset CMOS.
[5811.62 --> 5812.74]  Put everything back the way it was.
[5812.80 --> 5813.48]  Go run a benchmark.
[5813.80 --> 5817.92]  That's a pretty crap thing to spend your life doing.
[5817.92 --> 5825.22]  This feels like the sort of thing that some AI could just do for me, document all of its
[5825.22 --> 5827.48]  results and just, like, make my computer faster.
[5828.00 --> 5835.96]  So they set up, they basically gave an LLM or they gave an agent access to, like, a network
[5835.96 --> 5838.76]  KVM so that it can do any keyboard mouse.
[5839.24 --> 5843.60]  It can even do, like, update a new firmware to the motherboard.
[5843.60 --> 5847.34]  Like, it can do literally anything to the system, including rebooting it.
[5847.86 --> 5851.90]  And then I asked them to, the one feature that I asked them to add was the ability to
[5851.90 --> 5853.40]  clear CMOS as well.
[5853.58 --> 5858.32]  So now it could basically do everything to do with overclocking a computer and we're just
[5858.32 --> 5862.70]  going to, like, sick it on a machine and just be like, okay, make it go faster.
[5863.22 --> 5866.90]  And it's running DeepSeek 4.1 right now, I think.
[5867.08 --> 5871.56]  And it looks like the results are pretty cool.
[5871.56 --> 5873.72]  There, that's my story.
[5877.10 --> 5880.06]  What are we supposed to be doing right now?
[5883.24 --> 5884.00]  Oh.
[5885.40 --> 5892.12]  Let's do, let's talk about EA merging with Saudi Arabia's Savvy Games Group.
[5892.14 --> 5895.14]  This, I don't understand how this is a topic.
[5895.40 --> 5897.28]  To create Savvy Entertainment.
[5897.90 --> 5898.92]  Didn't we all know?
[5898.92 --> 5902.32]  It's just, it's just funny how fast it happened.
[5903.42 --> 5911.72]  How quickly the EA acquisition turned into EA is just a sub-brand of some, like, crapware
[5911.72 --> 5914.56]  thing that, I mean, good luck with all of this.
[5914.56 --> 5921.76]  So if you were wondering what the business structure of this is going to be, EA will still exist
[5921.76 --> 5927.60]  inside Savvy Entertainment, where it will keep its own creative identity and run its own
[5927.60 --> 5932.90]  operations within the governance rules that apply to it, according to the December 16th
[5932.90 --> 5935.68]  announcement from Saudi Arabia's Public Investment Fund.
[5935.68 --> 5940.96]  Andrew Wilson will stay on as EA's CEO and also become CEO of Savvy Entertainment.
[5941.66 --> 5946.26]  And EA's finance chief, Stuart Canfield, will hold that job at both companies.
[5946.92 --> 5952.24]  The fund is turning Savvy Games Group, the games business it started in 2021, into Savvy
[5952.24 --> 5952.70]  Entertainment.
[5953.26 --> 5960.10]  That business already owns the esports organizer ESL Faceit Group and Scopely, the mobile publisher
[5960.10 --> 5963.00]  behind Monopoly Go and Pokemon Go.
[5963.74 --> 5968.96]  EA will add Madden, The Sims, Battlefield, and EA Sports FC to those games.
[5969.50 --> 5973.06]  The fund says putting the companies together will let them do business with each other's
[5973.06 --> 5974.40]  franchises and technology.
[5974.92 --> 5980.16]  It describes adding EA as a proposed reorganization that will happen in phases as regulatory and
[5980.16 --> 5981.00]  legal steps are cleared.
[5981.00 --> 5982.00]  Yeah.
[5982.00 --> 5990.40]  The fund has owned more than 93% of EA since August, when it and two partners, Silver Lake
[5990.40 --> 5993.34]  and Affinity Partners, completed a $55 billion buyout.
[5993.58 --> 5996.80]  The buyout left EA with about $18 billion in debt.
[5997.46 --> 6001.50]  In October, EA shut down BioWare and cut about 400 jobs across the company.
[6002.08 --> 6007.32]  Variety reports that the two partners' investments in EA are not affected by the reorganization.
[6007.32 --> 6014.34]  Why does so much financial engineering need to be done for this?
[6014.40 --> 6021.70]  How does a company that prints money with their soccer stuff end up with $18 billion in debt
[6021.70 --> 6022.76]  after being acquired?
[6023.58 --> 6024.64]  That's insane.
[6025.78 --> 6026.58]  I think it's just an excuse.
[6026.72 --> 6027.48]  It's shifting debt.
[6027.66 --> 6030.86]  It's giving a reason to dump 400 jobs.
[6031.14 --> 6032.78]  It's all tools.
[6033.06 --> 6033.82]  I'm tired, boss.
[6034.18 --> 6034.70]  Yeah, me too.
[6035.10 --> 6035.78]  It's just all tools.
[6035.78 --> 6043.60]  Hey, speaking of tired, OpenAI's Astra, now GPT 6.3 Astra apparently reconstructed shredded
[6043.60 --> 6046.76]  documents raising concerns about AI surveillance.
[6046.90 --> 6048.90]  That makes a lot of sense to me that it would be good at that.
[6049.10 --> 6049.44]  Yeah.
[6050.20 --> 6056.98]  OpenAI released GPT 6.3 Astra on December 11th and said it takes in motion and sound directly.
[6056.98 --> 6070.70]  The clip that took off came from Thijs Simonian, a Stanford student and former OpenAI intern who said Astra rebuilt four cross-cut shredded documents in 20 minutes.
[6071.28 --> 6078.56]  He has since told The Verge that the 20 minutes left out about an hour and a half of laying the scraps out by hand so he could scan both sides with his phone.
[6078.56 --> 6108.54]  Okay, fair enough.
[6108.54 --> 6108.80]  Crazy.
[6108.80 --> 6108.84]  Crazy.
[6108.84 --> 6108.94]  Crazy.
[6108.94 --> 6112.16]  So we just have a video of someone going like this.
[6112.82 --> 6115.36]  But you have the audio of the tones.
[6115.94 --> 6124.92]  No, not tones because no pin enters like a tone tone, but you can hear like when the tap is hitting and then you can like see where the position is.
[6124.98 --> 6126.38]  So it's figuring that out.
[6127.02 --> 6130.44]  The Verge's Robert Hart tried three of the viral tests himself.
[6130.44 --> 6134.68]  Reading handwriting from pen movement worked at Astra's high effort setting.
[6134.84 --> 6135.12]  Yikes.
[6135.58 --> 6137.60]  But lip reading and passcode guessing failed.
[6138.02 --> 6143.56]  A separate analysis of the Reddit typing clip found that Astra was leaning mostly on the sound and struggled with random characters.
[6144.18 --> 6146.28]  OpenAI didn't respond to The Verge's request for comment.
[6146.34 --> 6149.20]  Oh, I didn't mention that one because that one wasn't in my nose.
[6149.20 --> 6157.00]  But like seeing only the like like here seeing only this and not seeing the keyboard and knowing what you were typing.
[6157.20 --> 6157.76]  Yes.
[6158.96 --> 6165.28]  That's already been a thing for quite a while just from like the slightly different tones of the different keys on your keyboard.
[6165.28 --> 6169.72]  But just anyone being able to do it, like so many things we've talked about.
[6170.02 --> 6170.74]  It's the accessibility.
[6171.00 --> 6171.66]  It's the accessibility.
[6171.92 --> 6174.08]  The fact that just anyone can do that.
[6174.14 --> 6184.50]  Some random kid can get a tiny spy camera thing and record clips and then hand it to this and have it do malicious things with it.
[6184.70 --> 6184.90]  Yep.
[6185.22 --> 6185.42]  Yeah.
[6187.32 --> 6188.96]  Time to do our flow plane announcements.
[6189.58 --> 6193.74]  The long awaited hour long China vlog is live.
[6193.74 --> 6197.54]  We filmed five videos in six days.
[6198.08 --> 6200.48]  Technically seven days if you count the travel time.
[6200.54 --> 6201.70]  But it was pretty crazy.
[6201.86 --> 6208.60]  Here's our I go to 42 seconds, he says, to see the the itinerary.
[6208.76 --> 6209.20]  Oh, OK.
[6209.88 --> 6210.42]  Sure.
[6210.74 --> 6211.04]  Oh, wow.
[6211.10 --> 6212.70]  People are people are loving this vlog.
[6213.26 --> 6214.36]  100 percent like ratio.
[6215.42 --> 6218.40]  Fortunately, I was sick as a dog this week.
[6218.48 --> 6219.18]  So I went into the.
[6220.02 --> 6221.26]  Dude, I saw it.
[6221.26 --> 6221.80]  I was just.
[6223.74 --> 6224.82]  Excuse me.
[6224.90 --> 6225.58]  What is this?
[6226.48 --> 6227.54]  This is our itinerary.
[6227.90 --> 6231.28]  It starts with the longest travel day that I can remember.
[6231.28 --> 6237.64]  So we took off a little bit after midnight on Friday.
[6238.44 --> 6239.36]  And what was it?
[6239.38 --> 6240.18]  A 13 hour flight?
[6240.34 --> 6241.36]  13 or 16 like that.
[6241.48 --> 6242.18]  It wasn't 16.
[6242.42 --> 6242.66]  OK.
[6242.78 --> 6243.84]  Well, it's always 14 then.
[6244.64 --> 6244.94]  Sure.
[6245.12 --> 6245.58]  Whatever.
[6245.72 --> 6246.24]  Semi math.
[6246.24 --> 6256.86]  And then from there we had like a honestly a short layover sounds, you know, better because
[6256.86 --> 6261.98]  it's doesn't extend your travel day by as much, but it adds stress to it.
[6261.98 --> 6265.06]  So it was a short layover about an hour and a half.
[6265.06 --> 6265.38]  Yeah.
[6265.38 --> 6269.70]  It adds stress because three people not getting names forgot to do the entry visa.
[6270.04 --> 6270.24]  Yeah.
[6270.36 --> 6270.88]  And it was late.
[6271.12 --> 6271.36]  Yeah.
[6271.48 --> 6274.34]  And then somebody lost their passport.
[6274.62 --> 6274.82]  Yeah.
[6275.40 --> 6281.34]  So we had a short layover where I had to like go scout out ahead because I was the only one
[6281.34 --> 6285.48]  who got through and figure out like where the heck it is that we're supposed to be going.
[6285.62 --> 6290.18]  So including the like hour and a half early I show up for the airport, we're at like what
[6290.18 --> 6291.16]  14 and a half.
[6291.24 --> 6293.12]  So we're at 15 hours plus another.
[6293.54 --> 6295.52]  So we're 16 and a half hours for this layover.
[6295.62 --> 6296.42]  We're like scooting around.
[6296.48 --> 6297.30]  There's no time to eat.
[6297.66 --> 6299.36]  Then we have another three hour flight.
[6299.36 --> 6301.46]  So we're at 19 and a half hours.
[6301.46 --> 6304.98]  And now we have a two hour, 15 minute drive.
[6305.10 --> 6311.32]  So we're at like over 21 hours, like nearly 22 hours of total travel by the time.
[6311.48 --> 6313.78]  We actually get to a place that we're going.
[6314.06 --> 6317.02]  Fortunately, I was sick as a dog this week.
[6317.04 --> 6318.84]  So I went into the flight exhausted.
[6318.98 --> 6320.92]  I slept like 11 hours on that first flight.
[6321.26 --> 6325.92]  So anyway, actually, it's an hour long vlog that people are apparently loving.
[6326.44 --> 6327.72]  It's very raw.
[6328.62 --> 6332.76]  Involves a lot of, I don't know, we ended up at Pizza Hut at some point.
[6332.96 --> 6334.52]  Just just filming stuff.
[6334.62 --> 6335.98]  Just Sammy whipping out the camera.
[6336.66 --> 6337.34]  It's good times.
[6337.70 --> 6338.10]  Yeah.
[6338.20 --> 6338.60]  A lot of fun.
[6338.64 --> 6340.52]  I might actually have to like watch that.
[6340.52 --> 6344.94]  Normally, I wouldn't watch an hour long vlog of a trip that I was on.
[6346.14 --> 6350.52]  But it was such a blur that I didn't even remember how long that flight was.
[6350.58 --> 6352.18]  I didn't even remember it was a long flight.
[6352.28 --> 6352.98]  Like the whole thing.
[6353.20 --> 6354.60]  We would get up in the morning.
[6354.90 --> 6359.66]  I heard you guys had like naps scheduled because you weren't going to be able to sleep properly.
[6359.96 --> 6360.64]  And all this.
[6360.74 --> 6363.60]  Like I heard that your itinerary was mind blowing.
[6363.74 --> 6364.56]  She was dense.
[6364.74 --> 6364.94]  Yeah.
[6364.94 --> 6366.16]  She was a dense boy.
[6366.44 --> 6366.62]  Yeah.
[6368.10 --> 6368.78]  Pretty nuts.
[6371.12 --> 6372.66]  Nuts are also dense in a way.
[6373.54 --> 6375.22]  Do we talk about this Windscribe thing?
[6375.26 --> 6376.10]  I saw it was minimized.
[6376.66 --> 6379.10]  Oh, I thought you had talked about it already.
[6379.36 --> 6379.58]  No.
[6380.18 --> 6380.84]  Go for it.
[6381.10 --> 6381.90]  Bill C-22.
[6382.36 --> 6385.22]  We've talked about it a lot of times before.
[6385.22 --> 6386.62]  And it's here.
[6386.78 --> 6389.10]  It's a Canadian bill on Wednesday.
[6389.34 --> 6392.08]  VPN provider Windscribe reacting to it.
[6392.08 --> 6393.68]  Wait, I didn't finish the float plane announcements.
[6394.06 --> 6394.66]  Never mind.
[6394.96 --> 6395.42]  One sec.
[6396.32 --> 6399.82]  Anyway, if you've ever wanted to know what exactly goes into a factory tour or just what
[6399.82 --> 6401.90]  happens after a full day's shoot, this is the video for you.
[6401.96 --> 6403.46]  The one that I was showing you a second ago.
[6403.80 --> 6407.00]  And if you're unsure about what kind of exclusives you'd get on float plane, why not check out this
[6407.00 --> 6415.56]  week's LMG clips where we released 30 minutes out of the full 80 minute Linus confronts Luke about his departments.
[6416.82 --> 6420.16]  Anyway, that's over on LMG clips so you can get a taste of it.
[6420.30 --> 6425.04]  This is just an example of the kinds of exclusives we have over at LMG.gg slash float plane.
[6425.66 --> 6430.74]  If you're interested in joining float plane, Sammy strongly recommends this voucher.
[6430.90 --> 6433.00]  You buy it for $180 Canadian.
[6434.22 --> 6435.40]  And then what does it get?
[6435.48 --> 6436.80]  There's also a USD version.
[6436.80 --> 6438.38]  There's a 130 USD one.
[6439.04 --> 6446.78]  And you get a discount code for your next purchase from LTT store and stuff.
[6447.54 --> 6447.78]  Yeah.
[6449.72 --> 6454.06]  Oh, it's a prepaid float plane subscription for LTT.
[6454.24 --> 6456.42]  And then you also get credit for the store, I think, or something.
[6456.62 --> 6459.18]  I never could quite figure out how it works, but it's a really good deal.
[6459.62 --> 6461.94]  All my homies love LMG.gg slash FP when.
[6462.06 --> 6462.20]  Okay.
[6462.30 --> 6463.30]  Thank you, Sammy.
[6463.48 --> 6463.66]  Okay.
[6463.82 --> 6464.30]  Now carry on.
[6464.36 --> 6464.56]  WinScribe.
[6465.02 --> 6465.22]  Okay.
[6465.22 --> 6465.40]  Yeah.
[6465.40 --> 6470.08]  So if you care about Canadian politics and stuff, VPN provider WinScribe announced that
[6470.08 --> 6475.54]  it's moving its headquarters out of Canada because of Bill C22, the Lawful Access Act,
[6475.66 --> 6476.84]  which was voted into law.
[6477.18 --> 6481.52]  WinScribe says it picked Canada in 2016 because its laws offered some of the best protections
[6481.52 --> 6484.20]  in the world for running a no logs VPN.
[6484.20 --> 6490.26]  It's blog post says C22 lets the government force it to store up to six months of user metadata
[6490.26 --> 6492.44]  and to stay silent about doing it.
[6492.66 --> 6493.78]  Which I think that is true.
[6493.86 --> 6494.98]  I think that's how that works.
[6495.30 --> 6501.80]  According to the publication, iPhone in Canada, the law lets the cabinet make rules requiring
[6501.80 --> 6504.46]  some providers to keep certain kinds of metadata, blah, blah, blah, blah, blah, blah.
[6504.46 --> 6511.04]  The government says police and CSIS, CSIS, needs a law to keep pace with increasingly complex
[6511.04 --> 6514.02]  criminal cybersecurity and national security threats.
[6515.08 --> 6516.84]  Again, we've talked about all this stuff a bunch of times.
[6517.32 --> 6519.00]  Nothing changes for users yet.
[6519.84 --> 6523.96]  The parts of C22 that affect WinScribe won't do anything for a while.
[6524.90 --> 6526.76]  It seems like they're going to move ahead of time.
[6527.14 --> 6528.96]  WinScribe isn't the only one impacted by this.
[6528.96 --> 6533.60]  Proton VPN says it could pull its Canadian servers if it's forced to compromise its no
[6533.60 --> 6534.40]  logs policy.
[6535.02 --> 6539.38]  On Thursday, WinScribe, as a gag, launched Elbows app.
[6540.14 --> 6542.26]  The whole Elbows up meme from Canada.
[6542.64 --> 6544.84]  A parody chat app mocking the law.
[6545.32 --> 6550.62]  It promises no encryption, which it calls, quote, end-to-end transparency.
[6554.88 --> 6556.16]  That's pretty funny, actually.
[6556.16 --> 6561.88]  In one example, a text asking someone to save a seat goes from Vancouver to a fictional
[6561.88 --> 6568.20]  message inspecting center in Ottawa for 46 business days before reaching the recipient
[6568.20 --> 6569.14]  in Burnaby.
[6569.70 --> 6569.92]  Okay.
[6570.18 --> 6572.08]  I haven't actually seen it yet.
[6572.14 --> 6574.14]  I heard they released some video or something.
[6574.36 --> 6575.54]  I'm kind of excited to watch it.
[6575.60 --> 6576.34]  It's probably really funny.
[6576.68 --> 6580.60]  It's not that I'm like, whatever, WinScribe is leaving.
[6580.86 --> 6583.00]  It's just we've talked about this so many times on WAN Show.
[6583.00 --> 6586.22]  So, it's a little bit of a tired topic.
[6586.22 --> 6587.16]  We've talked about on WAN Show before.
[6587.54 --> 6588.70]  Our sponsor, War Thunder.
[6589.32 --> 6589.66]  Oh.
[6589.84 --> 6594.58]  War Thunder is the comprehensive vehicle combat game and is available for free on PC, console,
[6594.58 --> 6595.82]  and even mobile devices.
[6596.30 --> 6600.54]  Immerse yourself in thousands of different war tanks, planes, ships from 10 major nations
[6600.54 --> 6605.00]  from different time periods, including from the 20s all the way to the 2020s.
[6605.00 --> 6607.74]  What sets War Thunder apart is their attention to detail.
[6608.20 --> 6612.16]  Every vehicle you take control of is modeled after its real-world counterpart down to details
[6612.16 --> 6615.32]  like sounds and interior that other games may neglect.
[6615.68 --> 6618.62]  But that doesn't mean there isn't room for making each machine feel like your own.
[6618.88 --> 6622.74]  There's tons of customization options with things like camouflages and decorations to
[6622.74 --> 6623.52]  make you stand out.
[6624.54 --> 6627.16]  Not usually what people try to do with camouflage, but okay.
[6627.16 --> 6631.60]  War Thunder has over 95 million players from all over the world engaging in huge PvP battles
[6631.60 --> 6633.28]  for all skill levels.
[6633.76 --> 6638.70]  Play War Thunder for free on PC, PlayStation, Xbox, and mobile using the links down below.
[6639.00 --> 6643.10]  Whether you're new to the game or returning after six months, you can get a massive bonus
[6643.10 --> 6647.10]  pack on PC and console that's packed with vehicles, boosters, and more.
[6647.18 --> 6651.48]  So claim your bonus and start playing today by checking out the QR code or the link down
[6651.48 --> 6651.78]  below.
[6652.18 --> 6653.78]  The show is also brought to you by Fly Digi.
[6654.18 --> 6654.58]  Hey!
[6655.10 --> 6657.64]  They're one of my favorite little brother controller makers.
[6657.64 --> 6662.00]  And little brother controller now means better controller in the new...
[6662.00 --> 6663.18]  Big brother controller maker.
[6663.20 --> 6663.50]  Yeah, buddy.
[6665.16 --> 6669.28]  These guys helped us out with some limited edition prizes at Whaleland last month.
[6669.34 --> 6673.16]  Oh, dude, I saw the pile in the warehouse and I was like, who are these for?
[6673.28 --> 6674.12]  Are they for me?
[6674.26 --> 6674.40]  Yeah.
[6674.40 --> 6676.82]  And then it turned out they were Whaleland prizes and I was like, dang.
[6676.88 --> 6677.20]  Yeah.
[6677.62 --> 6678.06]  Rats.
[6678.48 --> 6681.30]  Fly Digi makes gaming peripherals like controllers and keyboards.
[6681.30 --> 6687.50]  And their upcoming Vader 5S Pro controller is built to give you more control over the smaller
[6687.50 --> 6689.58]  details to make it fit how you play.
[6689.98 --> 6694.26]  They use something they call Force Flex, which gives adjustability to the joysticks to tweak
[6694.26 --> 6694.58]  tension.
[6694.70 --> 6702.30]  Actually, the biggest difference maker to how good a controller feels that I have experienced.
[6702.68 --> 6703.96]  It's really nice.
[6704.68 --> 6706.00]  Sorry, I'm distracted here.
[6706.48 --> 6709.82]  Because an action RPG doesn't play the same as a twitchy first-person shooter.
[6709.82 --> 6711.90]  The triggers also have multiple settings.
[6712.20 --> 6714.26]  So if you're playing in FPS, you can have fast clicks.
[6714.78 --> 6719.46]  Then when you pivot to your favorite racing sim, you can quickly switch to a smoother pull.
[6719.90 --> 6724.00]  All of that, plus hall effect joysticks, remappable extra buttons, RGB, and more.
[6724.36 --> 6727.56]  Fly Digi has a lot to offer at a $79.99 price point.
[6728.04 --> 6733.24]  Yeah, it actually just craps all over the first-party controllers at that price.
[6733.96 --> 6737.74]  They ship for free to the mainland USA and offer a 30-day money-back guarantee if it doesn't
[6737.74 --> 6738.90]  live up to your expectations.
[6738.90 --> 6743.06]  So pre-order your Vader 5S Pro or just check out all their other great peripherals at
[6743.06 --> 6745.84]  flydigi.com.
[6745.94 --> 6746.78]  We've got a link down below.
[6749.98 --> 6750.62]  All right.
[6750.68 --> 6751.50]  It's time for After Dark.
[6753.36 --> 6754.06]  You guys ready?
[6754.60 --> 6756.92]  It looks like they've improved their site, actually.
[6757.12 --> 6759.00]  I got one of these personally.
[6759.24 --> 6760.18]  This isn't part of the ad.
[6760.18 --> 6764.60]  But I had to go to, I think it was Alibaba to get it and all this.
[6764.74 --> 6765.62]  It was kind of annoying.
[6765.78 --> 6766.74]  Yeah, they're kind of a big deal now.
[6766.90 --> 6768.42]  This looks like a way better experience.
[6769.14 --> 6771.30]  Yeah, I like the snow all over what I'm trying to do.
[6772.14 --> 6773.04]  Okay, it could be improved.
[6773.24 --> 6774.66]  So also, that's got to be an AI gift.
[6774.86 --> 6777.54]  We have snow all over LTT Store.
[6777.98 --> 6778.64]  Do we really?
[6778.78 --> 6779.42]  I'm pretty sure.
[6779.68 --> 6780.94]  It's not as distracting.
[6781.12 --> 6781.96]  They're just little snowflakes.
[6781.96 --> 6784.66]  I like it, personally.
[6785.04 --> 6785.34]  Yeah.
[6786.18 --> 6788.98]  They're slower and fewer and far between.
[6789.48 --> 6790.70]  I like having the snow.
[6790.78 --> 6791.24]  I think it's cool.
[6791.38 --> 6793.00]  This one's, yeah, this one's a little intense.
[6796.38 --> 6796.82]  Okay.
[6799.40 --> 6799.88]  Coms?
[6799.94 --> 6800.32]  Hit me down.
[6800.64 --> 6800.76]  Sure.
[6801.28 --> 6802.54]  Hey, low-level design.
[6802.82 --> 6806.96]  With apps being reverse-engineered with great pace, like GTA 6,
[6807.38 --> 6810.82]  will companies push for streaming or cloud apps more?
[6810.82 --> 6814.82]  For example, Stadia, but with exclusive to protect their IP.
[6815.82 --> 6817.02]  Oh, man.
[6817.36 --> 6818.80]  Not for a while.
[6819.00 --> 6822.58]  Because we know, based on the current public statements,
[6822.84 --> 6824.26]  slash also leaks,
[6824.50 --> 6829.24]  that both Sony and Microsoft are working on next-generation physical hardware.
[6830.12 --> 6833.10]  However, if you were to tell me today
[6833.10 --> 6837.58]  that PlayStation 7 and Xbox jumbledy-jupe,
[6837.58 --> 6841.28]  whatever they're going to call their next one after the next one,
[6841.82 --> 6845.94]  if you were to tell me that they're not happening as physical hardware,
[6846.02 --> 6848.10]  I'd believe you at this stage.
[6848.58 --> 6850.02]  I wouldn't be surprised.
[6852.52 --> 6853.00]  Hmm.
[6853.00 --> 6858.10]  Yeah, I wouldn't be surprised if you had a local install,
[6858.84 --> 6861.18]  and the local install was like assets
[6861.18 --> 6864.84]  and certain things to do with the game,
[6864.84 --> 6869.78]  and you had to stream some part of the game logic,
[6870.00 --> 6874.78]  so the game would be unplayable with what you would be able to decompile locally.
[6874.78 --> 6879.90]  I wouldn't be surprised if some system like that is able to be figured out,
[6880.00 --> 6885.16]  but the logistics of streaming the entirety of every single game
[6885.16 --> 6886.82]  that every single person is playing on the planet,
[6887.34 --> 6888.30]  tough.
[6888.98 --> 6889.78]  Tough today.
[6890.26 --> 6891.22]  Give it 10 years, though?
[6894.78 --> 6896.50]  I still kind of think so.
[6897.26 --> 6898.42]  It's a lot to maintain.
[6898.42 --> 6902.98]  Yeah, over such a long timescale, though,
[6903.00 --> 6904.40]  it's so hard for me to tell.
[6904.86 --> 6905.56]  Oh, yeah, totally.
[6905.74 --> 6910.38]  Something that we're going to be collabing with Mark from Disappearing Inc.
[6910.76 --> 6912.34]  a couple times over the next little bit.
[6912.40 --> 6913.24]  We're doing kind of a thing.
[6913.48 --> 6913.66]  Cool.
[6913.92 --> 6916.52]  With like kind of a, hopefully, you know,
[6916.62 --> 6919.70]  fall goes according to plan, like a longer roadmap of collabs.
[6920.20 --> 6922.00]  So if you're not familiar with him,
[6922.18 --> 6923.56]  he was at LTX,
[6923.56 --> 6925.34]  and he also,
[6925.64 --> 6929.34]  I'm pretty sure we got that Hot Wheels PC from him.
[6930.04 --> 6935.08]  He was in the video where we talked about Reboot Rewind,
[6935.26 --> 6936.88]  restoring all those old tapes.
[6937.44 --> 6938.38]  Super cool guy.
[6938.50 --> 6940.16]  He's got a little shop here in Vancouver.
[6940.34 --> 6943.32]  Anyway, we're going to do some stuff with him over the next little bit.
[6943.32 --> 6947.50]  And one of the videos that we're going to do is the first MacBook,
[6948.16 --> 6950.30]  like the first MacBook branded MacBook,
[6950.30 --> 6953.16]  and the most recent MacBook,
[6953.58 --> 6954.72]  like a compare and contrast,
[6954.86 --> 6961.66]  because I think it's really easy to look at a refreshed product and go,
[6961.90 --> 6963.90]  oh, well, it's basically the same as last year.
[6964.04 --> 6965.82]  I mean, they just tweaked this and they tweaked that.
[6965.98 --> 6967.44]  But then when you zoom out and you go,
[6967.54 --> 6969.46]  okay, now hold on a second.
[6970.04 --> 6972.34]  It's been 20 years or whatever.
[6972.48 --> 6974.52]  Actually, there was a lot of change in that time.
[6974.52 --> 6979.30]  And the other video that we've got in the pipeline right now
[6979.30 --> 6982.00]  is looking at Dell's first gaming laptop.
[6983.04 --> 6986.34]  And the obvious compare and contrast for that one
[6986.34 --> 6987.98]  would be the most recent gaming laptop.
[6988.34 --> 6991.68]  But I think we're actually going to go a bit of a different route with it.
[6991.80 --> 6995.76]  And we're going to compare it to like one of our standard issue work laptops.
[6995.76 --> 7001.20]  And if you had told 2003 me, right,
[7001.46 --> 7003.92]  that saw a gaming laptop like this,
[7004.22 --> 7005.72]  like literally like this thick,
[7006.32 --> 7010.90]  and who saw the kind of difference in performance
[7010.90 --> 7014.06]  that even that had compared to a desktop machine
[7014.06 --> 7015.16]  and told me, you know,
[7015.22 --> 7017.42]  like, oh, people will just use laptops for gaming.
[7017.54 --> 7019.58]  They'll just use integrated graphics for gaming.
[7019.70 --> 7021.02]  I would have told you you're crazy.
[7021.50 --> 7022.22]  That's crazy.
[7022.32 --> 7023.94]  Integrated graphics, it's never happening.
[7023.94 --> 7026.76]  Yeah, and I, so I hear the argument.
[7027.08 --> 7029.88]  My only reason, I could have qualified it more.
[7030.06 --> 7032.54]  I wouldn't be surprised at all if a Microsoft
[7032.54 --> 7036.56]  or a, you know, 2K Games or whatever
[7036.56 --> 7039.50]  went to like a stream the whole damn thing model.
[7039.96 --> 7042.26]  But I think, yeah,
[7042.32 --> 7043.74]  I don't think there's going to be one solution
[7043.74 --> 7044.60]  for the entire industry.
[7045.88 --> 7048.84]  I have no idea if the one that I proposed
[7048.84 --> 7050.58]  is even reasonably feasible
[7050.58 --> 7051.92]  or anyone would do it at all.
[7051.92 --> 7055.68]  But we have been seeing these, again,
[7055.86 --> 7057.64]  decompiled games where they're kind of meshing
[7057.64 --> 7059.42]  more than one game into one,
[7059.74 --> 7061.36]  like having one game handle the logic
[7061.36 --> 7062.74]  and the other game draw things,
[7062.88 --> 7064.94]  which is where I kind of pulled that idea from.
[7065.24 --> 7065.28]  Right.
[7066.28 --> 7068.30]  I think it could be a bit of a scale
[7068.30 --> 7070.54]  because I think streaming the entire game
[7070.54 --> 7072.62]  and knowing you're going to do that
[7072.62 --> 7073.80]  for every single one of your players
[7073.80 --> 7076.30]  is, even in maybe 10 years,
[7076.36 --> 7078.20]  I do think that will be a barrier
[7078.20 --> 7080.30]  for some, especially small developers.
[7081.68 --> 7083.92]  Not a Sony, not a Microsoft, not a 2K.
[7083.92 --> 7085.56]  What if what you gain is the recurring revenue
[7085.56 --> 7088.08]  of all of your users having to subscribe
[7088.08 --> 7089.00]  to every game?
[7091.46 --> 7093.10]  But I think that's just going to result
[7093.10 --> 7096.38]  in consolidation to big services
[7096.38 --> 7098.04]  because I don't think a lot of people
[7098.04 --> 7099.44]  are going to do individual subscriptions
[7099.44 --> 7100.56]  to every single game they play.
[7100.56 --> 7103.46]  I mean, by 10 years from now,
[7103.66 --> 7105.22]  will the gaming industry be due
[7105.22 --> 7106.12]  for some consolidation?
[7107.20 --> 7109.94]  Looking at how we've gone from consolidation
[7109.94 --> 7112.28]  to tiny, fragmented...
[7112.28 --> 7113.80]  Oh yeah, the whole thing is cyclical.
[7114.00 --> 7114.90]  It might come back around.
[7115.36 --> 7117.10]  The timing might align
[7117.10 --> 7119.66]  for a great consolidation to happen
[7119.66 --> 7121.84]  at the same time as a great DRM-ing.
[7122.14 --> 7122.38]  Yeah.
[7124.00 --> 7125.16]  Yeah, it could totally happen.
[7125.26 --> 7125.80]  Who knows?
[7126.02 --> 7127.40]  I have not a single clue.
[7127.74 --> 7130.06]  I do think the market's going to respond.
[7130.06 --> 7131.62]  I do think something will happen.
[7131.82 --> 7132.74]  Yeah, there's no way that
[7132.74 --> 7134.30]  Rockstar and Take-Two
[7134.30 --> 7136.04]  are just going to take this lying down.
[7136.26 --> 7136.58]  Oh yeah, sorry.
[7136.70 --> 7137.68]  Take-Two, not 2K.
[7138.02 --> 7138.36]  My bad.
[7138.62 --> 7139.32]  I meant Take-Two.
[7140.12 --> 7141.12]  I didn't even register it.
[7145.18 --> 7145.62]  Yeah.
[7146.68 --> 7147.56]  Torpedo Bench says,
[7147.64 --> 7148.92]  Linus, you're describing Game Pass.
[7149.00 --> 7149.78]  That ain't going well.
[7150.78 --> 7152.44]  I'm talking 10 years from now, though.
[7153.18 --> 7154.00]  Things change.
[7154.62 --> 7157.20]  And ideas that everyone soundly rejected
[7157.20 --> 7159.20]  suddenly become popular.
[7159.20 --> 7160.46]  Game Pass didn't go well
[7160.46 --> 7161.20]  when the alternative,
[7161.50 --> 7162.04]  first of all,
[7162.24 --> 7163.36]  existed at all.
[7163.50 --> 7163.70]  Yep.
[7163.92 --> 7164.80]  And secondly,
[7164.94 --> 7166.24]  was actually really, really good.
[7166.38 --> 7168.46]  But now that if you give a person
[7168.46 --> 7170.60]  all of the files for your game,
[7170.80 --> 7173.14]  they can just copy it infinite times,
[7173.18 --> 7173.86]  no matter what,
[7173.92 --> 7174.90]  and rip the DRM out,
[7174.94 --> 7175.50]  no matter what.
[7176.96 --> 7177.72]  That could cause
[7177.72 --> 7179.64]  even a company that has remained
[7179.64 --> 7182.04]  pretty committed to traditional gaming,
[7182.34 --> 7182.60]  you know,
[7182.66 --> 7184.22]  game key cards aside,
[7184.32 --> 7184.98]  like Nintendo,
[7185.58 --> 7187.20]  seriously reconsider
[7187.20 --> 7189.04]  how they're approaching things.
[7189.64 --> 7189.88]  Yeah.
[7192.88 --> 7193.36]  Yeah.
[7193.82 --> 7195.56]  I think there will be holdouts
[7195.56 --> 7197.02]  that try not to do it.
[7197.98 --> 7200.64]  I think there will be companies
[7200.64 --> 7202.16]  that are just like,
[7202.24 --> 7202.58]  whatever,
[7202.74 --> 7203.74]  it's going to happen,
[7204.00 --> 7205.16]  but we're going to believe
[7205.16 --> 7206.84]  in the superior distribution systems
[7206.84 --> 7207.66]  or whatever else
[7207.66 --> 7210.04]  as a,
[7210.04 --> 7211.50]  you know,
[7211.56 --> 7213.46]  way for people to not do this.
[7213.46 --> 7213.92]  Like,
[7213.94 --> 7214.46]  are you going to,
[7214.54 --> 7216.00]  are you really going to go out of your way
[7216.00 --> 7217.20]  to pirate that like,
[7217.78 --> 7219.10]  $9 indie game?
[7219.20 --> 7220.36]  Or are you just going to buy it on Steam
[7220.36 --> 7221.16]  because it's like easy?
[7223.18 --> 7224.38]  I think some games like that
[7224.38 --> 7225.58]  will be able to continue to
[7225.58 --> 7226.58]  be traditional.
[7226.58 --> 7227.68]  It assumes that you can survive
[7227.68 --> 7228.66]  on the like,
[7228.82 --> 7229.76]  $9 though.
[7230.24 --> 7231.58]  $9 is not a lot.
[7231.66 --> 7232.32]  You have to move like,
[7232.36 --> 7232.90]  crazy volume.
[7232.98 --> 7233.08]  Like,
[7233.14 --> 7234.10]  I was chatting with,
[7234.10 --> 7234.48]  uh,
[7235.58 --> 7235.88]  uh,
[7235.88 --> 7236.96]  Frey from the writing team.
[7237.06 --> 7238.04]  He bought Sea of Stars
[7238.04 --> 7238.98]  as part of like,
[7239.00 --> 7239.68]  a bundle thing.
[7239.74 --> 7240.00]  He's like,
[7240.04 --> 7240.14]  yeah,
[7240.16 --> 7240.70]  I paid $15,
[7241.00 --> 7242.34]  and that was just one
[7242.34 --> 7242.80]  of the like,
[7242.88 --> 7243.74]  six games in it
[7243.74 --> 7244.46]  or something like that.
[7244.48 --> 7244.88]  And I'm like,
[7245.36 --> 7245.84]  that's great.
[7245.88 --> 7246.52]  It's a great game.
[7246.58 --> 7247.04]  But like,
[7247.48 --> 7247.82]  are they,
[7247.90 --> 7248.60]  is that really moving
[7248.60 --> 7249.32]  the needle for them?
[7249.38 --> 7249.54]  Like,
[7249.60 --> 7251.36]  how many hundreds of thousands
[7251.36 --> 7252.84]  of copies do you have to sell
[7252.84 --> 7253.58]  to,
[7253.76 --> 7256.46]  to keep a company alive
[7256.46 --> 7256.76]  and,
[7256.76 --> 7257.80]  and working towards
[7257.80 --> 7258.58]  the next game
[7258.58 --> 7259.46]  when you're getting like,
[7259.62 --> 7259.90]  you know,
[7259.94 --> 7262.12]  $3 per transaction.
[7262.12 --> 7262.44]  Like,
[7262.46 --> 7262.68]  even,
[7262.94 --> 7263.12]  like,
[7263.16 --> 7264.18]  even with LTT Store.
[7264.38 --> 7265.18]  Steam takes 30%.
[7265.18 --> 7265.34]  Like,
[7265.34 --> 7265.78]  like,
[7265.82 --> 7266.54]  we look at it
[7266.54 --> 7268.06]  and it wasn't through Steam.
[7268.18 --> 7268.90]  It was through something else.
[7268.94 --> 7269.24]  I forget.
[7269.24 --> 7270.66]  But like,
[7270.70 --> 7271.60]  even for LTT Store,
[7271.72 --> 7271.90]  like,
[7272.46 --> 7272.64]  like,
[7272.70 --> 7273.24]  you look at something
[7273.24 --> 7273.86]  like cables,
[7274.26 --> 7274.44]  right?
[7274.52 --> 7274.78]  Like,
[7274.98 --> 7275.54]  TruSpec cables.
[7275.76 --> 7276.82]  They move really well.
[7277.80 --> 7279.48]  But we have to sell
[7279.48 --> 7281.84]  10 TruSpec cables
[7281.84 --> 7284.18]  with 10 people
[7284.18 --> 7285.40]  packaging them
[7285.40 --> 7286.90]  and 10 people
[7286.90 --> 7288.18]  picking them off
[7288.18 --> 7288.66]  of a shelf
[7288.66 --> 7289.46]  and 10 people
[7289.46 --> 7290.38]  putting them into a box
[7290.38 --> 7291.02]  and 10 people
[7291.02 --> 7291.74]  scanning a label,
[7292.12 --> 7292.34]  you know,
[7292.46 --> 7294.16]  compared to selling
[7294.16 --> 7294.94]  one backpack
[7294.94 --> 7296.90]  and doing the same revenue.
[7297.42 --> 7297.50]  Yeah.
[7297.50 --> 7297.86]  Right?
[7298.06 --> 7298.66]  So just,
[7298.88 --> 7299.38]  and the,
[7299.52 --> 7300.02]  so the,
[7300.30 --> 7302.76]  the amount of
[7302.76 --> 7304.04]  people
[7304.04 --> 7304.80]  that you need
[7304.80 --> 7306.00]  to engage with,
[7306.48 --> 7306.88]  like,
[7306.96 --> 7307.40]  for a game,
[7307.44 --> 7307.90]  you don't have
[7307.90 --> 7309.28]  that same physical overhead,
[7309.48 --> 7310.70]  but the number of people
[7310.70 --> 7311.74]  that you have to reach
[7311.74 --> 7312.24]  somehow
[7312.24 --> 7313.54]  in order to generate
[7313.54 --> 7314.58]  any kind of meaningful
[7314.58 --> 7315.12]  revenue
[7315.12 --> 7315.88]  is,
[7315.88 --> 7316.94]  is times
[7316.94 --> 7318.22]  however many times
[7318.22 --> 7319.16]  compared to
[7319.16 --> 7319.86]  if you're selling
[7319.86 --> 7320.86]  like a retail
[7320.86 --> 7322.36]  priced game.
[7322.46 --> 7322.58]  Like,
[7322.58 --> 7322.88]  it's just,
[7322.96 --> 7323.76]  it's a bigger challenge.
[7324.84 --> 7325.62]  It's tough.
[7325.62 --> 7329.02]  Yeah,
[7329.12 --> 7329.42]  I mean,
[7329.46 --> 7329.70]  I,
[7329.74 --> 7330.48]  I obviously have
[7330.48 --> 7331.14]  my preferences,
[7331.14 --> 7331.86]  which would be
[7331.86 --> 7332.48]  that we would
[7332.48 --> 7333.08]  stick to
[7333.08 --> 7334.02]  traditional methods
[7334.02 --> 7335.04]  of game distribution
[7335.04 --> 7335.68]  where you can just
[7335.68 --> 7336.54]  buy it and download it,
[7336.62 --> 7337.70]  but I just don't think
[7337.70 --> 7338.32]  that's going to end up
[7338.32 --> 7338.90]  being realistic
[7338.90 --> 7340.14]  unless some
[7340.14 --> 7341.06]  weird
[7341.06 --> 7342.06]  new
[7342.06 --> 7342.90]  technology
[7342.90 --> 7343.70]  comes out
[7343.70 --> 7344.26]  that I can't
[7344.26 --> 7345.14]  necessarily think of
[7345.14 --> 7345.64]  or imagine.
[7345.86 --> 7346.62]  Quantum safe
[7346.62 --> 7347.84]  encryption of the,
[7347.84 --> 7347.90]  whatever.
[7348.54 --> 7348.78]  Yeah,
[7348.82 --> 7349.48]  I don't know,
[7349.70 --> 7350.40]  which,
[7350.40 --> 7351.28]  which ends up
[7351.28 --> 7352.30]  countering the
[7352.30 --> 7353.00]  decompilation,
[7353.00 --> 7354.00]  but,
[7354.58 --> 7354.74]  yeah,
[7354.74 --> 7355.32]  what kind of
[7355.32 --> 7355.82]  like,
[7356.54 --> 7356.68]  yeah,
[7356.70 --> 7357.24]  what would you,
[7359.28 --> 7360.54]  I can't think of
[7360.54 --> 7360.82]  anything.
[7360.90 --> 7361.38]  I have no idea.
[7361.76 --> 7362.34]  Like once,
[7362.48 --> 7364.24]  once files are on
[7364.24 --> 7365.94]  a drive,
[7365.94 --> 7367.62]  if you have to be
[7367.62 --> 7368.40]  able to read them
[7368.40 --> 7369.54]  in order to
[7369.54 --> 7370.74]  render them,
[7371.32 --> 7371.78]  and if they're
[7371.78 --> 7372.54]  executing locally
[7372.54 --> 7373.24]  so you can kind of
[7373.24 --> 7374.02]  sniff what's happening.
[7375.76 --> 7376.24]  Yeah,
[7376.52 --> 7377.10]  uh,
[7377.10 --> 7379.44]  I don't know.
[7379.44 --> 7382.26]  The,
[7382.26 --> 7382.54]  the,
[7382.54 --> 7382.90]  the,
[7382.90 --> 7383.48]  the thing I
[7383.48 --> 7384.94]  initially suggested
[7384.94 --> 7386.70]  feels the most
[7386.70 --> 7387.74]  efficient for the
[7387.74 --> 7388.12]  companies.
[7388.76 --> 7389.80]  Have some type of
[7389.80 --> 7390.72]  logic core
[7390.72 --> 7392.12]  that runs remotely.
[7392.34 --> 7393.08]  Even the logic
[7393.08 --> 7393.54]  can be,
[7393.54 --> 7394.94]  even the logic
[7394.94 --> 7395.92]  can be decomped
[7395.92 --> 7396.16]  though,
[7396.28 --> 7396.84]  in a sense.
[7397.14 --> 7397.26]  Oh,
[7397.30 --> 7397.48]  absolutely.
[7397.48 --> 7397.94]  Like you could just
[7397.94 --> 7398.84]  feed an AI
[7398.84 --> 7400.22]  thousands and thousands
[7400.22 --> 7401.18]  of hours of the game
[7401.18 --> 7401.78]  being played.
[7402.16 --> 7402.38]  Testing,
[7402.72 --> 7402.96]  yeah.
[7403.32 --> 7403.46]  Yeah.
[7403.52 --> 7403.96]  But that,
[7404.64 --> 7405.48]  you could,
[7405.92 --> 7406.34]  uh,
[7406.42 --> 7407.04]  even if the game
[7407.04 --> 7408.14]  is streamed entirely,
[7408.32 --> 7408.92]  you could do that.
[7409.44 --> 7410.10]  That's true.
[7410.42 --> 7410.86]  Because they could
[7410.86 --> 7411.30]  just recreate
[7411.30 --> 7411.98]  every single asset.
[7413.94 --> 7414.34]  Hmm.
[7414.54 --> 7415.28]  There is genuinely
[7415.28 --> 7415.80]  no way to
[7415.80 --> 7416.70]  completely stop it.
[7421.98 --> 7422.42]  Dan,
[7422.48 --> 7423.40]  give us something
[7423.40 --> 7425.16]  less depressing
[7425.16 --> 7425.82]  to talk about.
[7426.82 --> 7427.30]  Uh,
[7427.36 --> 7427.54]  sure.
[7428.00 --> 7428.36]  Uh,
[7428.36 --> 7429.16]  this one is directed
[7429.16 --> 7429.64]  at me,
[7429.74 --> 7430.78]  but it's gonna go to you.
[7431.12 --> 7432.34]  As the audio guru here,
[7432.46 --> 7433.48]  have you heard
[7433.48 --> 7434.18]  the headphones?
[7434.58 --> 7435.12]  Are they neutral,
[7435.28 --> 7435.60]  flavored,
[7435.76 --> 7436.32]  gaming-focused,
[7436.44 --> 7437.18]  audiophile-grade,
[7437.30 --> 7437.94]  soundstage,
[7438.06 --> 7438.76]  etc.?
[7438.76 --> 7439.38]  At Linus,
[7439.42 --> 7440.28]  if you're not
[7440.28 --> 7441.10]  sharing your toys,
[7441.26 --> 7442.50]  can you provide
[7442.50 --> 7443.20]  your answer?
[7444.32 --> 7444.98]  Have you not heard,
[7445.00 --> 7446.00]  you've heard them,
[7446.02 --> 7446.20]  right?
[7446.48 --> 7446.98]  Uh,
[7446.98 --> 7447.44]  no,
[7447.56 --> 7448.04]  not really.
[7448.08 --> 7448.28]  What?
[7449.24 --> 7450.30]  Maybe for like
[7450.30 --> 7451.28]  30 seconds?
[7451.48 --> 7452.18]  I think we're gonna
[7452.18 --> 7452.98]  get into,
[7452.98 --> 7454.02]  um,
[7454.46 --> 7455.78]  the target curve
[7455.78 --> 7457.44]  in a lot more detail
[7457.44 --> 7458.64]  in the coming months.
[7458.78 --> 7459.62]  That's something that,
[7459.76 --> 7460.10]  honestly,
[7460.56 --> 7461.30]  it's just better
[7461.30 --> 7462.34]  if DMS addresses
[7462.34 --> 7463.22]  himself,
[7463.22 --> 7465.18]  because he is
[7465.18 --> 7466.54]  the guru
[7466.54 --> 7467.32]  here.
[7467.46 --> 7468.10]  He's on a different
[7468.10 --> 7469.24]  level of guru.
[7469.68 --> 7470.70]  I would not be able
[7470.70 --> 7471.48]  to articulate
[7471.48 --> 7472.76]  properly like he could.
[7472.92 --> 7473.92]  And I think it's just
[7473.92 --> 7474.76]  best that you kind of
[7474.76 --> 7475.54]  hear it from him.
[7476.04 --> 7477.54]  If what you want to hear
[7477.54 --> 7479.00]  is the more normie
[7479.00 --> 7480.12]  audio enjoyer,
[7480.22 --> 7480.66]  because I,
[7480.66 --> 7481.52]  I feel like the
[7481.52 --> 7482.88]  audiophile label
[7482.88 --> 7483.26]  has,
[7483.42 --> 7484.14]  has,
[7484.22 --> 7484.60]  uh,
[7484.62 --> 7485.68]  gotten kind of
[7485.68 --> 7486.72]  icky at this point.
[7486.72 --> 7487.82]  It's more associated
[7487.82 --> 7489.02]  with pseudoscience
[7489.02 --> 7489.72]  than it is with
[7489.72 --> 7491.42]  loving audio.
[7492.02 --> 7492.46]  Um,
[7492.84 --> 7493.88]  so if you want
[7493.88 --> 7494.60]  my answer,
[7494.90 --> 7495.20]  you know,
[7495.28 --> 7496.44]  soundstage is
[7496.44 --> 7497.24]  great.
[7497.88 --> 7498.32]  Um,
[7498.48 --> 7499.78]  and they are
[7499.78 --> 7502.10]  plainly put
[7502.10 --> 7502.82]  the best sounding
[7502.82 --> 7503.72]  headphones that I've
[7503.72 --> 7504.54]  ever listened to.
[7506.76 --> 7507.24]  And,
[7507.36 --> 7507.98]  is that true?
[7508.50 --> 7508.84]  Oh yeah.
[7508.98 --> 7509.72]  What about those like
[7509.72 --> 7510.76]  insane,
[7510.96 --> 7511.16]  whatever,
[7511.24 --> 7512.36]  $100,000 Sennheiser
[7512.36 --> 7512.60]  ones?
[7512.68 --> 7513.20]  What about them?
[7513.76 --> 7514.58]  That you like cried
[7514.58 --> 7515.14]  to or whatever?
[7515.30 --> 7515.86]  What about them?
[7516.24 --> 7516.64]  All right.
[7517.26 --> 7517.50]  Damn.
[7518.38 --> 7518.82]  Um,
[7518.82 --> 7519.50]  it,
[7519.74 --> 7520.04]  like I,
[7520.12 --> 7520.70]  like I said
[7520.70 --> 7521.56]  earlier in the show,
[7521.68 --> 7522.92]  it turns out that
[7522.92 --> 7523.92]  the price of headphones
[7523.92 --> 7525.00]  is not about,
[7525.42 --> 7525.96]  you know,
[7526.12 --> 7526.60]  uh,
[7526.60 --> 7527.84]  the slab of marble
[7527.84 --> 7528.90]  that you cut the amp
[7528.90 --> 7529.66]  out of or whatever.
[7530.46 --> 7530.90]  Um,
[7531.16 --> 7532.00]  it turns out it's
[7532.00 --> 7532.52]  about the tuning.
[7534.14 --> 7534.58]  So.
[7536.70 --> 7537.14]  Hey.
[7538.80 --> 7539.24]  Hello,
[7539.36 --> 7540.08]  WAN.agents.
[7540.42 --> 7541.62]  Thank you for the deals.
[7541.90 --> 7543.04]  With all the PC price
[7543.04 --> 7543.80]  craziness,
[7543.88 --> 7544.46]  if I were to build
[7544.46 --> 7545.60]  a PC or NAS
[7545.60 --> 7546.94]  one PC part
[7546.94 --> 7547.68]  at a time,
[7547.68 --> 7548.98]  where should I start?
[7549.22 --> 7549.90]  Keeping in mind,
[7550.00 --> 7550.62]  future-proofing,
[7551.00 --> 7551.68]  happy holidays.
[7553.14 --> 7553.74]  Ha ha ha.
[7553.90 --> 7555.18]  Start with what you have.
[7555.72 --> 7556.96]  Start with what you can get cheap.
[7557.04 --> 7557.32]  So,
[7557.68 --> 7558.00]  I,
[7558.06 --> 7559.14]  I wouldn't build a PC
[7559.14 --> 7560.14]  one part at a time
[7560.14 --> 7560.90]  right now.
[7561.06 --> 7562.40]  There are certain things
[7562.40 --> 7562.96]  that I'd be willing
[7562.96 --> 7563.82]  to pick up right now.
[7563.90 --> 7564.60]  There's good deals,
[7564.94 --> 7565.10]  like,
[7565.18 --> 7565.86]  especially if I was
[7565.86 --> 7566.62]  buying a second hand,
[7566.68 --> 7567.48]  if I'm scrap yarding
[7567.48 --> 7568.02]  it a little bit,
[7568.28 --> 7569.34]  I would have my ear
[7569.34 --> 7569.84]  to the ground
[7569.84 --> 7570.90]  for like a good deal
[7570.90 --> 7571.60]  on a power supply.
[7572.62 --> 7572.74]  You know,
[7572.78 --> 7574.14]  good Seasonic power supply
[7574.14 --> 7574.88]  doesn't go bad.
[7574.88 --> 7575.36]  So,
[7575.44 --> 7576.72]  so pick up a nice power supply.
[7576.88 --> 7577.98]  If you can find a case
[7577.98 --> 7578.88]  for like five bucks,
[7578.98 --> 7579.44]  ten bucks,
[7579.50 --> 7580.38]  it's in good condition.
[7580.82 --> 7581.00]  You know,
[7581.06 --> 7581.66]  be on the hunt.
[7581.90 --> 7582.12]  You know,
[7582.18 --> 7583.60]  get yourself a good case.
[7585.18 --> 7586.16]  Those are the kinds of...
[7586.16 --> 7586.96]  Have some references
[7586.96 --> 7587.58]  kind of ready.
[7587.74 --> 7588.06]  There's,
[7588.20 --> 7588.98]  there's,
[7589.10 --> 7590.62]  there's a lot of
[7590.62 --> 7591.84]  good reference
[7591.84 --> 7593.34]  for power supply testing.
[7594.10 --> 7595.58]  There's a lot of
[7595.58 --> 7596.38]  solid references
[7596.38 --> 7596.94]  for like,
[7597.00 --> 7597.70]  is this case
[7597.70 --> 7598.54]  junk or not?
[7598.72 --> 7598.90]  Yeah.
[7598.90 --> 7599.50]  Um,
[7599.66 --> 7600.50]  just be ready to like
[7600.50 --> 7601.38]  look things up quickly
[7601.38 --> 7602.24]  and get those.
[7602.44 --> 7603.32]  Looking at the way
[7603.32 --> 7604.36]  that things are trending
[7604.36 --> 7605.08]  right now,
[7605.14 --> 7606.06]  I would anticipate
[7606.06 --> 7607.62]  that DRAM
[7607.62 --> 7608.76]  is going to go down
[7608.76 --> 7609.30]  in the new year
[7609.30 --> 7610.04]  for consumers.
[7610.70 --> 7610.98]  Uh,
[7610.98 --> 7611.82]  and I think that
[7611.82 --> 7613.14]  in response to that,
[7613.26 --> 7614.54]  we might see a bit
[7614.54 --> 7615.60]  of an uplift
[7615.60 --> 7616.84]  in demand overall
[7616.84 --> 7617.84]  for DIY PCs,
[7618.10 --> 7619.30]  which could make the,
[7619.40 --> 7619.56]  you know,
[7619.60 --> 7620.56]  the case power supply
[7620.56 --> 7621.36]  cooler guys
[7621.36 --> 7621.94]  start behaving
[7621.94 --> 7622.38]  a little bit
[7622.38 --> 7622.98]  less desperately.
[7623.78 --> 7624.18]  Um,
[7624.32 --> 7624.58]  so,
[7624.74 --> 7625.10]  so I,
[7625.10 --> 7625.78]  I would say
[7625.78 --> 7626.88]  if you're doing it
[7626.88 --> 7627.22]  piecemeal,
[7627.26 --> 7627.54]  actually,
[7627.60 --> 7627.88]  you know what?
[7627.92 --> 7628.08]  Okay,
[7628.10 --> 7628.86]  I take back what I said.
[7629.38 --> 7629.84]  Um,
[7629.86 --> 7630.88]  normally I do not
[7630.88 --> 7631.46]  recommend people
[7631.46 --> 7632.18]  do things piecemeal
[7632.18 --> 7633.02]  because you're basically
[7633.02 --> 7633.78]  buying what
[7633.78 --> 7635.10]  historically has been
[7635.10 --> 7636.20]  a depreciating asset,
[7636.46 --> 7637.10]  computer hardware,
[7637.60 --> 7637.90]  uh,
[7637.90 --> 7639.18]  and not using it,
[7639.36 --> 7639.60]  right?
[7639.62 --> 7640.28]  So it's just sitting
[7640.28 --> 7640.78]  and rotting
[7640.78 --> 7641.66]  in your possession.
[7642.32 --> 7642.70]  Um,
[7643.44 --> 7644.46]  I normally would say
[7644.46 --> 7645.38]  save up and buy it
[7645.38 --> 7645.98]  all in one go,
[7646.18 --> 7647.12]  but instead I'm going
[7647.12 --> 7648.42]  to say buy some
[7648.42 --> 7649.14]  of the desperation
[7649.14 --> 7650.34]  mode stuff right now.
[7650.34 --> 7651.36]  So I'd say coolers,
[7651.44 --> 7651.74]  cases,
[7651.90 --> 7652.58]  power supplies,
[7652.76 --> 7653.34]  peripherals,
[7653.64 --> 7654.12]  any of that
[7654.12 --> 7654.98]  accessory stuff.
[7655.12 --> 7656.26]  And then I'd be
[7656.26 --> 7657.54]  sitting and playing
[7657.54 --> 7658.28]  the waiting game
[7658.28 --> 7659.50]  and what will happen,
[7659.70 --> 7660.28]  I think,
[7660.34 --> 7661.04]  in the first half
[7661.04 --> 7661.66]  of next year
[7661.66 --> 7663.10]  is prices are going
[7663.10 --> 7664.02]  to come down,
[7664.46 --> 7665.42]  maybe not on GPU,
[7665.94 --> 7667.02]  but I would say
[7667.02 --> 7667.88]  on RAM,
[7668.24 --> 7669.82]  maybe consumer storage.
[7669.82 --> 7670.42]  We'll have to wait
[7670.42 --> 7671.12]  and see on that one,
[7671.16 --> 7671.72]  but prices are going
[7671.72 --> 7672.36]  to start coming down.
[7672.36 --> 7673.86]  And also your savings
[7673.86 --> 7674.62]  will go like this.
[7675.14 --> 7675.76]  So you'll have your
[7675.76 --> 7677.14]  PC fund and at some
[7677.14 --> 7677.46]  point,
[7677.64 --> 7680.08]  those lines will meet
[7680.08 --> 7680.90]  and it'll be time for
[7680.90 --> 7681.48]  you to pull the trigger
[7681.48 --> 7682.26]  on the main platforms
[7682.26 --> 7683.28]  and pick up like your,
[7683.28 --> 7683.72]  your motherboard,
[7683.90 --> 7684.18]  CPU,
[7684.34 --> 7684.58]  RAM,
[7684.78 --> 7685.26]  and GPU.
[7687.04 --> 7687.98]  And the last one I got
[7687.98 --> 7688.28]  today,
[7688.74 --> 7689.24]  hello DLL,
[7689.58 --> 7690.70]  considering the timeline,
[7690.86 --> 7691.76]  should I sell my
[7691.76 --> 7693.32]  5090 founders edition?
[7693.68 --> 7694.88]  Was hoping to get a
[7694.88 --> 7696.28]  5080 founders edition
[7696.28 --> 7697.10]  plus cash
[7697.10 --> 7698.74]  and seems wrong to keep.
[7699.20 --> 7700.14]  I'm mostly getting
[7700.14 --> 7701.80]  cash offers way
[7701.80 --> 7702.48]  under market.
[7702.66 --> 7703.58]  What would y'all do?
[7703.68 --> 7704.62]  I think that those
[7704.62 --> 7705.96]  cash offers under market
[7705.96 --> 7707.30]  are reflecting the
[7707.30 --> 7708.78]  decreasing market.
[7708.98 --> 7709.94]  With that said,
[7710.24 --> 7711.30]  I think there was a
[7711.30 --> 7712.74]  big inrush of 5090
[7712.74 --> 7713.78]  availability for the
[7713.78 --> 7715.00]  holiday and I don't
[7715.00 --> 7715.66]  know that that's going
[7715.66 --> 7716.08]  to last.
[7716.26 --> 7717.76]  So I do think we're
[7717.76 --> 7718.98]  going to see another
[7718.98 --> 7720.66]  upswing before
[7720.66 --> 7723.06]  consumer GPUs get
[7723.06 --> 7724.58]  more sane again.
[7724.90 --> 7725.28]  Let me just,
[7725.34 --> 7726.12]  let me just fact check
[7726.12 --> 7726.70]  that because I know
[7726.70 --> 7727.56]  at one point Newegg
[7727.56 --> 7728.10]  had like,
[7728.10 --> 7729.64]  multiple models of
[7729.64 --> 7730.78]  5090s just in stock.
[7730.88 --> 7731.32]  I know because I
[7731.32 --> 7731.70]  bought one.
[7732.22 --> 7733.24]  5090 founders edition?
[7734.08 --> 7734.68]  Founders edition,
[7734.74 --> 7735.22]  I don't know anything
[7735.22 --> 7735.60]  about that,
[7735.64 --> 7736.74]  but I don't find that
[7736.74 --> 7737.42]  the founders edition
[7737.42 --> 7738.56]  is particularly special.
[7738.92 --> 7740.02]  I wanted one this,
[7740.10 --> 7741.92]  this run just because,
[7742.82 --> 7743.06]  eh.
[7743.80 --> 7744.22]  Yeah,
[7744.34 --> 7744.98]  so here we go.
[7744.98 --> 7748.60]  So 5090s are in stock.
[7749.22 --> 7750.66]  I picked up this one
[7750.66 --> 7753.56]  for 6500 on Black Friday.
[7753.86 --> 7755.10]  So there's definitely
[7755.10 --> 7756.96]  $500 of margin in this
[7756.96 --> 7758.18]  for Newegg.
[7758.26 --> 7759.50]  So that tells us that
[7759.50 --> 7761.74]  the like $10,000 ones
[7761.74 --> 7762.66]  on eBay are not
[7762.66 --> 7763.20]  happening.
[7764.28 --> 7765.68]  And you can see like,
[7765.74 --> 7766.44]  it's not just that
[7766.44 --> 7767.56]  there's like one in
[7767.56 --> 7767.96]  stock.
[7768.76 --> 7770.36]  They're all in stock.
[7770.44 --> 7770.68]  One,
[7770.92 --> 7771.18]  two,
[7771.50 --> 7771.78]  three,
[7772.06 --> 7772.38]  four,
[7772.62 --> 7773.06]  five,
[7773.70 --> 7774.18]  six,
[7774.68 --> 7775.30]  seven.
[7775.98 --> 7776.26]  Okay,
[7776.28 --> 7777.06]  now we're down to one
[7777.06 --> 7777.94]  sold by Adorama,
[7778.08 --> 7778.94]  but that's in stock too.
[7779.32 --> 7779.68]  Eight,
[7779.76 --> 7780.08]  nine,
[7780.24 --> 7780.60]  10.
[7781.08 --> 7781.24]  Yeah,
[7781.30 --> 7781.92]  there's like,
[7781.92 --> 7782.90]  there's a lot.
[7783.06 --> 7784.78]  There's like 15 models
[7784.78 --> 7786.28]  of 5090 in stock.
[7786.30 --> 7786.40]  You want to see something
[7786.40 --> 7787.16]  that hurts my soul?
[7787.30 --> 7787.56]  Sure.
[7788.04 --> 7789.54]  The Canadian pricing.
[7789.94 --> 7790.20]  Well,
[7790.24 --> 7790.44]  yeah.
[7791.62 --> 7791.90]  Well,
[7791.90 --> 7792.16]  yeah.
[7792.16 --> 7792.56]  Well,
[7792.56 --> 7793.40]  yeah.
[7796.14 --> 7797.54]  But that's just because
[7797.54 --> 7798.48]  it's not in stock.
[7799.02 --> 7800.56]  So scarcity drives up,
[7801.14 --> 7802.46]  drives up the pricing,
[7802.56 --> 7803.04]  obviously.
[7803.60 --> 7804.34]  So it just,
[7804.42 --> 7805.68]  it remains to be seen
[7805.68 --> 7807.36]  what's going to happen
[7807.36 --> 7808.90]  with this inventory.
[7808.90 --> 7810.98]  Like once these are all sold,
[7811.04 --> 7811.76]  uh,
[7811.76 --> 7812.92]  will there be replenishment
[7812.92 --> 7813.50]  or no,
[7813.54 --> 7814.16]  we don't know.
[7814.46 --> 7814.90]  And,
[7815.04 --> 7815.12]  well,
[7815.12 --> 7815.90]  that's kind of funny.
[7815.98 --> 7816.36]  Sorry.
[7816.52 --> 7816.82]  What's up?
[7817.10 --> 7817.58]  Uh,
[7818.18 --> 7818.90]  memory express.
[7819.72 --> 7820.32]  Oh yeah.
[7820.58 --> 7821.20]  I mean,
[7821.20 --> 7822.06]  everything's a marketplace
[7822.06 --> 7822.98]  for everything else
[7822.98 --> 7823.52]  at this point.
[7823.52 --> 7824.76]  Who actually sells anything?
[7824.76 --> 7825.22]  I don't know.
[7826.68 --> 7827.16]  I,
[7827.22 --> 7827.46]  I,
[7827.70 --> 7828.94]  I was pretty,
[7829.22 --> 7830.80]  I was pretty convinced
[7830.80 --> 7831.42]  at one point
[7831.42 --> 7833.24]  that we had like a destiny
[7833.24 --> 7835.58]  to become a PC parts
[7835.58 --> 7836.78]  and electronics retailer
[7836.78 --> 7837.84]  that didn't suck
[7837.84 --> 7838.68]  and just like,
[7838.68 --> 7839.60]  didn't and shitify.
[7839.78 --> 7839.90]  Yeah.
[7839.90 --> 7841.26]  You made me do work for that.
[7841.38 --> 7841.66]  Yeah,
[7841.66 --> 7842.22]  I know.
[7842.34 --> 7843.42]  And then it's just like,
[7843.50 --> 7844.94]  I,
[7845.04 --> 7846.32]  I think we would have to like
[7846.32 --> 7847.60]  actually go raise capital
[7847.60 --> 7848.52]  in order to do that.
[7848.62 --> 7850.30]  And if we had to go raise capital,
[7850.30 --> 7851.66]  then we would have to suck
[7851.66 --> 7852.80]  as much as everyone else.
[7852.96 --> 7853.78]  And we would not do that.
[7853.78 --> 7854.74]  And then what would we,
[7854.88 --> 7855.76]  what is the point of us
[7855.76 --> 7856.90]  even existing at that point?
[7857.32 --> 7857.68]  Yeah.
[7857.92 --> 7858.60]  So that's,
[7858.68 --> 7859.06]  that's where,
[7859.18 --> 7860.06]  that's where I'm at on that.
[7862.92 --> 7863.98]  How many of Luke's car
[7863.98 --> 7865.44]  can I buy for 15090?
[7865.92 --> 7866.12]  It,
[7866.24 --> 7867.44]  it's more than one.
[7867.74 --> 7868.00]  Yeah.
[7868.00 --> 7868.94]  Might be a decimal
[7868.94 --> 7870.10]  before it gets to two.
[7870.22 --> 7870.40]  Yeah,
[7870.44 --> 7870.94]  I think so.
[7873.18 --> 7874.54]  And I got another one in here,
[7874.58 --> 7875.40]  which I thought was interesting.
[7875.64 --> 7877.72]  Somebody owns a brick house,
[7878.60 --> 7879.96]  which is always difficult.
[7879.96 --> 7881.76]  Becoming a solo homeowner
[7881.76 --> 7883.60]  in Austria on Monday.
[7884.00 --> 7884.62]  Got top tips
[7884.62 --> 7886.02]  for a first time owner,
[7886.14 --> 7887.04]  especially networking
[7887.04 --> 7887.88]  a quote unquote
[7887.88 --> 7889.40]  dumb brick house
[7889.40 --> 7890.74]  with zero ethernet runs.
[7891.00 --> 7892.22]  I can't answer
[7892.22 --> 7893.16]  just conduit
[7893.16 --> 7894.34]  because it's made of
[7894.34 --> 7896.32]  a real material
[7896.32 --> 7897.94]  instead of cardboard.
[7898.16 --> 7898.44]  Man,
[7898.48 --> 7898.98]  that's tough.
[7899.32 --> 7900.80]  I actually don't know.
[7901.66 --> 7902.22]  I know
[7902.22 --> 7903.76]  what one person did
[7903.76 --> 7904.68]  was in places
[7904.68 --> 7905.58]  where they had carpet,
[7905.72 --> 7906.12]  especially,
[7906.86 --> 7907.32]  they would,
[7907.48 --> 7907.72]  their,
[7907.72 --> 7908.78]  their baseboards,
[7909.02 --> 7910.86]  they did slightly higher
[7910.86 --> 7911.92]  than you might expect
[7911.92 --> 7912.96]  because they could have
[7912.96 --> 7913.60]  cable runs
[7913.60 --> 7914.20]  that would tuck
[7914.20 --> 7915.10]  right under the bottom
[7915.10 --> 7915.76]  of the baseboard.
[7915.96 --> 7916.50]  That's pretty cool.
[7916.50 --> 7917.66]  And it would actually hide it
[7917.66 --> 7918.92]  because the carpet pile
[7918.92 --> 7920.34]  would like push up.
[7920.34 --> 7921.20]  so you,
[7921.26 --> 7922.16]  you wouldn't really see it,
[7922.18 --> 7923.04]  but they could tuck cables
[7923.04 --> 7923.48]  under there.
[7923.86 --> 7925.30]  And they still did it
[7925.30 --> 7926.66]  in places where they had wood
[7926.66 --> 7927.10]  or whatever,
[7927.24 --> 7927.98]  vinyl probably,
[7928.34 --> 7929.20]  flooring.
[7929.98 --> 7931.30]  They just made it high enough
[7931.30 --> 7932.06]  that you get a cable
[7932.06 --> 7932.48]  under there
[7932.48 --> 7934.20]  and you can't really notice
[7934.20 --> 7936.26]  when walking around so much.
[7936.48 --> 7937.54]  I've always wanted to play around
[7937.54 --> 7938.34]  with this stuff,
[7938.66 --> 7939.24]  ghost wire.
[7940.04 --> 7941.30]  It's paintable
[7941.30 --> 7943.30]  speaker wire.
[7943.90 --> 7944.10]  So you,
[7944.26 --> 7945.84]  so you run it
[7945.84 --> 7947.10]  and then you're just left
[7947.10 --> 7948.64]  with like a terminal box.
[7948.64 --> 7950.98]  I've never had a reason
[7950.98 --> 7951.58]  to do it though
[7951.58 --> 7952.64]  because drywall,
[7952.76 --> 7953.84]  so I just make holes.
[7954.36 --> 7955.68]  But that stuff's really cool.
[7956.30 --> 7956.70]  And you could get,
[7956.70 --> 7957.30]  you could get like
[7957.30 --> 7958.64]  eight of them together.
[7959.48 --> 7960.58]  You could do four,
[7960.92 --> 7962.32]  four runs of those.
[7962.80 --> 7962.92]  No,
[7963.02 --> 7963.40]  shut up.
[7963.54 --> 7963.86]  Shut up.
[7963.92 --> 7964.32]  I'm right.
[7964.64 --> 7964.96]  Stop.
[7965.34 --> 7965.88]  Shut up.
[7965.94 --> 7966.24]  I'm right.
[7966.58 --> 7967.24]  I like this.
[7967.42 --> 7967.70]  Yeah.
[7968.14 --> 7969.08]  That's really cool.
[7969.84 --> 7970.06]  See?
[7970.32 --> 7971.44]  We should try to actually do it.
[7971.64 --> 7971.72]  Stop.
[7971.84 --> 7972.06]  Yeah.
[7972.22 --> 7973.52]  We painted our ethernet
[7973.52 --> 7974.12]  onto the wall.
[7974.30 --> 7974.50]  Stop.
[7974.70 --> 7974.94]  And then,
[7975.04 --> 7975.88]  and if you want to get,
[7975.88 --> 7977.26]  if you want to get cat seven,
[7977.26 --> 7978.78]  you just do like 16 of them
[7978.78 --> 7979.58]  and like double them up.
[7979.58 --> 7979.92]  That's so sick.
[7979.92 --> 7980.94]  You don't know,
[7981.08 --> 7981.46]  Linus.
[7981.46 --> 7981.96]  That's so sick.
[7981.96 --> 7983.30]  You haven't tried it.
[7983.42 --> 7985.02]  I have a pretty good guess.
[7985.16 --> 7986.34]  Invisible ethernet.
[7986.38 --> 7987.86]  World's first painted ethernet.
[7989.02 --> 7990.50]  Flat packed ethernet.
[7990.50 --> 7990.86]  All right.
[7990.92 --> 7991.94]  It's been really nice
[7991.94 --> 7992.86]  bringing the WAN show
[7992.86 --> 7993.44]  to you guys
[7993.44 --> 7995.04]  on this terrific Friday.
[7995.26 --> 7995.94]  Let's make it worse.
[7996.18 --> 7996.34]  Oh,
[7996.44 --> 7996.92]  by the way,
[7997.00 --> 7997.58]  next Friday,
[7997.70 --> 7998.50]  the schedule is going to be
[7998.50 --> 7999.28]  a little bit different
[7999.28 --> 8001.58]  because it's Christmas.
[8002.02 --> 8002.20]  Yeah.
[8002.26 --> 8003.80]  So we're all coming in
[8003.80 --> 8005.10]  after Christmas dinner.
[8005.40 --> 8005.68]  Yes.
[8005.68 --> 8006.12]  Is that right?
[8006.20 --> 8006.90]  So we'll be doing
[8006.90 --> 8008.56]  a late night WAN show.
[8008.74 --> 8010.40]  I think it's like 8 p.m.
[8010.40 --> 8010.86]  or something.
[8011.04 --> 8012.02]  And then because
[8012.02 --> 8013.24]  they happen to be
[8013.24 --> 8014.38]  seven days from each other,
[8014.80 --> 8015.82]  the fact that Christmas
[8015.82 --> 8016.60]  falls on a Friday
[8016.60 --> 8017.76]  means that New Year's
[8017.76 --> 8019.80]  also falls on a Friday.
[8019.96 --> 8020.30]  Does that mean
[8020.30 --> 8021.56]  we're doing that show early?
[8021.72 --> 8021.90]  Do we,
[8022.00 --> 8022.86]  I was going to ask,
[8022.92 --> 8024.20]  do we have any special plans
[8024.20 --> 8025.06]  for that one
[8025.06 --> 8026.12]  in terms of timing
[8026.12 --> 8027.26]  so that people can rearrange
[8027.26 --> 8028.08]  their lives around
[8028.08 --> 8028.66]  the WAN show?
[8028.68 --> 8030.36]  It's mostly just being hung over.
[8030.50 --> 8030.68]  I mean,
[8030.68 --> 8031.74]  it's New Year's Day.
[8031.96 --> 8032.18]  So,
[8032.46 --> 8032.78]  you know.
[8033.14 --> 8033.80]  New Year's Day.
[8034.00 --> 8034.18]  Oh,
[8034.32 --> 8034.50]  right.
[8034.56 --> 8035.06]  It's New Year's Day.
[8035.06 --> 8035.76]  It is New Year's Day.
[8035.78 --> 8035.88]  Oh,
[8035.90 --> 8036.54]  then it's like whatever.
[8036.70 --> 8036.80]  Okay.
[8037.00 --> 8038.20]  Him and I are going to be fine.
[8038.40 --> 8038.62]  Yeah,
[8038.68 --> 8039.40]  you'll be fine.
[8039.62 --> 8041.40]  I'll be there later in the day
[8041.40 --> 8041.92]  preferably,
[8042.20 --> 8043.06]  but if you guys want to do it
[8043.06 --> 8043.86]  at 9 a.m.,
[8043.86 --> 8045.60]  then I'll take an Uber here.
[8045.80 --> 8046.32]  I don't think it,
[8046.32 --> 8047.56]  I don't think it makes a difference
[8047.56 --> 8048.12]  for...
[8048.12 --> 8048.32]  Yeah,
[8048.34 --> 8048.76]  I don't care.
[8049.06 --> 8049.26]  Yeah.
[8049.58 --> 8049.84]  Okay.
[8050.48 --> 8050.62]  Well,
[8050.64 --> 8051.32]  we'll figure it out then.
[8051.96 --> 8052.66]  See you again next week.
[8052.92 --> 8053.36]  Same bad time,
[8053.42 --> 8053.90]  same bad channel.
[8054.12 --> 8054.40]  Bye!
[8054.40 --> 8054.74]  Bye!
[8055.62 --> 8056.00]  Thanks.
[8057.22 --> 8057.54]  Ah!
[8057.92 --> 8058.58]  So aggressive.
[8060.26 --> 8061.20]  The show's over!
[8061.20 --> 8062.10]  All right.
[8062.10 --> 8072.74]  To be continued...
[8072.74 --> 8074.80]  Why are they doing...
