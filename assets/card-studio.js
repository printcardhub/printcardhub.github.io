(function(){'use strict';
var msgs={en:'Happy Birthday! Wishing you a wonderful day filled with love, laughter and cake.',es:'¡Feliz cumpleaños! Te deseo un día maravilloso lleno de amor, risas y pastel.',fr:'Joyeux anniversaire ! Je te souhaite une merveilleuse journée pleine d’amour, de rires et de gâteau.',de:'Alles Gute zum Geburtstag! Ich wünsche dir einen wunderbaren Tag voller Liebe, Lachen und Kuchen.',pt:'Feliz aniversário! Desejo-lhe um dia maravilhoso, cheio de amor, risos e bolo.',ru:'С днём рождения! Желаю замечательного дня, полного любви, смеха и торта.'};
var lang=document.getElementById('studio-lang'),msg=document.getElementById('studio-message'),name=document.getElementById('studio-name');
var detected=(navigator.language||'en').slice(0,2).toLowerCase(); if(msgs[detected]) lang.value=detected;
function setMsg(){msg.value=msgs[lang.value];draw();document.getElementById('animated-message').textContent=msg.value;}
lang.addEventListener('change',setMsg);
var canvas=document.getElementById('photo-canvas'),ctx=canvas.getContext('2d'),photo=null;
function wrap(text,x,y,max,lh){var words=text.split(/\s+/),line='';words.forEach(function(w){var t=line?line+' '+w:w;if(ctx.measureText(t).width>max&&line){ctx.fillText(line,x,y);y+=lh;line=w;}else line=t;});if(line)ctx.fillText(line,x,y);}
function draw(){ctx.fillStyle='#14342b';ctx.fillRect(0,0,1500,2100);ctx.strokeStyle='#b88935';ctx.lineWidth=18;ctx.strokeRect(45,45,1410,2010);ctx.fillStyle='#ffffff';ctx.fillRect(120,150,1260,1050);
if(photo){var s=Math.max(1260/photo.width,1050/photo.height),w=photo.width*s,h=photo.height*s;ctx.save();ctx.beginPath();ctx.rect(120,150,1260,1050);ctx.clip();ctx.drawImage(photo,120+(1260-w)/2,150+(1050-h)/2,w,h);ctx.restore();}
else{ctx.fillStyle='#14342b';ctx.font='64px "Source Serif 4", Georgia, serif';ctx.textAlign='center';ctx.fillText('Your photo here',750,700);}
ctx.fillStyle='#ffffff';ctx.textAlign='center';ctx.font='92px "Source Serif 4", Georgia, serif';ctx.fillText('Happy Birthday',750,1400);ctx.font='52px "Source Serif 4", Georgia, serif';wrap(msg.value,750,1530,1150,72);if(name.value){ctx.font='italic 54px "Source Serif 4", Georgia, serif';ctx.fillText(name.value,750,1940);}
document.getElementById('animated-message').textContent=msg.value;}
document.getElementById('studio-photo').addEventListener('change',function(e){var f=e.target.files[0];if(!f)return;if(!/^image\//.test(f.type)||f.size>15000000){document.getElementById('studio-status').textContent='Please choose an image under 15 MB.';return;}var r=new FileReader();r.onload=function(){var i=new Image();i.onload=function(){photo=i;draw();document.getElementById('studio-status').textContent='Photo added locally. Nothing was uploaded.';};i.src=r.result;};r.readAsDataURL(f);});
[msg,name].forEach(function(e){e.addEventListener('input',draw);});
document.getElementById('studio-download').addEventListener('click',function(){draw();var a=document.createElement('a');a.download='printcardhub-photo-card.png';a.href=canvas.toDataURL('image/png');a.click();});
setMsg();
})();
