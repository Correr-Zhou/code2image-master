const fs=require('node:fs'),path=require('node:path');
const {built}=require('./plate'),{png}=require('./native');
const target=process.argv[2] || 'final.png';
const svg=built(undefined,true);
if(process.argv[3])fs.writeFileSync(process.argv[3],svg);
png(svg,target,2560);
