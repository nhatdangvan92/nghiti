const fs=require('node:fs'),path=require('node:path');
let blog=false;const pages=fs.readFileSync(path.join(__dirname,'seo-content.txt'),'utf8').split(/\r?\n/).filter(Boolean).flatMap(line=>{if(line.startsWith('#')){if(line==='# Blog')blog=true;return []}const [slug,title,description,room,...sections]=line.split('|');return [{slug,title,description,room,blog,path:(blog?'/blog/':'/')+slug,sections:sections.map(s=>s.split('~'))}]});
module.exports={pages};
