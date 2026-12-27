---
layout: null
---
var addressPoints = [];
{% for talk in site.talks %}
  {% assign coords = site.data.talk_locations[talk.location] %}
  {% if coords %}
    {% capture label %}{{ talk.title | escape }}<br />{{ talk.venue | escape }}; {{ talk.location | escape }}{% endcapture %}
addressPoints.push([{{ label | jsonify }}, {{ coords[0] | jsonify }}, {{ coords[1] | jsonify }}]);
  {% endif %}
{% endfor %}
