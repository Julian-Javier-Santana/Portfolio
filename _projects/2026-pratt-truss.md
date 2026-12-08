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
    <li>Drew initial free body diagram, solved for distributed load, found reactions at supports.</li>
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
          <span>of 3</span>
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
      <noscript><p><a href="{{ '/assets/pratt-truss/IMG_0068.PNG' | relative_url }}">Page 2</a> · <a href="{{ '/assets/pratt-truss/IMG_0069.PNG' | relative_url }}">Page 3</a></p></noscript>
      <script type="application/json" data-pages>
        [
          {"src":"{{ '/assets/pratt-truss/IMG_0067.PNG' | relative_url }}","alt":"Initial free-body diagram and distributed load calculation","label":"Initial free-body diagram"},
          {"src":"{{ '/assets/pratt-truss/IMG_0068.PNG' | relative_url }}","alt":"Support reaction diagram with the equivalent load at midspan","label":"Reactions at supports"},
          {"src":"{{ '/assets/pratt-truss/IMG_0069.PNG' | relative_url }}","alt":"Force balance and final support reactions","label":"Support reaction calculations"}
        ]
      </script>
    </div>
    <div class="force-transcription">
      <figure class="truss-fbd">
        <img src="{{ '/assets/pratt-truss/initial-fbd.png' | relative_url }}" alt="Hand-drawn free-body diagram with uniform load w over the 12 m span, pin A and roller B." width="1180" height="498">
        <figcaption>Initial free-body diagram</figcaption>
      </figure>
      <p><strong>Extracted from the handwritten work by AI for legibility.</strong></p>
      <h3>Solve for <i>w</i></h3>
      <p class="equation"><i>w</i>(12 m) = 30 kN<br><i>w</i> = 30 kN / 12 m = 2.5 kN/m</p>
      <h3>Find reactions at supports</h3>
      <p class="equation">30 kN + <i>W</i><sub>t</sub> at 6 m<br><i>W</i><sub>t</sub> = self-weight of truss</p>
      <p class="equation">&Sigma;<i>F</i><sub>x</sub> = 0 &rarr; <i>A</i><sub>x</sub> = 0<br>
        &Sigma;<i>F</i><sub>y</sub> = 0, with <i>A</i><sub>y</sub> = <i>B</i><sub>y</sub> by symmetry<br>
        2<i>A</i><sub>y</sub> &minus; 30 kN &minus; <i>W</i><sub>t</sub> = 0<br>
        <i>A</i><sub>y</sub> = <i>B</i><sub>y</sub> = 15 kN + <i>W</i><sub>t</sub>/2
      </p>
      <details>
        <summary>AI disclosure</summary>
        <p>Prompt excerpt: “Leave my drawing as they are, but feel free to put a toggle for drawn work and Ai legibile for the working out of forces. make sure it is clear the text was extracted by ai.”</p>
        <p>The AI transcribed the equations above and formatted the page. It reread the screenshots to check the equations, units, and reaction notation.</p>
      </details>
    </div>
  </fieldset>
</section>
