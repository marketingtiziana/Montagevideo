const fs=require('fs'),vm=require('vm');
const ctx=vm.createContext({});
for (const f of ['d3-array.min.js','d3-geo.min.js','topojson-client.min.js']) vm.runInContext(fs.readFileSync('/home/user/Montagevideo/youtube/v7/assets/lib/'+f,'utf8'),ctx);
const d3=ctx.d3, topo=ctx.topojson;
const t=JSON.parse(fs.readFileSync('/home/user/Montagevideo/youtube/v7/assets/lib/countries-50m.json'));
const fc=topo.feature(t,t.objects.countries);
const out={};
for (const f of fc.features){ out[f.properties.name]={c:d3.geoCentroid(f), g:f.geometry}; }
fs.writeFileSync('/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/short/countries.json',JSON.stringify(out));
console.log(Object.keys(out).length);
