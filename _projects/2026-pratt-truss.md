---
layout: project
title: Statics Portfolio Problem
description: Six-panel pedestrian bridge truss with CFRP tension rods and beryllium compression tubes.
course: ENGRD 2020 / Statics
technologies: [Statics, Truss analysis, CFRP]
image: /assets/pratt-truss/truzme-final-design.png
imagealt: Six-panel Pratt truss drawn in Truzme, with PX35 rods in red, beryllium tubes in blue, and six 2 m panels.
image_width: 1443
image_height: 470
work_viewer: true
permalink: /projects/pratt-truss/
sections:
  - id: member-schedule
    label: Final member dimensions
  - id: method
    label: Method
  - id: force-work
    label: Force calculations
  - id: unit-load
    label: Unit-load analysis
  - id: limitations
    label: Limitations
method_steps:
  - >-
    Drew initial free body diagram, solved for distributed load, found reactions at supports. For the reactions, I included the self-weight of the truss, but for the initial method of joints analysis, I ignored the self-weight of the truss on the other pins for simplicity.
  - >-
    My next step was creating an arbitrary design–from later research, I found this to be a 4-panel Pratt truss. My first step in analyzing this arbitrary design was to determine the force at each bottom pin due to the 30 kN applied load, w. I first divided the applied load by two, as I was only analyzing one side of the truss. Then, since the load is applied evenly across the truss, I modeled each 3m segment as receiving 3.75 kN of applied load. Lastly, I modeled each pin as receiving ½ of the applied load of each adjacent 3m segment. Thus, force on pins C, D, and E due to applied load is 3.75 kN, and force on pins A and B due to applied load is 1.875 kN.
  - >-
    I then found the force in each member in terms of height. At pins A and B, I used half of the support reactions, as I was only analyzing one side of the truss. Again, I ignored the self-weight of the truss. I only analyzed half the pins because the loading is symmetric. Therefore, the pin and member results can be applied to their mirrored counterparts.
  - >-
    Next, I determined the weight of the truss as a function of height. For this initial analysis, I chose a placeholder material of ASTM-A36 structural steel from the textbook. I found its material properties and assumed a solid, circular cross-section. I checked yielding for every member and applied buckling only to members in compression. For tension members, I used the minimum diameter required to resist yielding. For compression members, I used the larger of the two minimum diameters. Then, I derived an equation for the weight of the member as a function of height, using density, diameter as a function of height, acceleration due to gravity, and length as a function of height.
  - >-
    Then, I prompted an LLM to create a simple Python script to calculate the weight of my 4-panel Pratt truss at many different heights to create a graph for my equation of weight as a function of height, as well as a table displaying the calculated properties of the members at the location of minimum weight. The inputs for this Python script are E, ρ, g, and σ_y. I also input the tensions of each member as a function of height, as well as length of each member as a function of height. I verified the results of the AI by running the calculations for the output minimum height myself. I also looked over the code to check for mistakes, as it was similar to a project I did in CS1112. I did not include member DG, as without considering self-weight, DG is a zero-force member.
  - >-
    Then, I considered that deflection may be a relevant failure mode, potentially changing the diameter of the rods–potentially changing the ideal height. I performed unit load analysis on pin C (because loading is symmetrical, deflection at C is the same as at point E) and on point D. I found both are well below 25 mm, so deflection is not currently relevant to the height analysis. I calculated the virtual force ratio for each member individually and used a spreadsheet to bulk calculate deflections.
  - >-
    I then moved on to comparing cross-section designs. I considered both square and circular cross-sections, as both shapes distribute mass far from the bending axes, maximizing moment of inertia per unit area–a proxy for mass.
  - >-
    Next, I began looking into multiple truss layouts. As I wanted to minimize the amount of designs I would have to analyze, I began looking for established results. In a master’s thesis on steel truss optimization, Victor Andersson and Cecilia Hillberg found that a Pratt truss was the lightest of the layouts they tested at a 10 m span. Their Howe design was only 4% heavier, so I decided to analyze it as well. First, I calculated the tensions in each member as a function of height, using the same material and cross-section design as I did for the initial, four panel Pratt truss. Then, reusing my equation for weight as a function of height, I put each result into my Python script. This time, I asked the LLM to plot all three designs on the same graph.
---

<figure class="truss-design-figure">
  <a href="{{ page.image | relative_url }}" aria-label="Open the full-size Truzme drawing">
    <img src="{{ page.image | relative_url }}" alt="{{ page.imagealt | escape }}" width="{{ page.image_width }}" height="{{ page.image_height }}">
  </a>
  <figcaption>Made in Truzme</figcaption>
</figure>

My final design uses two identical six-panel Pratt trusses spanning 12.00 m, with a 2.00 m truss height, 2.00 m panel spacing, and a 2.00 m bridge width. The tension members are solid round ZOLTEK PX35 CFRP rods, and the compression members are S-200-F beryllium square tubes with 1.960 mm walls. Each side truss weighs 81.850 N (8.344 kg). The two longitudinal trusses have a combined weight of 163.7 N and a mass of 16.7 kg (36.8 lb). Under the 30 kN pedestrian load and truss self-weight, the walkway deflects 23.798 mm at midspan. The lowest calculated factor of safety is 2.036 for buckling of member EJ.

<section class="member-schedule" aria-labelledby="member-schedule">
  <h2 id="member-schedule">Final member dimensions</h2>
  <div class="table-scroll" role="region" aria-label="Member dimensions and weights for one side truss" tabindex="0">
    <table>
      <thead>
        <tr>
          <th scope="col">Material inputs</th>
          <th scope="col">Members</th>
          <th scope="col">Cross section</th>
          <th scope="col">Length (m)</th>
          <th scope="col">Weight per member (N)</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <th scope="rowgroup" rowspan="6">
            ZOLTEK PX35 CFRP
            <dl class="member-material-properties">
              <dt>Density</dt><dd>1,600 kg/m&sup3;</dd>
              <dt>Tensile modulus</dt><dd>150 GPa</dd>
              <dt>Tensile strength limit</dt><dd>2,200 MPa</dd>
            </dl>
            <a href="https://zoltek.com/wp-content/uploads/TDS_PX35_Pultruded_Profiles.pdf">ZOLTEK datasheet</a>
          </th>
          <th scope="row">AC / GB</th><td>Solid round rod, Ø6.273 mm</td><td>2.000</td><td>0.970</td>
        </tr>
        <tr><th scope="row">CD / FG</th><td>Solid round rod, Ø6.273 mm</td><td>2.000</td><td>0.970</td></tr>
        <tr><th scope="row">DE / EF</th><td>Solid round rod, Ø7.934 mm</td><td>2.000</td><td>1.552</td></tr>
        <tr><th scope="row">CH / GL</th><td>Solid round rod, Ø3.967 mm</td><td>2.000</td><td>0.388</td></tr>
        <tr><th scope="row">DH / FL</th><td>Solid round rod, Ø5.778 mm</td><td>2.828</td><td>1.164</td></tr>
        <tr><th scope="row">EI / EK</th><td>Solid round rod, Ø3.336 mm</td><td>2.828</td><td>0.388</td></tr>
      </tbody>
      <tbody>
        <tr>
          <th scope="rowgroup" rowspan="5">
            S-200-F beryllium
            <dl class="member-material-properties">
              <dt>Density</dt><dd>1,850 kg/m&sup3;</dd>
              <dt>Modulus used for buckling</dt><dd>290 GPa</dd>
              <dt>Compressive strength limit</dt><dd>283 MPa</dd>
            </dl>
            <a href="https://publications.anl.gov/anlpubs/2020/09/163045.pdf#page=31">Argonne, Table 3.1</a>
          </th>
          <th scope="row">AH / LB</th><td>37.160 mm square tube, 1.960 mm wall</td><td>2.828</td><td>14.164</td>
        </tr>
        <tr><th scope="row">HI / KL</th><td>31.059 mm square tube, 1.960 mm wall</td><td>2.000</td><td>8.281</td></tr>
        <tr><th scope="row">IJ / JK</th><td>32.228 mm square tube, 1.960 mm wall</td><td>2.000</td><td>8.613</td></tr>
        <tr><th scope="row">DI / FK</th><td>16.437 mm square tube, 1.960 mm wall</td><td>2.000</td><td>4.120</td></tr>
        <tr><th scope="row">EJ</th><td>4.178 mm square tube, 1.960 mm wall</td><td>2.000</td><td>0.631</td></tr>
      </tbody>
      <tfoot>
        <tr><th scope="row" colspan="4">Total per side truss (N)</th><td>81.850</td></tr>
      </tfoot>
    </table>
  </div>
</section>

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
          <span>of 17</span>
        </div>
        <p class="viewer-status" data-page-status aria-live="polite">Initial free-body diagram</p>
        <a href="{{ '/assets/pratt-truss/drawn-work.pdf' | relative_url }}" target="_blank" rel="noopener">Open full PDF</a>
        <a href="{{ '/assets/pratt-truss/unit-load-analysis.pdf' | relative_url }}" target="_blank" rel="noopener">Unit-load notes (PDF)</a>
      </div>
      {%- for step in page.method_steps %}
        <p class="viewer-method-step" data-viewer-step="{{ forloop.index }}"{% unless forloop.first %} hidden{% endunless %}><strong>{{ forloop.index }}.</strong> {{ step | escape | replace: 'σ_y', '&sigma;<sub>y</sub>' }}</p>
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
          {"src":"{{ '/assets/pratt-truss/IMG_0078.PNG' | relative_url }}","alt":"Pin F horizontal compression force in terms of height","label":"Pin F result","step":3},
          {"src": "{{ '/assets/pratt-truss/IMG_0079.PNG' | relative_url }}", "alt": "ASTM A36 steel properties", "label": "ASTM A36 steel properties", "step": 4},
          {"src": "{{ '/assets/pratt-truss/IMG_0080.PNG' | relative_url }}", "alt": "Euler buckling diameter", "label": "Euler buckling diameter", "step": 4},
          {"src": "{{ '/assets/pratt-truss/IMG_0081.PNG' | relative_url }}", "alt": "Yield criterion", "label": "Yield criterion", "step": 4},
          {"src": "{{ '/assets/pratt-truss/IMG_0082.PNG' | relative_url }}", "alt": "Yield diameter and member weight", "label": "Yield diameter and member weight", "step": 4},
          {"src": "{{ '/assets/pratt-truss/IMG_0083.PNG' | relative_url }}", "alt": "Member weight as a function of height", "label": "Member weight as a function of height", "step": 4}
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
        <li class="force-step">
          <p class="method-step-copy">{{ page.method_steps[3] | escape }}</p>
          <h3>Minimum diameter and member weight</h3>
          <p class="equation"><i>E</i> = 200 GPa<br>&rho; = 7860 kg/m&sup3;<br><i>g</i> = 9.81 m/s&sup2;<br>&sigma;<sub>y</sub> = 250 MPa<br><i>n</i> = 2</p>
          <p class="equation"><i>d</i><sub>buckling</sub> = [128|<i>F</i>(<i>h</i>)|<i>L</i>(<i>h</i>)&sup2; / (&pi;&sup3;<i>E</i>)]<sup>1/4</sup> (compression only)<br>
            <i>d</i><sub>yield</sub> = [8|<i>F</i>(<i>h</i>)| / (&pi;&sigma;<sub>y</sub>)]<sup>1/2</sup><br>
            <i>d</i>(<i>h</i>) = <i>d</i><sub>yield</sub> (tension)<br>
            <i>d</i>(<i>h</i>) = max(<i>d</i><sub>buckling</sub>, <i>d</i><sub>yield</sub>) (compression)<br>
            <i>W</i>(<i>h</i>) = [&pi;<i>d</i>(<i>h</i>)&sup2; / 4] <i>L</i>(<i>h</i>) &rho;<i>g</i>
          </p>
        </li>
        <li class="force-step">
          <p class="method-step-copy">{{ page.method_steps[4] | escape | replace: 'σ_y', '&sigma;<sub>y</sub>' }}</p>
          <details class="llm-prompt">
            <summary>LLM prompt</summary>
            <p>&ldquo;create a simple python script to calculate the weight of my 4-panel Pratt truss at many different heights to create a graph for my equation of weight as a function of height(in meters), as well as a table displaying the calculated properties of the members at the location of minimum weight. Test heights from 2 to 3 meters. Apply buckling only to members in compression. Use values E = 200 Gpa, rho = 7860 kg/m^3, yield strength = 250 Mpa. Attached are images of my truss, my equations for weight, tension, and length of each member as a function of height. Multiply the final number by 4, as my equations are for only half the members of one side of my truss.&rdquo;</p>
          </details>
          {% assign sweep = site.data.pratt_truss_height_sweep -%}
          <h3 id="height-sweep">LLM output</h3>
          <p><strong>Minimum sampled weight: {{ sweep.weight_kN }} kN at {{ sweep.height_m }} m.</strong></p>
          <p class="calculation-note">Preliminary ASTM A36 steel trial. Heights sampled every 0.001 m from 2.000 to 3.000 m. The script checks yielding for all listed members and buckling for members in compression. It multiplies the listed weights by four.</p>
          <figure class="height-sweep-plot">
            <img src="{{ '/assets/pratt-truss/height-sweep.png' | relative_url }}?v=compression-only" alt="Weight versus height from 2 to 3 meters for the four-panel steel truss, with a minimum of 2.650 kN at 2.244 m." width="1440" height="810" loading="lazy">
          </figure>
          <div class="table-scroll" role="region" aria-label="Member properties at minimum sampled weight" tabindex="0">
            <table class="height-sweep-table">
              <caption>One mirrored half of one longitudinal truss at {{ sweep.height_m }} m</caption>
              <thead><tr><th scope="col">Member</th><th scope="col">Length (m)</th><th scope="col">Force (kN)</th><th scope="col">Buckling diameter (mm)</th><th scope="col">Yield diameter (mm)</th><th scope="col">Selected diameter (mm)</th><th scope="col">Weight (N)</th></tr></thead>
              <tbody>
              {%- for row in sweep.members %}
                <tr><th scope="row">{{ row.member }}</th><td>{{ row.length_m | round: 3 }}</td><td>{{ row.force_kN | round: 3 }}</td><td>{% if row.buckling_mm %}{{ row.buckling_mm | round: 2 }}{% else %}&mdash;{% endif %}</td><td>{{ row.yield_mm | round: 2 }}</td><td>{{ row.diameter_mm | round: 2 }}</td><td>{{ row.weight_N | round: 2 }}</td></tr>
              {%- endfor %}
              </tbody>
            </table>
          </div>
          <p class="calculation-note">Positive force is tension. Negative force is compression. The total covers the six listed members and their counterparts.</p>
          <p><a href="{{ '/assets/pratt-truss/height_sweep.py' | relative_url }}?v=compression-only" download>Download Python script</a></p>
        </li>
        <li class="force-step" id="unit-load">
          <p class="method-step-copy">{{ page.method_steps[5] | escape }}</p>
          <h3>Unit-load analysis</h3>
          <p><a href="{{ '/assets/pratt-truss/unit-load-analysis.pdf' | relative_url }}">Original handwritten notes (PDF)</a></p>
          <figure class="truss-fbd unit-load-diagram">
            <img src="{{ '/assets/pratt-truss/unit-load-real.png' | relative_url }}" alt="Handwritten real-load diagram for one side of the four-panel Pratt truss, with coordinate axes, five pedestrian pin loads, and 7.5 kN reactions at A and B." width="1010" height="803" loading="lazy">
            <figcaption>Real loading, ignoring self-weight</figcaption>
          </figure>
          <p class="equation"><i>h</i> = 2.244 m, <i>E</i> = 200 GPa<br>
            <i>A</i><sub>i</sub> = &pi;<i>d</i><sub>i</sub>&sup2; / 4<br>
            <i>n</i><sub>i</sub> = virtual member force / unit load<br>
            &delta; = &Sigma;<sub>i</sub> <i>n</i><sub>i</sub><i>F</i><sub>i</sub><i>L</i><sub>i</sub> / (<i>E</i><i>A</i><sub>i</sub>)
          </p>
          {%- assign unit_load_pins = 'C,D' | split: ',' %}
          {%- for pin in unit_load_pins %}
          <section class="unit-load-case" aria-labelledby="unit-load-{{ pin | downcase }}">
            <h4 id="unit-load-{{ pin | downcase }}">Virtual load at {{ pin }}</h4>
            {%- if pin == 'C' %}
            <figure class="truss-fbd">
              <img src="{{ '/assets/pratt-truss/unit-load-c.png' | relative_url }}" alt="Original diagram of a downward unit load at C, 3 m from support A." width="985" height="586" loading="lazy">
              <figcaption>Unit load at C</figcaption>
            </figure>
            <p class="equation">&Sigma;<i>M</i><sub>A</sub> = 0 &rarr; &minus;1(3 m) + <i>B</i><sub>y</sub>(12 m) = 0 &rarr; <i>B</i><sub>y</sub> = 0.25<br>
              &Sigma;<i>F</i><sub>y</sub> = 0 &rarr; <i>A</i><sub>y</sub> = 1 &minus; 0.25 = 0.75<br>
              &Sigma;<i>F</i><sub>x</sub> = 0 &rarr; <i>A</i><sub>x</sub> = 0
            </p>
            <details class="unit-load-details">
              <summary>Member-force calculations for load at C</summary>
              <div class="unit-pin-diagrams">
                <figure>
                  <img src="{{ '/assets/pratt-truss/unit-pin-c-a.png' | relative_url }}" alt="Handwritten free-body diagram of pin A with the virtual load at C." width="345" height="432" loading="lazy">
                  <figcaption>Pin A</figcaption>
                </figure>
                <figure>
                  <img src="{{ '/assets/pratt-truss/unit-pin-c-c.png' | relative_url }}" alt="Handwritten free-body diagram of pin C with the virtual load at C." width="540" height="458" loading="lazy">
                  <figcaption>Pin C</figcaption>
                </figure>
                <figure>
                  <img src="{{ '/assets/pratt-truss/unit-pin-c-f.png' | relative_url }}" alt="Handwritten free-body diagram of pin F with the virtual load at C." width="614" height="404" loading="lazy">
                  <figcaption>Pin F</figcaption>
                </figure>
                <figure>
                  <img src="{{ '/assets/pratt-truss/unit-pin-c-g.png' | relative_url }}" alt="Handwritten free-body diagram of pin G with the virtual load at C." width="587" height="446" loading="lazy">
                  <figcaption>Pin G</figcaption>
                </figure>
                <figure>
                  <img src="{{ '/assets/pratt-truss/unit-pin-c-d.png' | relative_url }}" alt="Handwritten free-body diagram of pin D with the virtual load at C." width="548" height="341" loading="lazy">
                  <figcaption>Pin D</figcaption>
                </figure>
                <figure>
                  <img src="{{ '/assets/pratt-truss/unit-pin-c-h.png' | relative_url }}" alt="Handwritten free-body diagram of pin H with the virtual load at C." width="552" height="373" loading="lazy">
                  <figcaption>Pin H</figcaption>
                </figure>
                <figure>
                  <img src="{{ '/assets/pratt-truss/unit-pin-c-e.png' | relative_url }}" alt="Handwritten free-body diagram of pin E with the virtual load at C." width="573" height="342" loading="lazy">
                  <figcaption>Pin E</figcaption>
                </figure>
              </div>
              <p class="equation">A: <i>n</i><sub>AF</sub> = &minus;0.75 / sin &theta; &asymp; &minus;1.25, <i>n</i><sub>AC</sub> = &minus;<i>n</i><sub>AF</sub> cos &theta; &asymp; 1<br>
                C: <i>n</i><sub>CF</sub> = 1, <i>n</i><sub>CD</sub> = <i>n</i><sub>AC</sub> &asymp; 1<br>
                F: 0.75 &minus; 1 &minus; <i>n</i><sub>DF</sub> sin &theta; = 0 &rarr; <i>n</i><sub>DF</sub> &asymp; &minus;0.42<br>
                F: <i>n</i><sub>FG</sub> = (<i>n</i><sub>AF</sub> &minus; <i>n</i><sub>DF</sub>) cos &theta; &asymp; &minus;0.66<br>
                G: <i>n</i><sub>GH</sub> = <i>n</i><sub>FG</sub> &asymp; &minus;0.66, <i>n</i><sub>GD</sub> = 0<br>
                D: <i>n</i><sub>DH</sub> = &minus;<i>n</i><sub>DF</sub> &asymp; 0.42, <i>n</i><sub>DE</sub> = <i>n</i><sub>CD</sub> &minus; (<i>n</i><sub>DH</sub> &minus; <i>n</i><sub>DF</sub>) cos &theta; &asymp; 0.33<br>
                H: <i>n</i><sub>BH</sub> = <i>n</i><sub>DH</sub> + <i>n</i><sub>GH</sub> / cos &theta; &asymp; &minus;0.42, <i>n</i><sub>HE</sub> = 0<br>
                E: <i>n</i><sub>EB</sub> = <i>n</i><sub>DE</sub> &asymp; 0.33
              </p>
            </details>
            {%- else %}
            <figure class="truss-fbd">
              <img src="{{ '/assets/pratt-truss/unit-load-d.png' | relative_url }}" alt="Original diagram of a downward unit load at midspan D, 6 m from each support." width="985" height="810" loading="lazy">
              <figcaption>Unit load at D</figcaption>
            </figure>
            <p class="equation">&Sigma;<i>F</i><sub>x</sub> = 0 &rarr; <i>A</i><sub>x</sub> = 0<br>
              &Sigma;<i>F</i><sub>y</sub> = 0 &rarr; 2<i>A</i><sub>y</sub> &minus; 1 = 0 &rarr; <i>A</i><sub>y</sub> = <i>B</i><sub>y</sub> = 0.5
            </p>
            <details class="unit-load-details">
              <summary>Member-force calculations for load at D</summary>
              <div class="unit-pin-diagrams">
                <figure>
                  <img src="{{ '/assets/pratt-truss/unit-pin-d-a.png' | relative_url }}" alt="Handwritten free-body diagram of pin A with the virtual load at D." width="330" height="462" loading="lazy">
                  <figcaption>Pin A</figcaption>
                </figure>
                <figure>
                  <img src="{{ '/assets/pratt-truss/unit-pin-d-c.png' | relative_url }}" alt="Handwritten free-body diagram of pin C with the virtual load at D." width="550" height="310" loading="lazy">
                  <figcaption>Pin C</figcaption>
                </figure>
                <figure>
                  <img src="{{ '/assets/pratt-truss/unit-pin-d-d.png' | relative_url }}" alt="Handwritten free-body diagram of pin D with the virtual load at D." width="588" height="463" loading="lazy">
                  <figcaption>Pin D</figcaption>
                </figure>
                <figure>
                  <img src="{{ '/assets/pratt-truss/unit-pin-d-f.png' | relative_url }}" alt="Handwritten free-body diagram of pin F with the virtual load at D." width="527" height="338" loading="lazy">
                  <figcaption>Pin F</figcaption>
                </figure>
              </div>
              <p class="equation">A: <i>n</i><sub>AF</sub> = &minus;0.5 / sin &theta; &asymp; &minus;0.83, <i>n</i><sub>AC</sub> = &minus;<i>n</i><sub>AF</sub> cos &theta; &asymp; 0.66<br>
                C: <i>n</i><sub>CF</sub> = 0, <i>n</i><sub>CD</sub> = <i>n</i><sub>AC</sub> &asymp; 0.66<br>
                D: &minus;1 + 2<i>n</i><sub>DF</sub> sin &theta; = 0 &rarr; <i>n</i><sub>DF</sub> = <i>n</i><sub>DH</sub> &asymp; 0.83<br>
                F: <i>n</i><sub>FG</sub> = (<i>n</i><sub>AF</sub> &minus; <i>n</i><sub>DF</sub>) cos &theta; &asymp; &minus;1.33
              </p>
            </details>
            {%- endif %}
            <p class="equation"><strong>&delta;<sub>{{ pin }}</sub> = {% if pin == 'C' %}6.805{% else %}9.433{% endif %} mm downward{% if pin == 'C' %} (&delta;<sub>E</sub> = &delta;<sub>C</sub>){% endif %}</strong></p>
            {%- assign sheet_image = '/assets/pratt-truss/unit-load-' | append: pin | downcase | append: '-spreadsheet.png' | relative_url %}
            <figure class="unit-load-spreadsheet">
              <a href="{{ sheet_image }}" aria-label="Open the full-size spreadsheet screenshot for load at {{ pin }}">
                <img src="{{ sheet_image }}" alt="Original spreadsheet screenshot for load at {{ pin }}, showing the formula bar, member calculations, and deflection total." width="{% if pin == 'C' %}1067{% else %}1016{% endif %}" height="{% if pin == 'C' %}496{% else %}457{% endif %}" loading="lazy">
              </a>
              <figcaption>Spreadsheet for load at {{ pin }}</figcaption>
            </figure>
          </section>
          {%- endfor %}
        </li>
        <li class="force-step" id="cross-sections">
          <p class="method-step-copy">{{ page.method_steps[6] | escape }}</p>
          <p class="method-step-copy">In order to quickly compare different cross-section shapes, I found a catalogue of ASTM-A500 Steel tubes to compare weight/foot of different cross-section configurations. As moment of inertia is only relevant for the members subject to buckling (the compression members), I calculated the minimum moment of inertia to resist buckling for each member in compression–using material properties of this new steel. I also calculated the minimum area required to resist yielding for each member. Then, I prompted an LLM to convert the brochure values to millimeters and extract all the tubes from the brochure that fulfilled the area and moment of inertia requirements for at least one of my compression members. I then took the data and used Google Sheets to find the tube with the minimum weight/ft of all the tubes that fulfilled the requirements.</p>
          <details class="llm-prompt">
            <summary>LLM prompt</summary>
            <p>&ldquo;Take this brochure of steel tubes and find the tubes that fulfill the area and moment of inertia requirements for at least one of my members. Convert values to millimeters. Note the dimensions, moment of inertia, area, shape, and weight per foot of each tube. Export as csv.&rdquo;</p>
          </details>
          <p class="method-step-copy">The tube with the minimum weight for members AF and BH turned out to be square, with a width of 50.8 mm and a design wall thickness of 1.96 mm. For members FG and GH, the best tube had an outer diameter of 48.26 mm and a design wall thickness of 2.57 mm. That result led me to decide to make my final cross-section as thin-walled as materially allowable. Of all the tubes that met the design requirements, the lightest tubes were those which minimized wall thickness, placing the cross-sectional area furthest from the bending axis. I also decided to revisit the decision to make the cross-section square or circular once I had made further design decisions.</p>
          <figure class="unit-load-spreadsheet">
            <a href="{{ '/assets/pratt-truss/a500-tube-comparison.png' | relative_url }}?v=design-wall" aria-label="Open the full-size tube comparison spreadsheet">
              <img src="{{ '/assets/pratt-truss/a500-tube-comparison.png' | relative_url }}?v=design-wall" alt="Original spreadsheet showing a square tube at 2.11 lb/ft for AF and BH and a round tube at 2.09 lb/ft for FG and GH." width="1661" height="977" loading="lazy">
            </a>
            <figcaption>ASTM A500 Grade C tube comparison</figcaption>
          </figure>
          <p><a href="https://steeltubeinstitute.org/wp-content/uploads/2020/05/STI-Brochure-V3-HSS-Dimensions-Section-Properties-A500-Brochure.pdf">Steel Tube Institute ASTM A500 catalogue</a></p>
        </li>
        <li class="force-step" id="layout-comparison">
          <p class="method-step-copy">{{ page.method_steps[7] | escape }}</p>
          <figure class="truss-fbd">
            <img src="{{ '/assets/pratt-truss/thesis-figure-6-3.png' | relative_url }}" alt="Mass versus side view area for the Warren, Pratt, and Howe trusses at a 10 m span." width="1240" height="702" loading="lazy">
            <figcaption>10 m span comparison. <a href="https://odr.chalmers.se/server/api/core/bitstreams/e991a932-b121-4248-a4dd-18d0f0fe152e/content#page=60">Andersson and Hillberg (2018), Figure 6.3</a></figcaption>
          </figure>
          <div class="unit-pin-diagrams">
            <figure>
              <img src="{{ '/assets/pratt-truss/six-panel-pratt-sketch.png' | relative_url }}" alt="Original six-panel Pratt truss sketch showing the 12 m span and coordinate axes." width="916" height="932" loading="lazy">
              <figcaption>Six-panel Pratt</figcaption>
            </figure>
            <figure>
              <img src="{{ '/assets/pratt-truss/four-panel-howe-sketch.png' | relative_url }}" alt="Original four-panel Howe overview sketch showing the 12 m span, reactions, and coordinate axes." width="922" height="872" loading="lazy">
              <figcaption>Four-panel Howe overview</figcaption>
            </figure>
            <figure>
              <img src="{{ '/assets/pratt-truss/four-panel-fbd.png' | relative_url }}?v=axes" alt="Original four-panel Pratt truss sketch with four 3 m segments." width="1450" height="1013" loading="lazy">
              <figcaption>4-panel Pratt</figcaption>
            </figure>
          </div>
          <details class="unit-load-details">
            <summary>6-panel Pratt pin analysis</summary>
            <div class="layout-pin-pages">
              {%- for sheet in (3..12) %}
              {%- assign image_path = '/assets/pratt-truss/layout-pins/page-' | append: sheet | append: '.webp' | relative_url %}
              <a href="{{ image_path }}" target="_blank" rel="noopener">
                <img src="{{ image_path }}" alt="Handwritten 6-panel Pratt pin analysis, sheet {{ forloop.index }} of {{ forloop.length }}. Open full size." width="980" height="1268" loading="lazy">
              </a>
              {%- endfor %}
            </div>
          </details>
          <details class="unit-load-details">
            <summary>4-panel Howe pin analysis</summary>
            <div class="layout-pin-pages">
              {%- for sheet in (15..20) %}
              {%- assign image_path = '/assets/pratt-truss/layout-pins/page-' | append: sheet | append: '.webp' | relative_url %}
              <a href="{{ image_path }}" target="_blank" rel="noopener">
                <img src="{{ image_path }}" alt="Handwritten 4-panel Howe pin analysis, sheet {{ forloop.index }} of {{ forloop.length }}. Open full size." width="980" height="1268" loading="lazy">
              </a>
              {%- endfor %}
            </div>
          </details>
          <p><a href="{{ '/assets/pratt-truss/layout-comparison-notes.pdf' | relative_url }}">Original layout and force calculations (PDF)</a></p>
          <h3>LLM output</h3>
          <p class="calculation-note">Preliminary ASTM A36 steel trial with solid circular sections, a safety factor of 2, and heights tested from 2 to 3 m. Weight covers both longitudinal trusses. Member-force calculations use pedestrian loading.</p>
          <figure class="height-sweep-plot">
            <img src="{{ '/assets/pratt-truss/layout-comparison.png' | relative_url }}" alt="Member weight versus height for the four-panel Pratt, six-panel Pratt, and four-panel Howe. The six-panel Pratt is lightest over the tested range." width="1440" height="810" loading="lazy">
          </figure>
          <div class="table-scroll" role="region" aria-label="Minimum tested weight by truss layout" tabindex="0">
            <table class="layout-result-table">
              <caption>Lowest tested weight by layout</caption>
              <thead><tr><th scope="col">Layout</th><th scope="col">Height (m)</th><th scope="col">Weight (kN)</th></tr></thead>
              <tbody>
              {%- for result in site.data.pratt_truss_layout_comparison %}
                <tr><th scope="row">{{ result.name }}</th><td>{{ result.height_m }}</td><td>{{ result.weight_kN }}</td></tr>
              {%- endfor %}
              </tbody>
            </table>
          </div>
          {%- for result in site.data.pratt_truss_layout_comparison %}
          <details class="unit-load-details">
            <summary>{{ result.name }} member sizes</summary>
            <div class="table-scroll" role="region" aria-label="{{ result.name }} member sizes" tabindex="0">
              <table class="layout-result-table">
                <thead><tr><th scope="col">Member</th><th scope="col">Length (m)</th><th scope="col">Force (kN)</th><th scope="col">Diameter (mm)</th></tr></thead>
                <tbody>
                {%- for member in result.members %}
                  <tr><th scope="row">{{ member.member }}</th><td>{{ member.length_m | round: 3 }}</td><td>{{ member.force_kN | round: 3 }}</td><td>{{ member.diameter_mm | round: 2 }}</td></tr>
                {%- endfor %}
                </tbody>
              </table>
            </div>
          </details>
          {%- endfor %}
          <p><a href="{{ '/assets/pratt-truss/layout_comparison.py' | relative_url }}" download>Download comparison script</a> · <a href="{{ '/assets/pratt-truss/height_sweep.py' | relative_url }}" download>Download shared sizing script</a></p>
        </li>
        <li class="force-step" id="material-selection">
          <p class="method-step-copy">Based on the Python results, I concluded that my truss should use the six-panel Pratt design at a height of two meters. After deciding on layout, I moved on to material choice. My first step was determining what was driving the mass. I found that to resist buckling, the mass is driven by ρ/√E. To resist yielding, mass is driven by ρ/σ<sub>y</sub>. To resist deflection, the bars need to be optimized for stiffness per unit mass, or E/ρ. However, total deflection is driven by all the bars simultaneously, so I will revisit this calculation.</p>
          <details class="unit-load-details" id="mass-scaling">
            <summary>Mass-scaling calculations</summary>
            <p><a href="{{ '/assets/pratt-truss/mass-scaling-notes.pdf' | relative_url }}">Original handwritten notes (PDF)</a></p>
            <div class="layout-pin-pages">
              <a href="{{ '/assets/pratt-truss/mass-scaling-page-1.webp' | relative_url }}" target="_blank" rel="noopener">
                <img src="{{ '/assets/pratt-truss/mass-scaling-page-1.webp' | relative_url }}" alt="Handwritten buckling calculation relating cross-sectional area to Young’s modulus." width="928" height="1055" loading="lazy">
              </a>
              <a href="{{ '/assets/pratt-truss/mass-scaling-page-2.webp' | relative_url }}" target="_blank" rel="noopener">
                <img src="{{ '/assets/pratt-truss/mass-scaling-page-2.webp' | relative_url }}" alt="Handwritten mass scaling for buckling and the start of the yield calculation." width="928" height="1181" loading="lazy">
              </a>
              <a href="{{ '/assets/pratt-truss/mass-scaling-page-3.webp' | relative_url }}" target="_blank" rel="noopener">
                <img src="{{ '/assets/pratt-truss/mass-scaling-page-3.webp' | relative_url }}" alt="Handwritten yield result and derivation of axial stiffness per unit mass." width="928" height="1181" loading="lazy">
              </a>
              <a href="{{ '/assets/pratt-truss/mass-scaling-page-4.webp' | relative_url }}" target="_blank" rel="noopener">
                <img src="{{ '/assets/pratt-truss/mass-scaling-page-4.webp' | relative_url }}" alt="Final handwritten label for stiffness per unit mass." width="928" height="140" loading="lazy">
              </a>
            </div>
          </details>
          <p class="method-step-copy">Therefore, any material choice must be both stiff and strong for its weight. After some research and prompting ChatGPT, I found several materials that are stiff, strong, and lightweight: structural steel (baseline), Al 6061-T6, Al 7075-T651, Ti-6Al-4V, Fibrolux CFRP, ZOLTEK PX35 CFRP, and S-200-F beryllium.</p>
          <details class="unit-load-details">
            <summary>LLM prompt</summary>
            <blockquote>What are some materials that are light, stiff, and strong? I want to minimize the weight of a truss</blockquote>
          </details>
          <p class="method-step-copy">For each material, I calculated the mass of each member. For the square tubes in compression, I used the larger width required by buckling and the compressive strength limit. I used solid round rods in tension because the area moment of inertia does not affect their axial strength. For both carbon fiber reinforced materials, I used separate values of E for tension and buckling, based on the manufacturers’ data.</p>
          <p class="method-step-copy">For every member in compression, the beryllium was the lightest material. For every member in tension, it turned out that the PX35 was the lightest material. However, this test was only useful for determining the most efficient material for mass, not for determining final diameters, as I still have not tested the truss for deflection.</p>
          <figure class="unit-load-spreadsheet">
            <a href="{{ '/assets/pratt-truss/material-comparison.png' | relative_url }}" aria-label="Open the full-size material comparison spreadsheet">
              <img src="{{ '/assets/pratt-truss/material-comparison.png' | relative_url }}" alt="Material comparison spreadsheet with tensile and compressive strength limits and the lightest material for each member." width="1666" height="973" loading="lazy">
            </a>
            <figcaption>Material comparison</figcaption>
          </figure>
        </li>
        <li class="force-step" id="final-verification">
          <p class="method-step-copy">Quickly, I returned to the cross-section analysis. For the rods in tension (PX35), moment of inertia is irrelevant, so I decided on a solid cross-section for those rods. For the members in compression (beryllium), I decided to stick with the 1.96 mm thick square tubes found earlier.</p>
          <p class="method-step-copy">Finally, I included self-weight in my design. After calculating the real loads, I began unit-load analysis to find deflection. At points C, D, and E, the deflections were approximately 60, 90, and 120 mm respectively, far greater than the maximum of 25 mm. Based on this, I found that the deflection is greatest at the midspan.</p>
          <figure class="truss-fbd">
            <img src="{{ '/assets/pratt-truss/initial-self-weight-fbd.webp' | relative_url }}" alt="Handwritten six-panel Pratt truss free-body diagram with support reactions, coordinate axes, and the equivalent load including self-weight." width="935" height="830" loading="lazy">
            <figcaption>Real-load free-body diagram</figcaption>
          </figure>
          <p><a href="{{ '/assets/pratt-truss/initial-self-weight-notes.pdf' | relative_url }}">Initial self-weight and member-force calculations (PDF)</a></p>
          <details class="unit-load-details">
            <summary>Unit-load diagrams and calculations</summary>
            <div class="unit-pin-diagrams">
              <figure>
                <img src="{{ '/assets/pratt-truss/six-panel-unit-load-c.webp' | relative_url }}" alt="Handwritten six-panel Pratt truss free-body diagram with a downward unit load at C." width="935" height="721" loading="lazy">
                <figcaption>Unit load at C</figcaption>
              </figure>
              <figure>
                <img src="{{ '/assets/pratt-truss/six-panel-unit-load-d.webp' | relative_url }}" alt="Handwritten six-panel Pratt truss free-body diagram with a downward unit load at D." width="935" height="721" loading="lazy">
                <figcaption>Unit load at D</figcaption>
              </figure>
              <figure>
                <img src="{{ '/assets/pratt-truss/six-panel-unit-load-e.webp' | relative_url }}" alt="Handwritten six-panel Pratt truss free-body diagram with a downward unit load at midspan E." width="935" height="721" loading="lazy">
                <figcaption>Unit load at E</figcaption>
              </figure>
            </div>
            <p><a href="{{ '/assets/pratt-truss/six-panel-unit-load-notes.pdf' | relative_url }}">Handwritten unit-load calculations (PDF)</a></p>
          </details>
          <figure class="unit-load-spreadsheet">
            <a href="{{ '/assets/pratt-truss/six-panel-initial-deflections.png' | relative_url }}" aria-label="Open the full-size initial deflection spreadsheet">
              <img src="{{ '/assets/pratt-truss/six-panel-initial-deflections.png' | relative_url }}" alt="Original spreadsheet calculating initial deflections of approximately 60 mm at C, 90 mm at D, and 120 mm at E." width="1412" height="580" loading="lazy">
            </a>
            <figcaption>Initial deflections at C, D, and E</figcaption>
          </figure>
          <p class="method-step-copy">The tensile rods were contributing the most to deflection, so to reduce the total deflection at E to 25 mm, I would have to multiply their area by approximately 5.18. To account for the increased self-weight from these thicker rods, I also applied a blanket increase of 5% to the area of all the members in my truss.</p>
          <figure class="unit-load-spreadsheet">
            <a href="{{ '/assets/pratt-truss/six-panel-member-weights.png' | relative_url }}" aria-label="Open the full-size member weight spreadsheet">
              <img src="{{ '/assets/pratt-truss/six-panel-member-weights.png' | relative_url }}" alt="Corrected spreadsheet of member weights before and after resizing, with a final total of 81.850 N per side." width="817" height="405" loading="lazy">
            </a>
            <figcaption>Member weights before and after resizing</figcaption>
          </figure>
          <p class="method-step-copy">After much effort, I recalculated the forces in each member, including the self-weight, and found the factor of safety for each member across each failure mode. I also recalculated the deflection at point E, reusing my values of <i>n</i> with the new member forces and areas. I then confirmed that my design meets deflection and FoS requirements.</p>
          <p><a href="{{ '/assets/pratt-truss/final-self-weight-notes.pdf' | relative_url }}">Final self-weight and member-force calculations (PDF)</a></p>
          <figure class="unit-load-spreadsheet">
            <a href="{{ '/assets/pratt-truss/six-panel-final-checks.png' | relative_url }}" aria-label="Open the full-size final verification spreadsheet">
              <img src="{{ '/assets/pratt-truss/six-panel-final-checks.png' | relative_url }}" alt="Final member forces, axial strength and buckling factors of safety, and a total midspan deflection of 23.798 mm." width="728" height="390" loading="lazy">
            </a>
            <figcaption>Final factors of safety and deflection at E</figcaption>
          </figure>
        </li>
      </ol>
      <details>
        <summary>AI disclosure</summary>
        <p>Prompt excerpt: “Leave my drawing as they are, but feel free to put a toggle for drawn work and Ai legibile for the working out of forces. make sure it is clear the text was extracted by ai.”</p>
        <p>The AI transcribed the equations above and formatted the page. It checked the typed equations against the screenshots and used the final expression at Pin F because an intermediate line has a sign discrepancy. The AI generated the height-sweep script, plot, and table, then checked the calculated diameters against the original buckling and yield equations.</p>
      </details>
    </div>
  </fieldset>
</section>

<section class="discussion" id="limitations" aria-labelledby="limitations-heading">
  <h2 id="limitations-heading">Limitations</h2>
  <p>Though beryllium led to the lightest compression members in my calculations, it would be very expensive, difficult, and potentially hazardous to fabricate. For a design intended for real-world construction, I would keep my layout and cross-sections, but I would test commercially available steel or aluminum tubes for the compression members.</p>
  <p>I modeled this bridge using the concepts covered in this course. 36 pounds is incredibly light, and covers the truss members alone. A complete design would have to account for the weight of the rest of the bridge, as well as consider potential failure modes not covered in this class.</p>
</section>
