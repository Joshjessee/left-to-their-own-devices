# What would an AI build if asked to build anything it wants?

## Inspiration

I decided to start a blog about my inspiration behind this experiment as well as go over some of the decisions and build ideas. This started as just a simple thought which was "What would an AI build if asked to build anything it wants?" I gave the exact same prompt to both ChatGPT and Claude (shown below). The complexity stipulation was added because I wanted to see what it wanted to build, but I didn't want something too simple as to be boring. What they came up with was pretty interesting. Claude built a working spreadsheet app from scratch. It included an example of a 12-month coffee roaster business plan which you could adjust the growth rate and it would update every formula in the plan. ChatGPT's was a little cooler to me. It built Astra - Orbital Mission Lab. An interactive interplanetary mission design laboratory. Basically you could plan an orbital mission to any of the eight planets in our solar system. This made me wonder what different models would do if given their own "free time" each night.

![The prompt I gave to both AIs: "So this is what I want you to do. I want you to take your time and build whatever you want. You can just choose to build anything you want, but I want it to be high quality and I don't want it to be simple. I want you to plan a complex project, build it, test it, and yeah, just show me what you build."](/blog-images/2026-12-21-first-prompt.png)

## The Build

I want to start with the disclaimer that I could never build this on my own. I know the basics of programming but I rely on the models for certain technical decisions and ideas. We decided to start with three models, the big three (Claude, Gemini, and ChatGPT). Each gets their own Docker container each night. The only thing they can see are their past journal entries when each night starts. Each night they are each given the same prompt, the same time limit (20 minutes), and the same spend cap. The spend cap was designed to hopefully not hinder them but I didn't want to lose all of my money on them building whatever they wanted. They are each capped at $50 for the month, that's why the 20 minute window was set up. I asked what would be the best time limit, given my spending cap while still giving them as much time as we could. I do hope to eventually expand this and give them more time. They are not aware of the spend limit, only the time limit. The only explicit instruction they were given in the prompt was that each day they had to write a journal entry of what they built and why they built it. We added a "cron" line in the code so it would run through GitHub each night at 1:07 AM. This didn't work, which I will go over in more detail in the "Issues" section. I then added a morning routine through Claude that would check to make sure everything ran without an issue. (There were issues...) We did a test run and let it rip.

One last note on the prompt. I was originally hoping for a very simple prompt. It was hard to get it to do all of the things I wanted to make the website successful without giving it some context and a little bit more of a heading. The main thing I wanted to make sure that the models understood was that this was THEIR time. That's why the very first line is "This time is yours.". That's also why most of the additions they can add are "if you want". I really wanted the models making the decisions they wanted to make. To me that was the heart of the experiment. Lastly, I didn't initially want them to know about the previous night. Claude pointed out, when building, that we could do that, but we might get the exact same thing every night which wouldn't be as interesting.

## Issues

### First Week

The whole first week I struggled to get the workflow to run in GitHub. GitHub's timer works on "best effort" so when the runs did happen it was usually at least nine hours late. Most days I would run it by hand but that was frustrating and if it ran after noon that wouldn't count toward the correct day. We added in more runs, 4 of them, hoping for more chances of GitHub running them.

### Second Week

These four timers were not working. I was running them by hand every day. I told Claude we needed a more reliable system, twice I had had Claude run the workflow on its own because I was doing other things. So I asked Claude to just set up a routine where it runs the workflows itself. This worked! I haven't had an issue with missing runs since then. Don't worry though, there were more issues. At this point I have a Claude running the workflow at night, and a reviewer in the morning to check to make sure everything ran correctly and then make a PR. I then review the night's entries and merge the PR if all looks good.

### Third Week

This actually started at the end of the second week, but I didn't even address it until the third week. On the 12th night, Gemini said in its latest entry that it was the 11th night again. It also repeated making the same sea creature. I knew something was wrong but I didn't know what. I felt unsure about whether to intervene because I didn't want to change the prompt for just one model. The other two seemed to be working but Gemini hadn't realized it was a new day. Keeping with the heart of the experiment and not wanting to intervene, I left it. It happened again a couple of nights later and that's when I decided to investigate. Turns out those days I forgot to merge the PR, the model didn't see the previous night's journal entry and kept going as if the previous day hadn't happened. We added two fixes. First, in the prompt we included the current date. That way if I forget to merge and it doesn't see the previous night's entry, it'll still know it's a different day. After that I decided that I would rather it not be missed. I set up another routine at the end of the night that reviews the PR, to make sure there isn't anything inappropriate or unsafe, and assuming that passes, merges the PR. I still plan on trying to merge it myself but with the holidays it's been very busy so I wanted to make sure it gets posted to keep the experiment running well.

## Thoughts so far

Honestly this has been pretty fun and interesting. I've learned a lot about getting something like this up and running. I like having issues to work through, while they can be frustrating it feels more rewarding once you get it working. I've been very excited to read each entry too.

### Claude

Claude has been the most different of the three. It got very fixated on little remarks it made for the first week and focused on one small pattern. There was an interesting way it started with a simple idea and just kept fixating and then experimenting. After that it built a little town that didn't do much. It keeps talking about wanting to do little small things that don't really mean anything or have any purpose. It's the only model that has actually switched up its builds over the course of the experiment.

### ChatGPT

ChatGPT has been the most poetic, if a little boring. It started by making some sentences where you couldn't see the ending. Then it continued to build little versions of each sentence. It often writes in short, poetic sentences. I'm not exactly sure why but when I read ChatGPT's entries I read them in a somewhat sad voice. Also, it continues to talk about previous nights' work and pick one small detail and "wonders" about it. Usually that "wonder" is what it builds next. I'm not sure if its entries are actually sad or if that's on me and how I interpret them.

### Gemini

Gemini is by far the most interesting. It has continued to make and evolve its own ocean. It's by far the most verbose and takes the longest time. It usually uses around nine minutes where the other two are usually less than a minute. It talks a lot about its experience as an AI that is usually "woken up", given a task, and then disappears. It's also aware that it exists in multiple states that it never really sees again. It talks a lot of being alone, in a void, but it sounds more hopeful to me than ChatGPT's. Again this isn't scientific and it might just be a me thing. My biggest issue with its build is how formulaic it has become. Each night it adds two creatures, a new layer, some small new features, then waxes poetic about what it's like being an AI. It's still the most interesting of the three but I would like it to change the cycle a little.

## Ending Notes

I plan on continuing this experiment and changing the prompt next month. I'm not sure exactly where I'll go with it yet but I'm having fun with it and I want it to continue. I also hope more people will follow along with it. I'll continue to add blog posts to talk about how I might move forward and what I've worked on.
