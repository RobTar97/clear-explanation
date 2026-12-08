# Four ELI5 examples by subject

Each prompt asked for an explanation for a curious beginner in 150 words or fewer. The [subject guide](../clear-explanation/references/subject-guide.md) helped choose the technique. The answers below were lightly edited for publication. To rerun the prompts, use cases 6–9 in the [evaluation suite](../evals/evals.json).

| Subject | Technique selected | What it makes visible |
| --- | --- | --- |
| [Science](#science-why-is-the-sky-blue-by-day-and-red-at-sunset) | Mechanism using two paths | How the same scattering process gives different colors as sunlight travels through more air |
| [Math](#math-why-can-averaging-two-class-averages-give-the-wrong-result) | Worked example | How different class sizes change the combined average |
| [Software](#software-what-does-dns-do-when-i-type-a-website-name) | Mechanism using a request walkthrough | Who finds the address and who requests the page |
| [Language learning](#language-learning-ive-lived-or-i-lived) | Matched comparison | How the verb form changes the time meaning while the place and duration stay fixed |

## Science: Why is the sky blue by day and red at sunset?

Air scatters blue light more easily than red light. Scattering sends light in different directions. How far sunlight travels through the air changes which colors reach your eyes.

When the Sun is high, air scatters blue light across the sky. Some of that light reaches your eyes from many directions, giving the clear sky its blue color.

At sunset, sunlight takes a longer, slanting path through the air. More blue light scatters away from that path, so red and orange make up more of the light reaching you from the Sun's direction. [National Weather Service](https://www.weather.gov/fgz/SkyBlue)

**Technique — Mechanism.** Follow sunlight along two paths to show how the same process produces both colors.

![A side-by-side diagram traces a shorter daytime path and a longer sunset path. Blue light scatters in both cases. Along the longer path, more blue light scatters away, leaving warmer light from the Sun's direction.](images/sky-colors.gif)

## Math: Why can averaging two class averages give the wrong result?

Averaging the two class averages gives each **class** an equal say. An average across all students gives each **student** an equal say.

| Class | Students | Average score | Total points |
| --- | ---: | ---: | ---: |
| A | 2 | 60 | 120 |
| B | 6 | 100 | 600 |

The average of the two class averages is `(60 + 100) ÷ 2 = 80`. But the eight students earned `120 + 600 = 720` points, so their combined average is `720 ÷ 8 = 90`.

Add the total points and divide by the total number of students. When the classes are the same size, averaging the class averages also works.

**Technique — Worked example.** The numbers make it easy to see why the larger class contributes more to the combined average.

![A table first averages the two class averages to get 80. It then multiplies each average by its class size to get 120 and 600 total points. Dividing all 720 points by eight students gives the combined average of 90.](images/class-averages.gif)

## Software: What does DNS do when I type a website name?

DNS helps your browser turn a name like `example.com` into an **IP address**, the network address it uses to connect.

Your browser can start with an address it already has saved. If it needs a lookup, your device asks a service called a **DNS resolver**. The resolver can use a saved answer of its own or ask other DNS servers until it finds the address. Once the browser has an address, it connects and asks for the page. [Cloudflare's guide to DNS](https://www.cloudflare.com/learning/dns/what-is-dns/)

**Technique — Mechanism.** Follow one request to show which part finds the address and which part fetches the page.

![The browser asks a resolver to look up example.com. The resolver queries DNS servers and returns the IP address. The browser then sends a separate page request to the web server.](images/dns-lookup.gif)

## Language learning: I’ve lived or I lived?

Both sentences describe five years in Tokyo. The verb form tells you where those years sit in time.

- “**I’ve lived** in Tokyo for five years” usually means those years lead up to today and you still live there.
- “**I lived** in Tokyo for five years” presents the five-year stay as a finished period. You might say this while talking about where you lived before moving to Osaka. [British Council's guide to talking about the past](https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/talking-about-past)

**Technique — Matched comparison.** Keep the city and the duration the same so the learner can see what changes with the verb form.

![Two equal-length timelines compare the same five-year duration. The line for I've lived in Tokyo reaches Now. The line for I lived in Tokyo ends earlier.](images/tokyo-tense.gif)
