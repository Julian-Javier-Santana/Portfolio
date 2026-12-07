---
layout: project
title: Automobile air conditioning
description: "R-134a and R-1234yf at 6.50 kW cooling capacity."
course: MAE 2210 / Thermodynamics
technologies: [Thermodynamics, Vapor-compression refrigeration]
image: /assets/thermodynamics/cycle.png
imagealt: Course diagram showing the compressor, condenser, expansion valve, and evaporator.
featured: true
work_viewer: true
permalink: /projects/automobile-air-conditioning/
---

<section id="original-work" class="work-section" aria-labelledby="original-heading">
  <div class="section-heading"><h2 id="original-heading">Original work</h2><a href="{{ '/assets/thermodynamics/original-work.pdf' | relative_url }}">Open complete PDF</a></div>
  <figure>
    <div class="work-viewer" data-work-viewer>
      <div class="viewer-toolbar">
        <div class="viewer-controls" data-viewer-controls hidden><label for="work-page">Page</label><select id="work-page" aria-label="Original work page"></select><span>of 19</span></div>
        <p class="viewer-status" data-page-status aria-live="polite">Part A</p>
      </div>
      <div class="viewer-stage"><a class="viewer-page" data-page-link href="{{ '/assets/thermodynamics/page-01.webp' | relative_url }}" target="_blank" rel="noopener" aria-label="Open original page 1 at full size"><img data-page-image src="{{ '/assets/thermodynamics/page-01.webp' | relative_url }}" alt="Handwritten evaporator and condenser pressure calculations for R-1234yf." width="1224" height="1584" fetchpriority="high"></a></div>
      <div class="viewer-bottom"><a data-open-page href="{{ '/assets/thermodynamics/page-01.webp' | relative_url }}" target="_blank" rel="noopener">Open page full size</a><div class="page-buttons" data-viewer-controls hidden><button type="button" data-previous disabled>Previous</button><button type="button" data-next>Next</button></div></div>
      <script type="application/json" data-pages>[{"src": "{{ '/assets/thermodynamics/page-01.webp' | relative_url }}", "label": "Part A", "alt": "Handwritten evaporator and condenser pressure calculations for R-1234yf."}, {"src": "{{ '/assets/thermodynamics/page-02.webp' | relative_url }}", "label": "Part A", "alt": "Handwritten pressure ratio calculation and comparison with R-134a."}, {"src": "{{ '/assets/thermodynamics/page-03.webp' | relative_url }}", "label": "Part B", "alt": "Handwritten R-1234yf compressor inlet enthalpy, entropy, and specific volume."}, {"src": "{{ '/assets/thermodynamics/page-04.webp' | relative_url }}", "label": "Part B", "alt": "Condenser outlet enthalpy and the isenthalpic expansion-valve relation."}, {"src": "{{ '/assets/thermodynamics/page-05.webp' | relative_url }}", "label": "Part B", "alt": "Expansion-valve outlet quality and saturation entropies at 50 degrees Celsius."}, {"src": "{{ '/assets/thermodynamics/page-06.webp' | relative_url }}", "label": "Part B", "alt": "Entropy comparison places the isentropic compressor outlet inside the saturation dome."}, {"src": "{{ '/assets/thermodynamics/page-07.webp' | relative_url }}", "label": "Part B", "alt": "Quality calculation for state 2s and its enthalpy relation."}, {"src": "{{ '/assets/thermodynamics/page-08.webp' | relative_url }}", "label": "Part B", "alt": "Isentropic outlet enthalpy and the compressor efficiency equation."}, {"src": "{{ '/assets/thermodynamics/page-09.webp' | relative_url }}", "label": "Parts B and C", "alt": "Actual compressor outlet enthalpy and refrigerating effect calculations."}, {"src": "{{ '/assets/thermodynamics/page-10.webp' | relative_url }}", "label": "Part C", "alt": "Refrigerant mass flow, compressor power, and cooling COP calculations."}, {"src": "{{ '/assets/thermodynamics/page-11.webp' | relative_url }}", "label": "Part C", "alt": "Cooling COP, condenser heat rejection, and inlet volume flow calculations."}, {"src": "{{ '/assets/thermodynamics/page-12.webp' | relative_url }}", "label": "Parts C and D", "alt": "Inlet volume flow conversion and percentage increase in refrigerant mass flow."}, {"src": "{{ '/assets/thermodynamics/page-13.webp' | relative_url }}", "label": "Part D", "alt": "Volume flow increase and the required compressor displacement ratio."}, {"src": "{{ '/assets/thermodynamics/page-14.webp' | relative_url }}", "label": "Part D", "alt": "Engineering interpretation of displacement and compressor power changes."}, {"src": "{{ '/assets/thermodynamics/page-15.webp' | relative_url }}", "label": "Part D", "alt": "Cooling COP reduction and condenser heat-rejection comparison."}, {"src": "{{ '/assets/thermodynamics/page-16.webp' | relative_url }}", "label": "Part D", "alt": "Condenser heat-rejection increase and operating pressure comparison."}, {"src": "{{ '/assets/thermodynamics/page-17.webp' | relative_url }}", "label": "Part D", "alt": "Percentage changes in evaporator and condenser operating pressures."}, {"src": "{{ '/assets/thermodynamics/page-18.webp' | relative_url }}", "label": "Part D", "alt": "Engineering conclusion and R-134a versus R-1234yf performance table."}, {"src": "{{ '/assets/thermodynamics/page-19.webp' | relative_url }}", "label": "State table", "alt": "Original five-row state table for R-1234yf, including the isentropic outlet state."}]</script>
    </div>
  </figure>
</section>

<section id="calculations" class="calculations" aria-labelledby="calculations-heading">
  <div class="calculations-title">
    <h2 id="calculations-heading">Calculations</h2>
    <small>Summarized by AI for legibility</small>
  </div>
  <section class="calculation-section">
    <h3>Part A</h3>
    <ol class="work-steps">
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>P</mi><mn>1</mn></msub><mo>&#x0003D;</mo><msub><mi>P</mi><mn>4</mn></msub><mo>&#x0003D;</mo><msub><mi>P</mi><mrow><mrow><mi mathvariant="normal">s</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">t</mi></mrow></mrow></msub><mo stretchy="false">&#x00028;</mo><mn>5</mn><mspace width="0.167em" /><msup><mrow /><mrow><mo>&#x02218;</mo></mrow></msup><mi>&#x00043;</mi><mo stretchy="false">&#x00029;</mo><mo>&#x0003D;</mo><mn>3.73</mn><mspace width="0.278em" /><mrow><mi mathvariant="normal">b</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">r</mi><mspace width="0.278em" /><mi mathvariant="normal">a</mi><mi mathvariant="normal">b</mi><mi mathvariant="normal">s</mi></mrow></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>P</mi><mn>2</mn></msub><mo>&#x0003D;</mo><msub><mi>P</mi><mn>3</mn></msub><mo>&#x0003D;</mo><msub><mi>P</mi><mrow><mrow><mi mathvariant="normal">s</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">t</mi></mrow></mrow></msub><mo stretchy="false">&#x00028;</mo><mn>50</mn><mspace width="0.167em" /><msup><mrow /><mrow><mo>&#x02218;</mo></mrow></msup><mi>&#x00043;</mi><mo stretchy="false">&#x00029;</mo><mo>&#x0003D;</mo><mn>13.02</mn><mspace width="0.278em" /><mrow><mi mathvariant="normal">b</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">r</mi><mspace width="0.278em" /><mi mathvariant="normal">a</mi><mi mathvariant="normal">b</mi><mi mathvariant="normal">s</mi></mrow></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>r</mi><mi>p</mi></msub><mo>&#x0003D;</mo><mfrac><mrow><msub><mi>P</mi><mn>2</mn></msub></mrow><mrow><msub><mi>P</mi><mn>1</mn></msub></mrow></mfrac><mo>&#x0003D;</mo><mfrac><mrow><mn>13.02</mn></mrow><mrow><mn>3.73</mn></mrow></mfrac><mo>&#x02248;</mo><mn>3.49</mn></mrow></math></div>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><mfrac><mrow><mn>3.49</mn><mo>&#x02212;</mo><mn>3.64</mn></mrow><mrow><mn>3.64</mn></mrow></mfrac><mo>&#x000D7;</mo><mn>100</mn><mi>&#x00025;</mi><mo>&#x02248;</mo><mo>&#x02212;</mo><mn>4</mn><mi>&#x00025;</mi></mrow></math></div>
      </li>
    </ol>
  </section>

  <section class="calculation-section">
    <h3>Part B</h3>
    <ol class="work-steps">
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>h</mi><mn>1</mn></msub><mo>&#x0003D;</mo><msub><mi>h</mi><mi>g</mi></msub><mo stretchy="false">&#x00028;</mo><mn>5</mn><mspace width="0.167em" /><msup><mrow /><mo>&#x02218;</mo></msup><mi mathvariant="normal">C</mi><mo stretchy="false">&#x00029;</mo><mo>&#x0003D;</mo><mn>366.52</mn><mspace width="0.278em" /><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">J</mi><mo>&#x0002F;</mo><mi mathvariant="normal">k</mi><mi mathvariant="normal">g</mi></mrow></mrow></math></div>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>s</mi><mn>1</mn></msub><mo>&#x0003D;</mo><mn>1.5987</mn><mspace width="0.278em" /><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">J</mi><mo>&#x0002F;</mo><mo stretchy="false">&#x00028;</mo><mi mathvariant="normal">k</mi><mi mathvariant="normal">g</mi><mo>&#x000B7;</mo><mi mathvariant="normal">K</mi><mo stretchy="false">&#x00029;</mo></mrow></mrow></math></div>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>v</mi><mn>1</mn></msub><mo>&#x0003D;</mo><mn>0.0482</mn><mspace width="0.278em" /><mrow><msup><mi mathvariant="normal">m</mi><mn>3</mn></msup><mo>&#x0002F;</mo><mi mathvariant="normal">k</mi><mi mathvariant="normal">g</mi></mrow></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>h</mi><mn>3</mn></msub><mo>&#x0003D;</mo><msub><mi>h</mi><mi>f</mi></msub><mo stretchy="false">&#x00028;</mo><mn>50</mn><mspace width="0.167em" /><msup><mrow /><mo>&#x02218;</mo></msup><mi mathvariant="normal">C</mi><mo stretchy="false">&#x00029;</mo><mo>&#x0003D;</mo><mn>269.85</mn><mspace width="0.278em" /><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">J</mi><mo>&#x0002F;</mo><mi mathvariant="normal">k</mi><mi mathvariant="normal">g</mi></mrow></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>h</mi><mn>4</mn></msub><mo>&#x0003D;</mo><msub><mi>h</mi><mn>3</mn></msub></mrow></math></div>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>x</mi><mn>4</mn></msub><mo>&#x0003D;</mo><mfrac><mrow><msub><mi>h</mi><mn>4</mn></msub><mo>&#x02212;</mo><msub><mi>h</mi><mi>f</mi></msub></mrow><mrow><msub><mi>h</mi><mrow><mi>f</mi><mi>g</mi></mrow></msub></mrow></mfrac><mo>&#x0003D;</mo><mfrac><mrow><mn>269.85</mn><mo>&#x02212;</mo><mn>206.51</mn></mrow><mrow><mn>160.01</mn></mrow></mfrac><mo>&#x02248;</mo><mn>0.396</mn></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>s</mi><mi>f</mi></msub><mo>&#x0003D;</mo><mn>1.2312</mn><mo>&#x0003C;</mo><msub><mi>s</mi><mrow><mn>2</mn><mi>s</mi></mrow></msub><mo>&#x0003D;</mo><msub><mi>s</mi><mn>1</mn></msub><mo>&#x0003D;</mo><mn>1.5987</mn><mo>&#x0003C;</mo><msub><mi>s</mi><mi>g</mi></msub><mo>&#x0003D;</mo><mn>1.6092</mn><mspace width="1em" /><mrow><mfrac><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">J</mi></mrow><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">g</mi><mo>&#x000B7;</mo><mi mathvariant="normal">K</mi></mrow></mfrac></mrow></mrow></math></div>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>x</mi><mrow><mn>2</mn><mi>s</mi></mrow></msub><mo>&#x0003D;</mo><mfrac><mrow><msub><mi>s</mi><mn>1</mn></msub><mo>&#x02212;</mo><msub><mi>s</mi><mi>f</mi></msub></mrow><mrow><msub><mi>s</mi><mi>g</mi></msub><mo>&#x02212;</mo><msub><mi>s</mi><mi>f</mi></msub></mrow></mfrac><mo>&#x0003D;</mo><mfrac><mrow><mn>1.5987</mn><mo>&#x02212;</mo><mn>1.2312</mn></mrow><mrow><mn>1.6092</mn><mo>&#x02212;</mo><mn>1.2312</mn></mrow></mfrac><mo>&#x02248;</mo><mn>0.9722</mn></mrow></math></div>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>h</mi><mrow><mn>2</mn><mi>s</mi></mrow></msub><mo>&#x0003D;</mo><msub><mi>h</mi><mi>f</mi></msub><mo>&#x0002B;</mo><msub><mi>x</mi><mrow><mn>2</mn><mi>s</mi></mrow></msub><msub><mi>h</mi><mrow><mi>f</mi><mi>g</mi></mrow></msub><mo>&#x0003D;</mo><mn>269.85</mn><mo>&#x0002B;</mo><mo stretchy="false">&#x00028;</mo><mn>0.9722</mn><mo stretchy="false">&#x00029;</mo><mo stretchy="false">&#x00028;</mo><mn>122.13</mn><mo stretchy="false">&#x00029;</mo><mo>&#x02248;</mo><mn>388.58</mn><mspace width="0.278em" /><mrow><mfrac><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">J</mi></mrow><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">g</mi></mrow></mfrac></mrow></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>h</mi><mn>2</mn></msub><mo>&#x0003D;</mo><msub><mi>h</mi><mn>1</mn></msub><mo>&#x0002B;</mo><mfrac><mrow><msub><mi>h</mi><mrow><mn>2</mn><mi>s</mi></mrow></msub><mo>&#x02212;</mo><msub><mi>h</mi><mn>1</mn></msub></mrow><mrow><msub><mi>&#x003B7;</mi><mi>c</mi></msub></mrow></mfrac><mo>&#x0003D;</mo><mn>366.52</mn><mo>&#x0002B;</mo><mfrac><mrow><mn>388.58</mn><mo>&#x02212;</mo><mn>366.52</mn></mrow><mrow><mn>0.75</mn></mrow></mfrac><mo>&#x02248;</mo><mn>395.9</mn><mspace width="0.278em" /><mrow><mfrac><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">J</mi></mrow><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">g</mi></mrow></mfrac></mrow></mrow></math></div>
      </li>
    </ol>
  </section>

  <section class="calculation-section">
    <h3>Part C</h3>
    <ol class="work-steps">
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>q</mi><mi>e</mi></msub><mo>&#x0003D;</mo><msub><mi>h</mi><mn>1</mn></msub><mo>&#x02212;</mo><msub><mi>h</mi><mn>4</mn></msub><mo>&#x0003D;</mo><mn>366.52</mn><mo>&#x02212;</mo><mn>269.85</mn><mo>&#x0003D;</mo><mn>96.67</mn><mspace width="0.278em" /><mrow><mfrac><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">J</mi></mrow><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">g</mi></mrow></mfrac></mrow></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><mover><mi>m</mi><mo>&#x002D9;</mo></mover><mo>&#x0003D;</mo><mfrac><mrow><msub><mover><mi>Q</mi><mo>&#x002D9;</mo></mover><mi>e</mi></msub></mrow><mrow><msub><mi>q</mi><mi>e</mi></msub></mrow></mfrac><mo>&#x0003D;</mo><mfrac><mrow><mn>6.50</mn></mrow><mrow><mn>96.67</mn></mrow></mfrac><mo>&#x02248;</mo><mn>0.067</mn><mspace width="0.278em" /><mrow><mfrac><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">g</mi></mrow><mrow><mi mathvariant="normal">s</mi></mrow></mfrac></mrow></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mover><mi>W</mi><mo>&#x002D9;</mo></mover><mi>c</mi></msub><mo>&#x0003D;</mo><mover><mi>m</mi><mo>&#x002D9;</mo></mover><mo stretchy="false">&#x00028;</mo><msub><mi>h</mi><mn>2</mn></msub><mo>&#x02212;</mo><msub><mi>h</mi><mn>1</mn></msub><mo stretchy="false">&#x00029;</mo><mo>&#x02248;</mo><mo stretchy="false">&#x00028;</mo><mn>0.067</mn><mo stretchy="false">&#x00029;</mo><mo stretchy="false">&#x00028;</mo><mn>395.9</mn><mo>&#x02212;</mo><mn>366.52</mn><mo stretchy="false">&#x00029;</mo><mo>&#x02248;</mo><mn>1.97</mn><mspace width="0.278em" /><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">W</mi></mrow></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mrow><mi mathvariant="normal">C</mi><mi mathvariant="normal">O</mi><mi mathvariant="normal">P</mi></mrow><mi>R</mi></msub><mo>&#x0003D;</mo><mfrac><mrow><msub><mover><mi>Q</mi><mo>&#x002D9;</mo></mover><mi>e</mi></msub></mrow><mrow><msub><mover><mi>W</mi><mo>&#x002D9;</mo></mover><mi>c</mi></msub></mrow></mfrac><mo>&#x0003D;</mo><mfrac><mrow><mn>6.50</mn></mrow><mrow><mn>1.97</mn></mrow></mfrac><mo>&#x02248;</mo><mn>3.3</mn></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mover><mi>Q</mi><mo>&#x002D9;</mo></mover><mi>c</mi></msub><mo>&#x0003D;</mo><msub><mover><mi>Q</mi><mo>&#x002D9;</mo></mover><mi>e</mi></msub><mo>&#x0002B;</mo><msub><mover><mi>W</mi><mo>&#x002D9;</mo></mover><mi>c</mi></msub><mo>&#x0003D;</mo><mn>6.50</mn><mo>&#x0002B;</mo><mn>1.97</mn><mo>&#x0003D;</mo><mn>8.47</mn><mspace width="0.278em" /><mrow><mi mathvariant="normal">k</mi><mi mathvariant="normal">W</mi></mrow></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mover><mi>V</mi><mo>&#x002D9;</mo></mover><mn>1</mn></msub><mo>&#x0003D;</mo><mover><mi>m</mi><mo>&#x002D9;</mo></mover><msub><mi>v</mi><mn>1</mn></msub><mo>&#x0003D;</mo><mo stretchy="false">&#x00028;</mo><mn>0.067</mn><mo stretchy="false">&#x00029;</mo><mo stretchy="false">&#x00028;</mo><mn>0.0482</mn><mo stretchy="false">&#x00029;</mo><mo>&#x02248;</mo><mn>0.00323</mn><mspace width="0.278em" /><mrow><mfrac><mrow><msup><mi mathvariant="normal">m</mi><mn>3</mn></msup></mrow><mrow><mi mathvariant="normal">s</mi></mrow></mfrac></mrow><mo>&#x02248;</mo><mn>11.6</mn><mspace width="0.278em" /><mrow><mfrac><mrow><msup><mi mathvariant="normal">m</mi><mn>3</mn></msup></mrow><mrow><mi mathvariant="normal">h</mi></mrow></mfrac></mrow></mrow></math></div>
      </li>
    </ol>
  </section>

  <section class="calculation-section">
    <h3>Part D</h3>
    <ol class="work-steps">
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><mover><mi>m</mi><mo>&#x002D9;</mo></mover><mi>:</mi><mspace width="1em" /><mfrac><mrow><mn>0.067</mn><mo>&#x02212;</mo><mn>0.05031</mn></mrow><mrow><mn>0.05031</mn></mrow></mfrac><mo>&#x000D7;</mo><mn>100</mn><mi>&#x00025;</mi><mo>&#x02248;</mo><mn>33</mn><mi>&#x00025;</mi></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mover><mi>V</mi><mo>&#x002D9;</mo></mover><mn>1</mn></msub><mi>:</mi><mspace width="1em" /><mfrac><mrow><mn>0.00323</mn><mo>&#x02212;</mo><mn>0.00283</mn></mrow><mrow><mn>0.00283</mn></mrow></mfrac><mo>&#x000D7;</mo><mn>100</mn><mi>&#x00025;</mi><mo>&#x02248;</mo><mn>14</mn><mi>&#x00025;</mi></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><mfrac><mrow><msub><mi>V</mi><mrow><mi>d</mi><mo>&#x0002C;</mo><mrow><mi mathvariant="normal">y</mi><mi mathvariant="normal">f</mi></mrow></mrow></msub></mrow><mrow><msub><mi>V</mi><mrow><mi>d</mi><mo>&#x0002C;</mo><mn>134</mn><mi>&#x00061;</mi></mrow></msub></mrow></mfrac><mo>&#x0003D;</mo><mfrac><mrow><msub><mover><mi>V</mi><mo>&#x002D9;</mo></mover><mrow><mn>1</mn><mo>&#x0002C;</mo><mrow><mi mathvariant="normal">y</mi><mi mathvariant="normal">f</mi></mrow></mrow></msub></mrow><mrow><msub><mover><mi>V</mi><mo>&#x002D9;</mo></mover><mrow><mn>1</mn><mo>&#x0002C;</mo><mn>134</mn><mi>&#x00061;</mi></mrow></msub></mrow></mfrac><mo>&#x02248;</mo><mfrac><mrow><mn>11.6</mn></mrow><mrow><mn>10.19</mn></mrow></mfrac><mo>&#x02248;</mo><mn>1.14</mn></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mover><mi>W</mi><mo>&#x002D9;</mo></mover><mi>c</mi></msub><mi>:</mi><mspace width="1em" /><mfrac><mrow><mn>1.97</mn><mo>&#x02212;</mo><mn>1.79</mn></mrow><mrow><mn>1.79</mn></mrow></mfrac><mo>&#x000D7;</mo><mn>100</mn><mi>&#x00025;</mi><mo>&#x02248;</mo><mn>10</mn><mi>&#x00025;</mi></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mrow><mi mathvariant="normal">C</mi><mi mathvariant="normal">O</mi><mi mathvariant="normal">P</mi></mrow><mi>R</mi></msub><mi>:</mi><mspace width="1em" /><mfrac><mrow><mn>3.3</mn><mo>&#x02212;</mo><mn>3.63</mn></mrow><mrow><mn>3.63</mn></mrow></mfrac><mo>&#x000D7;</mo><mn>100</mn><mi>&#x00025;</mi><mo>&#x02248;</mo><mo>&#x02212;</mo><mn>9</mn><mi>&#x00025;</mi></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mover><mi>Q</mi><mo>&#x002D9;</mo></mover><mi>c</mi></msub><mi>:</mi><mspace width="1em" /><mfrac><mrow><mn>8.47</mn><mo>&#x02212;</mo><mn>8.29</mn></mrow><mrow><mn>8.29</mn></mrow></mfrac><mo>&#x000D7;</mo><mn>100</mn><mi>&#x00025;</mi><mo>&#x02248;</mo><mn>2</mn><mi>&#x00025;</mi></mrow></math></div>
      </li>
      <li>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>P</mi><mi>c</mi></msub><mi>:</mi><mspace width="1em" /><mfrac><mrow><mn>13.02</mn><mo>&#x02212;</mo><mn>13.189</mn></mrow><mrow><mn>13.189</mn></mrow></mfrac><mo>&#x000D7;</mo><mn>100</mn><mi>&#x00025;</mi><mo>&#x02248;</mo><mo>&#x02212;</mo><mn>1.3</mn><mi>&#x00025;</mi></mrow></math></div>
        <div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>P</mi><mi>e</mi></msub><mi>:</mi><mspace width="1em" /><mfrac><mrow><mn>3.73</mn><mo>&#x02212;</mo><mn>3.626</mn></mrow><mrow><mn>3.626</mn></mrow></mfrac><mo>&#x000D7;</mo><mn>100</mn><mi>&#x00025;</mi><mo>&#x02248;</mo><mn>2.9</mn><mi>&#x00025;</mi></mrow></math></div>
      </li>
      <li>
        <p>R-1234yf absorbs less heat per kilogram in the evaporator, so to maintain the same cooling capacity, the new system requires a 33.17% greater mass flow. This means that a 14.13% greater volume flow enters the compressor, requiring the compressor to displace 14.13% greater volume per revolution, requiring a redesign at the same speed and efficiency. Moreover, the expansion valve receives a greater mass flow across a smaller pressure drop, potentially requiring a redesign.</p>
      </li>
    </ol>
  </section>

  <div class="table-scroll" tabindex="0" role="region" aria-label="comparison table">
    <table class="comparison-table">
      <thead><tr><th scope="col">Quantity</th><th scope="col">R-134a Result</th><th scope="col">R-1234yf Result</th></tr></thead>
      <tbody>
      <tr><th scope="row">Evaporator pressure (bar absolute)</th><td>3.626</td><td>3.73</td></tr>
      <tr><th scope="row">Condenser pressure (bar absolute)</th><td>13.189</td><td>13.02</td></tr>
      <tr><th scope="row">Refrigeration effect (kJ/kg)</th><td>129.2</td><td>96.67</td></tr>
      <tr><th scope="row">Refrigerant mass flow rate (kg/s)</th><td>0.05031</td><td>0.067</td></tr>
      <tr><th scope="row">Compressor discharge enthalpy (kJ/kg)</th><td>286.22</td><td>395.9</td></tr>
      <tr><th scope="row">Compressor power (kW)</th><td>1.79</td><td>1.97</td></tr>
      <tr><th scope="row">Cooling COP</th><td>3.63</td><td>3.3</td></tr>
      <tr><th scope="row">Condenser heat rejection (kW)</th><td>8.29</td><td>8.47</td></tr>
      <tr><th scope="row">Compressor inlet volume flow (m&sup3;/h)</th><td>10.19</td><td>11.6</td></tr>
      <tr><th scope="row">Compressor pressure ratio</th><td>3.64</td><td>3.49</td></tr>
      </tbody>
    </table>
  </div>

  <div class="table-scroll" tabindex="0" role="region" aria-label="state table">
    <table class="state-table">
      <thead><tr><th scope="col">State</th><th scope="col">Description</th><th scope="col">Pressure (bar abs)</th><th scope="col">Temperature (&deg;C)</th><th scope="col">Specific Enthalpy (kJ/kg)</th><th scope="col">Specific Entropy (kJ/kg&middot;K)</th><th scope="col">Specific Volume (m&sup3;/kg)</th></tr></thead>
      <tbody>
      <tr><th scope="row">1</th><td>Saturated vapor, compressor inlet</td><td>3.73</td><td>5</td><td>366.52</td><td>1.5987</td><td>0.0482</td></tr>
      <tr><th scope="row">2s</th><td>Liquid-vapor mixture, isentropic compressor outlet</td><td>13.02</td><td>50</td><td>388.58</td><td>1.5987</td><td>&mdash;</td></tr>
      <tr><th scope="row">2</th><td>Superheated vapor, actual compressor outlet</td><td>13.02</td><td>&mdash;</td><td>395.9</td><td>&mdash;</td><td>&mdash;</td></tr>
      <tr><th scope="row">3</th><td>Saturated liquid, condenser outlet</td><td>13.02</td><td>50</td><td>269.85</td><td>&mdash;</td><td>&mdash;</td></tr>
      <tr><th scope="row">4</th><td>Liquid-vapor mixture, expansion-valve outlet</td><td>3.73</td><td>5</td><td>269.85</td><td>&mdash;</td><td>&mdash;</td></tr>
      </tbody>
    </table>
  </div>
</section>
