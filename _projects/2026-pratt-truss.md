---
layout: project
title: Pratt truss bridge
description: Six-panel pedestrian bridge truss designed with CFRP members.
course: ENGRD 2020 / Statics
technologies: [Statics, Truss analysis, CFRP]
image: /assets/pratt-truss/IMG_0067.PNG
imagealt: Hand-drawn free-body diagram showing a uniform load over a 12 m span.
image_width: 1488
image_height: 1910
work_viewer: true
permalink: /projects/pratt-truss/
sections:
  - id: method
    label: Method
  - id: force-work
    label: Force calculations
method_steps:
  - >-
    Drew initial free body diagram, solved for distributed load, found reactions at supports. For the reactions, I included the self-weight of the truss, but for the initial method of joints analysis, I ignored the self-weight of the truss on the other pins for simplicity.
  - >-
    My next step was creating an arbitrary design–from later research, I found this to be a 4-panel Pratt truss. My first step in analyzing this arbitrary design was to determine the force at each bottom pin due to the 30 kN applied load, w. I first divided the applied load by two, as I was only analyzing one side of the truss. Then, since the load is applied evenly across the truss, I modeled each 3m segment as receiving 3.75 kN of applied load. Lastly, I modeled each pin as receiving ½ of the applied load of each adjacent 3m segment. Thus, force on pins C, D, and E due to applied load is 3.75 kN, and force on pins A and B due to applied load is 1.875 kN.
  - >-
    I then found the force in each member in terms of height. At pins A and B, I used half of the support reactions, as I was only analyzing one side of the truss. Again, I ignored the self-weight of the truss. I only analyzed half the pins because the loading is symmetric. Therefore, the pin and member results can be applied to their mirrored counterparts.
---

My proposed truss design is a six-panel Pratt truss that is 2.109 meters tall, made of Carbon Fiber Reinforced Polymer (CFRP) members. The members in tension are solid rods and the members in compression are square tubes.

<section id="method" class="truss-method" aria-labelledby="method-heading">
  <h2 id="method-heading">Method</h2>
  <fieldset id="force-work" class="force-work">
    <legend>Force calculations</legend>
    <input type="radio" name="force-view" id="force-typed" checked>
    <label for="force-typed">AI transcription</label>
    <input type="radio" name="force-view" id="force-drawn">
    <label for="force-drawn">Full drawn work</label>
    <div class="work-viewer" data-work-viewer>
      <div class="viewer-toolbar">
        <div class="viewer-controls" data-viewer-controls hidden>
          <label for="truss-work-page">Page</label>
          <select id="truss-work-page" aria-label="Drawn work page"></select>
          <span>of 12</span>
        </div>
        <p class="viewer-status" data-page-status aria-live="polite">Initial free-body diagram</p>
        <a href="{{ '/assets/pratt-truss/drawn-work.pdf' | relative_url }}" target="_blank" rel="noopener">Open full PDF</a>
      </div>
      {%- for step in page.method_steps %}
        <p class="viewer-method-step" data-viewer-step="{{ forloop.index }}"{% unless forloop.first %} hidden{% endunless %}><strong>{{ forloop.index }}.</strong> {{ step | escape }}</p>
      {%- endfor %}
      <div class="viewer-stage">
        <a class="viewer-page" data-page-link href="{{ '/assets/pratt-truss/IMG_0067.PNG' | relative_url }}" aria-label="Open original page 1 at full size" target="_blank" rel="noopener">
          <img data-page-image src="{{ '/assets/pratt-truss/IMG_0067.PNG' | relative_url }}" alt="Initial free-body diagram and distributed load calculation" width="1488" height="1910">
        </a>
      </div>
      <div class="viewer-bottom">
        <a data-open-page href="{{ '/assets/pratt-truss/IMG_0067.PNG' | relative_url }}" target="_blank" rel="noopener">Open page full size</a>
        <div class="page-buttons" data-viewer-controls hidden>
          <button type="button" data-previous disabled>Previous</button>
          <button type="button" data-next>Next</button>
        </div>
      </div>
      <noscript><p>Open the full PDF to see all pages.</p></noscript>
      <script type="application/json" data-pages>
        [
          {"src":"{{ '/assets/pratt-truss/IMG_0067.PNG' | relative_url }}","alt":"Initial free-body diagram and distributed load calculation","label":"Initial free-body diagram","step":1},
          {"src":"{{ '/assets/pratt-truss/IMG_0068.PNG' | relative_url }}","alt":"Support reaction diagram with the equivalent load at midspan","label":"Reactions at supports","step":1},
          {"src":"{{ '/assets/pratt-truss/IMG_0069.PNG' | relative_url }}","alt":"Force balance and final support reactions","label":"Support reaction calculations","step":1},
          {"src":"{{ '/assets/pratt-truss/IMG_0071.PNG' | relative_url }}","alt":"Four-panel Pratt truss sketch and applied load for one side","label":"Four-panel Pratt truss","step":2},
          {"src":"{{ '/assets/pratt-truss/IMG_0070.PNG' | relative_url }}","alt":"Handwritten calculations for the applied load at each bottom pin","label":"Force at each pin","step":2},
          {"src":"{{ '/assets/pratt-truss/IMG_0072.PNG' | relative_url }}","alt":"Pin A free-body diagram and vertical force balance","label":"Pin A diagram","step":3},
          {"src":"{{ '/assets/pratt-truss/IMG_0073.PNG' | relative_url }}","alt":"Pin A compression force and horizontal force balance","label":"Pin A force balances","step":3},
          {"src":"{{ '/assets/pratt-truss/IMG_0074.PNG' | relative_url }}","alt":"Pin A tension force and the free-body diagram at Pin C","label":"Pin A result and Pin C diagram","step":3},
          {"src":"{{ '/assets/pratt-truss/IMG_0075.PNG' | relative_url }}","alt":"Pin C horizontal and vertical force balances","label":"Pin C force balances","step":3},
          {"src":"{{ '/assets/pratt-truss/IMG_0076.PNG' | relative_url }}","alt":"Pin F free-body diagram and vertical force balance","label":"Pin F diagram","step":3},
          {"src":"{{ '/assets/pratt-truss/IMG_0077.PNG' | relative_url }}","alt":"Pin F diagonal member force and horizontal force balance","label":"Pin F force balances","step":3},
          {"src":"{{ '/assets/pratt-truss/IMG_0078.PNG' | relative_url }}","alt":"Pin F horizontal compression force in terms of height","label":"Pin F result","step":3}
        ]
      </script>
    </div>
    <div class="force-transcription">
      <p><strong>Typed equations extracted from the handwritten work by AI for legibility.</strong></p>
      <ol class="method-steps">
        <li class="force-step">
          <p class="method-step-copy">{{ page.method_steps[0] | escape }}</p>
          <figure class="truss-fbd">
            <img src="{{ '/assets/pratt-truss/initial-fbd.png' | relative_url }}?v=axes" alt="Hand-drawn free-body diagram with coordinate axes, uniform load w over the 12 m span, pin A and roller B." width="1380" height="870">
            <figcaption>Initial free-body diagram</figcaption>
          </figure>
          <h3>Solve for <i>w</i></h3>
          <p class="equation"><i>w</i>(12 m) = 30 kN<br><i>w</i> = 30 kN / 12 m = 2.5 kN/m</p>
          <h3>Find reactions at supports</h3>
          <figure class="truss-fbd">
            <img src="{{ '/assets/pratt-truss/support-reactions-fbd.png' | relative_url }}" alt="Hand-drawn support reaction diagram with coordinate axes, reactions at A and B, and 30 kN plus truss self-weight at midspan." width="1422" height="928" loading="lazy">
            <figcaption>Support reaction free-body diagram</figcaption>
          </figure>
          <p class="equation">30 kN + <i>W</i><sub>t</sub> at 6 m<br><i>W</i><sub>t</sub> = self-weight of truss</p>
          <p class="equation">&Sigma;<i>F</i><sub>x</sub> = 0 &rarr; <i>A</i><sub>x</sub> = 0<br>
            &Sigma;<i>F</i><sub>y</sub> = 0, with <i>A</i><sub>y</sub> = <i>B</i><sub>y</sub> by symmetry<br>
            2<i>A</i><sub>y</sub> &minus; 30 kN &minus; <i>W</i><sub>t</sub> = 0<br>
            <i>A</i><sub>y</sub> = <i>B</i><sub>y</sub> = 15 kN + <i>W</i><sub>t</sub>/2
          </p>
        </li>
        <li class="force-step">
          <p class="method-step-copy">{{ page.method_steps[1] | escape }}</p>
          <figure class="truss-fbd">
            <img src="{{ '/assets/pratt-truss/four-panel-fbd.png' | relative_url }}?v=axes" alt="Hand-drawn four-panel Pratt truss with coordinate axes, four 3 m segments and a 15 kN load for one side." width="1450" height="1013" loading="lazy">
            <figcaption>Four-panel Pratt truss</figcaption>
          </figure>
          <h3 id="pin-forces-heading">Force at each pin</h3>
          <p class="equation">One side: 30 kN / 2 = 15 kN<br>
            Each 3 m segment: 15 kN / 4 = 3.75 kN<br>
            C, D, E: (3.75 kN / 2) &times; 2 = 3.75 kN each<br>
            A, B: 3.75 kN / 2 = 1.875 kN each
          </p>
        </li>
        <li class="force-step">
          <p class="method-step-copy">{{ page.method_steps[2] | escape }}</p>
          <h3 id="height-forces-heading">Analyze effect of height</h3>
          <p class="equation">sin &theta; = <i>h</i> / &radic;[(3 m)&sup2; + <i>h</i>&sup2;]<br>tan &theta; = <i>h</i> / (3 m)</p>
          <h4>Pin A <span class="mirrored-pin">(applies to pin B)</span></h4>
          <figure class="truss-fbd">
            <img src="{{ '/assets/pratt-truss/pin-a.png' | relative_url }}" alt="Pin A free-body diagram with members AF and AC and the net upward load." width="1418" height="984" loading="lazy">
          </figure>
          <p class="equation"><i>A</i><sub>y</sub>/2 &minus; <i>W</i><sub>A</sub> = 7.5 kN &minus; 1.875 kN = 5.625 kN<br>
            &Sigma;<i>F</i><sub>y</sub> = 0 &rarr; <i>T</i><sub>AF</sub> sin &theta; + 5.625 kN = 0<br>
            <i>T</i><sub>AF</sub> = &minus;5.625 kN / sin &theta; = &minus;(5.625 kN)&radic;[(3 m)&sup2; + <i>h</i>&sup2;] / <i>h</i> (compression)<br>
            &Sigma;<i>F</i><sub>x</sub> = 0 &rarr; <i>T</i><sub>AF</sub> cos &theta; + <i>T</i><sub>AC</sub> = 0<br>
            <i>T</i><sub>AC</sub> = (5.625 kN)(3 m / <i>h</i>) (tension)
          </p>
          <h4>Pin C <span class="mirrored-pin">(applies to pin E)</span></h4>
          <figure class="truss-fbd">
            <img src="{{ '/assets/pratt-truss/pin-c.png' | relative_url }}" alt="Pin C free-body diagram with members AC, CD and CF and the downward 3.75 kN pedestrian load." width="1460" height="969" loading="lazy">
          </figure>
          <p class="equation">&Sigma;<i>F</i><sub>x</sub> = 0 &rarr; <i>T</i><sub>CD</sub> = <i>T</i><sub>AC</sub> = (5.625 kN)(3 m / <i>h</i>)<br>
            &Sigma;<i>F</i><sub>y</sub> = 0 &rarr; <i>T</i><sub>CF</sub> &minus; 3.75 kN = 0<br>
            <i>T</i><sub>CF</sub> = 3.75 kN
          </p>
          <h4>Pin F <span class="mirrored-pin">(applies to pin H)</span></h4>
          <figure class="truss-fbd">
            <img src="{{ '/assets/pratt-truss/pin-f.png' | relative_url }}" alt="Pin F free-body diagram showing the member forces along AF, CF, DF and FG." width="897" height="1119" loading="lazy">
          </figure>
          <p class="equation"><i>T</i><sub>DF</sub> = 1.875 kN / sin &theta; = (1.875 kN)&radic;[(3 m)&sup2; + <i>h</i>&sup2;] / <i>h</i><br>
            &Sigma;<i>F</i><sub>x</sub> = 0 &rarr; [(5.625 kN + 1.875 kN) / sin &theta;] cos &theta; + <i>T</i><sub>FG</sub> = 0<br>
            <i>T</i><sub>FG</sub> = &minus;7.5 kN / tan &theta; = &minus;(22.5 kN&middot;m) / <i>h</i> (compression)
          </p>
        </li>
      </ol>
      <details>
        <summary>AI disclosure</summary>
        <p>Prompt excerpt: “Leave my drawing as they are, but feel free to put a toggle for drawn work and Ai legibile for the working out of forces. make sure it is clear the text was extracted by ai.”</p>
        <p>The AI transcribed the equations above and formatted the page. It checked the typed equations against the screenshots and used the final expression at Pin F because an intermediate line has a sign discrepancy.</p>
      </details>
    </div>
  </fieldset>
</section>
