const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const apps=JSON.parse(fs.readFileSync('apps.json'));const only=process.argv[2];const stills=process.argv[3];
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///home/claude/vid/bumper.html');await p.evaluate(()=>window.ready());
for(const k of Object.keys(apps)){if(only&&only!=='all'&&k!==only)continue;await p.evaluate(a=>window.setApp(a),apps[k]);
 if(stills){for(const f of stills.split(',').map(Number)){const d=await p.evaluate(f=>window.render(f),f);fs.writeFileSync(`s_${k}_${f}.jpg`,Buffer.from(d.split(',')[1],'base64'))}continue}
 const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart',`${k}-by-fa-indonesia.mp4`]);
 for(let f=0;f<900;f++){const d=await p.evaluate(f=>window.render(f),f);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',k)}
await b.close()})();
