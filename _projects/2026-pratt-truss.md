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
---

My proposed truss design is a six-panel Pratt truss that is 2.109 meters tall, made of Carbon Fiber Reinforced Polymer (CFRP) members. The members in tension are solid rods and the members in compression are square tubes.

<section id="method" class="truss-method" aria-labelledby="method-heading">
  <h2 id="method-heading">Method</h2>
  <ol>
    <li>Drew initial free body diagram, solved for distributed load, found reactions at supports. For the reactions, I included the self-weight of the truss, but for the initial method of joints analysis, I ignored the self-weight of the truss on the other pins for simplicity.</li>
    <li>My next step was creating an arbitrary design–from later research, I found this to be a 4-panel Pratt truss. My first step in analyzing this arbitrary design was to determine the force at each bottom pin due to the 30 kN applied load, w. I first divided the applied load by two, as I was only analyzing one side of the truss. Then, since the load is applied evenly across the truss, I modeled each 3m segment as receiving 3.75 kN of applied load. Lastly, I modeled each pin as receiving ½ of the applied load of each adjacent 3m segment. Thus, force on pins C, D, and E due to applied load is 3.75 kN, and force on pins A and B due to applied load is 1.875 kN.</li>
  </ol>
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
          <span>of 5</span>
        </div>
        <p class="viewer-status" data-page-status aria-live="polite">Initial free-body diagram</p>
        <a href="{{ '/assets/pratt-truss/drawn-work.pdf' | relative_url }}" target="_blank" rel="noopener">Open full PDF</a>
      </div>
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
      <noscript><p>Open the full PDF to see all five pages.</p></noscript>
      <script type="application/json" data-pages>
        [
          {"src":"{{ '/assets/pratt-truss/IMG_0067.PNG' | relative_url }}","alt":"Initial free-body diagram and distributed load calculation","label":"Initial free-body diagram"},
          {"src":"{{ '/assets/pratt-truss/IMG_0068.PNG' | relative_url }}","alt":"Support reaction diagram with the equivalent load at midspan","label":"Reactions at supports"},
          {"src":"{{ '/assets/pratt-truss/IMG_0069.PNG' | relative_url }}","alt":"Force balance and final support reactions","label":"Support reaction calculations"},
          {"src":"{{ '/assets/pratt-truss/IMG_0071.PNG' | relative_url }}","alt":"Four-panel Pratt truss sketch and applied load for one side","label":"Four-panel Pratt truss"},
          {"src":"{{ '/assets/pratt-truss/IMG_0070.PNG' | relative_url }}","alt":"Handwritten calculations for the applied load at each bottom pin","label":"Force at each pin"}
        ]
      </script>
    </div>
    <div class="force-transcription">
      <figure class="truss-fbd">
        <img src="{{ '/assets/pratt-truss/initial-fbd.png' | relative_url }}?v=axes" alt="Hand-drawn free-body diagram with coordinate axes, uniform load w over the 12 m span, pin A and roller B." width="1380" height="870">
        <figcaption>Initial free-body diagram</figcaption>
      </figure>
      <p><strong>Extracted from the handwritten work by AI for legibility.</strong></p>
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
      <section class="force-step" aria-labelledby="pin-forces-heading">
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
      </section>
      <details>
        <summary>AI disclosure</summary>
        <p>Prompt excerpt: “Leave my drawing as they are, but feel free to put a toggle for drawn work and Ai legibile for the working out of forces. make sure it is clear the text was extracted by ai.”</p>
        <p>The AI transcribed the equations above and formatted the page. It reread the screenshots to check the equations, units, reaction notation, and applied loads at the pins.</p>
      </details>
    </div>
  </fieldset>
</section>
