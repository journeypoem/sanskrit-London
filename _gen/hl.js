(function(){
var K="skt1a-highlights-v1",COLORS=["y","g","p"],NAMES={y:"黄",g:"绿",p:"粉"};
var store=[];try{store=JSON.parse(localStorage.getItem(K)||"[]")}catch(e){store=[]}
function save(){try{localStorage.setItem(K,JSON.stringify(store))}catch(e){}updCount()}
var MAIN=document.querySelector("main")||document.body;
function okNode(n){var p=n.parentNode;while(p&&p!==MAIN){var t=p.nodeName;if(t==="SCRIPT"||t==="STYLE"||(p.id==="hl-bar")||(p.id==="hl-panel"))return false;p=p.parentNode}return true}
function texts(root){var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return okNode(n)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_REJECT}}),a=[],n;while(n=w.nextNode())a.push(n);return a}
function container(node){var p=node.nodeType===1?node:node.parentNode;while(p&&p!==MAIN){if(p.id&&p.id.indexOf("hl-")!==0)return p;p=p.parentNode}return MAIN}
function flat(root){var ns=texts(root),s="",map=[];ns.forEach(function(n){map.push([n,s.length]);s+=n.nodeValue});return{s:s,map:map}}
function offsetOf(root,node,off){var f=flat(root);for(var i=0;i<f.map.length;i++)if(f.map[i][0]===node)return f.map[i][1]+off;return -1}
function wrapRange(root,start,end,color,id){var f=flat(root);f.map.forEach(function(m){var n=m[0],a=m[1],b=a+n.nodeValue.length;var s=Math.max(start,a),e=Math.min(end,b);if(s>=e)return;var t=n;if(s>a){t=n.splitText(s-a)}if(e<b){t.splitText(e-s)}if(!t.nodeValue.trim()&&t.nodeValue.length<2)return;var mk=document.createElement("mark");mk.className="hl hl-"+color;mk.setAttribute("data-hid",id);t.parentNode.insertBefore(mk,t);mk.appendChild(t)})}
function locate(h){var root=h.sec==="__main"?MAIN:document.getElementById(h.sec);if(!root)return false;var f=flat(root),s=f.s,best=-1,bs=-1,i=s.indexOf(h.q);while(i!==-1){var sc=0,pre=s.slice(Math.max(0,i-h.pre.length),i),suf=s.slice(i+h.q.length,i+h.q.length+h.suf.length);for(var k=1;k<=pre.length&&pre[pre.length-k]===h.pre[h.pre.length-k];k++)sc++;for(k=0;k<suf.length&&suf[k]===h.suf[k];k++)sc++;if(sc>bs){bs=sc;best=i}i=s.indexOf(h.q,i+1)}if(best<0)return false;wrapRange(root,best,best+h.q.length,h.c,h.id);return true}
function apply(){var miss=0;store.forEach(function(h){if(!locate(h))miss++});return miss}
var bar=document.createElement("div");bar.id="hl-bar";bar.innerHTML=COLORS.map(function(c){return '<button data-c="'+c+'" class="hlb hl-'+c+'" title="'+NAMES[c]+'色高亮">'+NAMES[c]+'</button>'}).join("")+'<button data-c="x" class="hlb" title="取消这处高亮">取消</button>';document.body.appendChild(bar);
var curSel=null,curMark=null;
function hideBar(){bar.style.display="none";curSel=null;curMark=null}
function showBar(x,y,mode){bar.querySelectorAll(".hlb").forEach(function(b){b.style.display=(mode==="del")===(b.getAttribute("data-c")==="x")?"inline-block":"none"});bar.style.left=Math.max(4,x)+"px";bar.style.top=Math.max(4,y-44)+"px";bar.style.display="block"}
document.addEventListener("mouseup",function(e){if(bar.contains(e.target))return;setTimeout(function(){var sel=window.getSelection();if(!sel||sel.isCollapsed){var mk=e.target.closest&&e.target.closest("mark.hl");if(mk){curMark=mk;var r=mk.getBoundingClientRect();showBar(r.left+window.scrollX,r.top+window.scrollY,"del");return}hideBar();return}var r=sel.getRangeAt(0);if(!MAIN.contains(r.commonAncestorContainer)){hideBar();return}if(!sel.toString().trim()){hideBar();return}curSel=r.cloneRange();var b=r.getBoundingClientRect();showBar(b.left+window.scrollX,b.top+window.scrollY,"add")},10)});
bar.addEventListener("mousedown",function(e){e.preventDefault()});
bar.addEventListener("click",function(e){var c=e.target.getAttribute("data-c");if(!c)return;
 if(c==="x"&&curMark){var id=curMark.getAttribute("data-hid");document.querySelectorAll('mark.hl[data-hid="'+id+'"]').forEach(function(m){var p=m.parentNode;while(m.firstChild)p.insertBefore(m.firstChild,m);p.removeChild(m);p.normalize()});store=store.filter(function(h){return h.id!==id});save();hideBar();return}
 if(!curSel)return;var r=curSel,root=container(r.commonAncestorContainer);var a=offsetOf(root,r.startContainer.nodeType===3?r.startContainer:texts(r.startContainer)[0]||r.startContainer,r.startContainer.nodeType===3?r.startOffset:0);
 var endNode=r.endContainer,endOff=r.endOffset;if(endNode.nodeType!==3){var ts=texts(endNode.childNodes[endOff-1]||endNode);endNode=ts[ts.length-1];endOff=endNode?endNode.nodeValue.length:0}
 var b=endNode?offsetOf(root,endNode,endOff):-1;if(a<0||b<=a){hideBar();return}
 var s=flat(root).s,id="h"+Date.now().toString(36)+Math.random().toString(36).slice(2,6);
 var h={id:id,c:c,sec:root===MAIN?"__main":root.id,q:s.slice(a,b),pre:s.slice(Math.max(0,a-40),a),suf:s.slice(b,b+40),t:new Date().toISOString().slice(0,10)};
 window.getSelection().removeAllRanges();wrapRange(root,a,b,c,id);store.push(h);save();hideBar()});
var panel=document.createElement("div");panel.id="hl-panel";panel.innerHTML='<b>高亮</b> <span id="hl-n"></span><br><button id="hl-exp">导出</button><button id="hl-imp">导入</button><input type="file" id="hl-file" accept=".json" style="display:none"><div id="hl-msg"></div>';document.body.appendChild(panel);
function updCount(){var n=document.getElementById("hl-n");if(n)n.textContent=store.length+" 处"}
document.getElementById("hl-exp").onclick=function(){var b=new Blob([JSON.stringify(store,null,1)],{type:"application/json"}),a=document.createElement("a");a.href=URL.createObjectURL(b);a.download="梵文1A复习网站_高亮_"+new Date().toISOString().slice(0,10)+".json";document.body.appendChild(a);a.click();a.remove()};
document.getElementById("hl-imp").onclick=function(){document.getElementById("hl-file").click()};
document.getElementById("hl-file").onchange=function(e){var f=e.target.files[0];if(!f)return;var rd=new FileReader();rd.onload=function(){try{var arr=JSON.parse(rd.result),have={};store.forEach(function(h){have[h.id]=1});var add=arr.filter(function(h){return h&&h.id&&h.q&&!have[h.id]});add.forEach(function(h){store.push(h);locate(h)});save();document.getElementById("hl-msg").textContent="已导入 "+add.length+" 处"}catch(err){document.getElementById("hl-msg").textContent="文件格式不对"}};rd.readAsText(f)};
var miss=apply();updCount();if(miss){document.getElementById("hl-msg").textContent=miss+" 处因网站内容改动未能显示"}
})();
