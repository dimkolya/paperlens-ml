'use strict';
const $ = id => document.getElementById(id);
function tag(name, cls = '', text) {
  const x = document.createElement(name);
  if (cls) x.className = cls;
  if (text !== undefined) x.textContent = text;
  return x;
}
const paths = {
  sliders:'M3 7h3m5 0h10M3 17h10m5 0h3M6 4v6h5V4zM13 14v6h5v-6z',
  plus:'M12 5v14M5 12h14', cross:'M6 6l12 12M6 18 18 6',
  edit:'M16 4l4 4M4 20l5-1L21 7a2 2 0 0 0 0-3l-1-1a2 2 0 0 0-3 0L5 15z',
  upload:'M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4M7 8l5-5 5 5M12 3v12',
  download:'M4 16v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3M7 10l5 5 5-5M12 15V3',
  history:'M3 5v5h5m-5 0a9 9 0 1 1 1 7M12 7v5l3 2',
  arrowUp:'M12 20V4m-7 7 7-7 7 7', arrowLeft:'M20 12H4m7-7-7 7 7 7',
  arrowRight:'M4 12h16m-7-7 7 7-7 7',
  compare:'M3 7h17m-4-4 4 4-4 4m5 6H4m4-4-4 4 4 4',
  network:'M10 5a2 2 0 1 0 4 0 2 2 0 1 0-4 0M3 18a2 2 0 1 0 4 0 2 2 0 1 0-4 0M17 18a2 2 0 1 0 4 0 2 2 0 1 0-4 0M11 7l-5 9m7-9 5 9M7 18h10',
  book:'M12 6C8 3 6 3.5 2 4.5v14c4-1 6-1.5 10 1.5 4-3 6-2.5 10-1.5v-14c-4-1-6-1.5-10 1.5v14',
  copy:'M9 8h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V10a2 2 0 0 1 2-2ZM16 5V4a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2',
  external:'M14 3h7v7M21 3 11 13M10 5H5a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-5',
  ok:'M4 12l5 5L20 6',
};
const ns = 'http://www.w3.org/2000/svg';
function vector(name, props) {
  const e = document.createElementNS(ns, name);
  for (const [k,v] of Object.entries(props)) e.setAttribute(k, v);
  return e;
}
function icon(name) {
  const svg = vector('svg',{viewBox:'0 0 24 24',class:'icon','aria-hidden':'true'});
  svg.append(vector('path',{d:paths[name]}));
  return svg;
}
document.querySelectorAll('[data-icon]').forEach(x=> x.prepend(icon(x.dataset.icon)));
function wave() {
  const surface=vector('svg',{viewBox:'0 -8 340 126', fill:'none'});
  function at(i,j) {
    const t=j/64, v=i/20, x=15+310*t;
    const gain=Math.sin(t*Math.PI);
    const y=54+gain*(25*Math.cos(6.7*t-1.9*v)+17*Math.sin(13*t-1.65*v)+30*(v-.5))+17*(v-.5);
    return [x,y];
  }
  for(let i=0;i<=20;i++) {
    const d=Array.from({length:65},(_,j)=>at(i,j).map(x=>x.toFixed(2)).join(',')).join(' ');
    surface.append(vector('polyline',{points:d,stroke:'#425ce8','stroke-width':.85,opacity:.32+.48*(i/20)}));
  }
  for(let j=2;j<=62;j+=3) {
    const d=Array.from({length:21},(_,i)=>at(i,j).map(x=>x.toFixed(2)).join(',')).join(' ');
    surface.append(vector('polyline',{points:d,stroke:'#536ef1','stroke-width':.7,opacity:.28}));
  }
  for(const [i,j,r] of [[3,5,2.4],[6,17,3.8],[17,25,2.8],[1,40,2.5],[11,47,3.6],[18,57,2.2]]) {
    const [cx,cy]=at(i,j);
    surface.append(vector('circle',{cx,cy,r,fill:'#304edc',stroke:'white','stroke-width':1.2}));
  }
  $('wave').append(surface);
}
wave();
function button(label, cls, handler, symbol) {
  const b=tag('button',cls,label);
  b.type='button';
  if(symbol) b.prepend(icon(symbol));
  b.addEventListener('click',handler);
  return b;
}
function link(label, url, cls='inlink') {
  const a=tag('a',cls,label);
  a.href=url;
  a.target='_blank';
  a.rel='noopener noreferrer';
  a.append(icon('external'));
  return a;
}
let docs=[], models={}, recent=[], current=null, busy=false;
let noticeTimer, previous="";
function notify(msg) {
  clearTimeout(noticeTimer);
  $('toast').hidden=false;
  $('toast').textContent=msg;
  noticeTimer=setTimeout(()=>$('toast').hidden=true,4200);
}
function modal(title,...items) {
  $('modalHeading').textContent=title;
  $('modalBody').replaceChildren(...items);
  if (!$('modal').open) $('modal').showModal();
  $('modal').scrollTop=0;
}
const close=()=>$('modal').close();
$('closeModal').onclick=close;
$('modal').addEventListener('click',e=>{
  if(e.target!==$('modal'))return;
  const r=e.target.getBoundingClientRect();
  if (e.clientX<r.left || e.clientX>r.right || e.clientY<r.top || e.clientY>r.bottom) close();
});
async function api(url, opts={}) {
  const resp=await fetch(url,{...opts,headers:{'X-PaperLens':'1',...opts.headers}});
  let body;
  try {body=await resp.json()} catch {throw new Error('Нет ответа приложения. Проверьте окно Start.cmd.')}
  if (!resp.ok) throw new Error(body.error||'Запрос не выполнен. Попробуйте ещё раз.');
  return body;
}
function plural(n,forms) {
  const x=n%100, y=n%10;
  return n+' '+forms[(x>=11&&x<=14)?2:y===1?0:y>=2&&y<=4?1:2];
}
const count=n=>plural(n,['документ','документа','документов']);
const pages=n=>plural(n,['страница','страницы','страниц']);
const parts=n=>plural(n,['фрагмент','фрагмента','фрагментов']);
function updateDocs(){
  const papers=docs.filter(d=>d.arxiv).length;
  $('send').disabled=!docs.length||busy;
  $('mine').hidden=!docs.some(d=>!d.builtin);
  $('examples').hidden=!papers;
  $('subtitle').textContent=!docs.length?'Добавь первый документ, чтобы задать вопрос.':
    papers?'В поиске '+plural(papers,['статья','статьи','статей'])+' с arXiv'+(docs.length>papers?' и твои файлы':'')+'. К выводам приложу ссылки на источники.':
      'Задай вопрос по своим документам. Я покажу, где нашёл ответ.';
}
$('mine').onclick=()=>{
  const items=docs.filter(d=>!d.builtin).map(d=>button(d.short,'hist',()=>about(d),'book'));
  modal('Мои документы',...items,tag('p','note','Нажми на название, чтобы открыть или удалить файл.'));
};
const fileURL=(key,page)=>'/api/files/'+key+(page?'#page='+page:'');
function about(doc) {
  const actions=tag('div','actions');
  actions.append(button('Задать вопрос','button primary',()=>{close();home(true)}),
    link(doc.pages?'Открыть PDF':'Скачать файл',fileURL(doc.key),'button secondary'));
  if(!doc.builtin)actions.append(button('Удалить из базы','quiet danger',()=>remove(doc)));
  const meta=[doc.authors,doc.year,doc.pages?pages(doc.pages):null,parts(doc.pieces)].filter(Boolean);
  const items=[tag('p','block',doc.title),tag('p','',meta.join(', '))];
  if(doc.arxiv)items.push(link('arXiv '+doc.arxiv,'https://arxiv.org/abs/'+doc.arxiv));
  items.push(actions);
  modal(doc.short,...items);
}
function remove(doc) {
  const actions=tag('div','actions');
  actions.append(button('Отмена','button secondary',close),button('Удалить','button secondary danger',async()=>{
    try {
      const out=await api('/api/files/'+doc.key,{method:'DELETE'});
      docs=out.docs;
      recent=recent.filter(entry=>!entry.result.sources.some(s=>s.doc===doc.key));
      updateDocs();
      close();home(false);notify('Файл удалён из базы');
    }catch(e){modal('Не удалось удалить файл',tag('p','',e.message))}
  }));
  modal('Удалить из базы?',tag('p','',doc.filename),tag('p','','Исходный файл на компьютере сохранится. Из приложения исчезнут его копия, фрагменты и связанные ответы.'),actions);
}
function stats() {
  const items=[];
  const data=[
    ['Модель ответа',models.chat||'—'],['Векторный поиск',models.embedding||'—'],
    ['В поиске',count(docs.length)],['Страницы PDF',docs.reduce((s,d)=>s+(d.pages||0),0)],
    ['Фрагменты в индексе',docs.reduce((s,d)=>s+d.pieces,0)]];
  for(const [name,value] of data) {
    const row=tag('div','line');row.append(tag('span','',name),tag('strong','',value));items.push(row);
  }
  const msg=models.ready?'Вопросы и файлы обрабатываются на этом компьютере. Ollama выгружает модели после трёх минут простоя. Кнопка ниже освобождает память сразу, в том числе если те же модели открыты в другой программе.':
    models.running?'Не найдены модели '+models.missing.join(', ')+'. Запусти Setup.cmd.':
    'Проверь, что Ollama и PaperLens запущены, затем обнови страницу.';
  const actions=tag('div','actions');
  if(models.running)actions.append(button('Выгрузить модели','button secondary',async e=>{
    e.currentTarget.disabled=true;
    try{
      const data=await api('/api/unload',{method:'POST'});
      close();notify(data.stopped.length?'Модели выгружены. При новом вопросе они загрузятся снова.':'Модели уже выгружены.');
    }catch(error){stats();notify(error.message)}
  }));
  actions.append(button('Проверить снова','button secondary',async()=>{await refresh(false);stats()}));
  modal('Локальные модели',...items,tag('p','note',msg),actions);
}
$('status').onclick=stats;
async function refresh(first) {
  try {
    const data=await api('/api/status');
    models=data.models;docs=data.docs;
    updateDocs();
  } catch(e) {models={ready:false};notify('Не удалось подключиться. Проверьте окно Start.cmd.')}
  $('led').className=models.ready?'good':'bad';
  $('state').textContent=models.ready?'Модели готовы':'Нет связи';
}
let ingesting=false;
function uploadDialog() {
  const box=button('Выбрать файлы','drop',()=>field.click(),'upload');
  const field=tag('input');field.type='file';field.multiple=true;field.hidden=true;field.id='selectFiles';
  field.accept='.pdf,.txt,.docx,.md';
  box.append(tag('small','','или перетащи их сюда'));
  const log=tag('div');log.setAttribute('role','status');
  const actions=tag('div','actions');
  const help=tag('p','note','Подойдут PDF с текстом, DOCX, TXT и MD до 45 МиБ каждый. Текст и копия файла сохраняются только в локальной базе.');
  const sendFiles=async files=>{
    if(!files.length||ingesting)return;
    const added=[];
    ingesting=true;setBusy(true);box.disabled=true;web.disabled=true;actions.replaceChildren();log.replaceChildren();
    for(const f of files) {
      const row=tag('div','upload-row');
      row.append(tag('span','spinner'),document.createTextNode(f.name+' — индексация…'));
      log.append(row);
      try {
        if(f.size>45*1024*1024)throw new Error('Файл больше 45 МиБ.');
        const body=new FormData();body.append('document',f);
        const out=await api('/api/files',{method:'POST',body});
        docs=out.docs;
        const doc=docs.find(d=>d.key===out.key);
        if(!added.includes(doc.key))added.push(doc.key);
        row.replaceChildren(icon('ok'),document.createTextNode(doc.short+' — '+(out.created?'готово, ':'уже в базе, ')+parts(doc.pieces)));
      }catch(e){row.className='upload-row problem';row.textContent=f.name+' — '+e.message}
    }
    ingesting=false;setBusy(false);box.disabled=false;web.disabled=false;field.value='';
    updateDocs();
    if(added.length) {
      actions.append(button('Задать вопрос','button primary',()=>{close();home(true)}));
      actions.append(button('Готово','button secondary',close));
    }
    if(!$('modal').open)notify('Обработка файлов завершена');
  };
  field.onchange=()=>sendFiles(Array.from(field.files));
  box.ondragover=e=>{e.preventDefault();box.classList.add('over')};
  box.ondragleave=()=>box.classList.remove('over');
  box.ondrop=e=>{e.preventDefault();box.classList.remove('over');sendFiles(Array.from(e.dataTransfer.files))};
  const web=button('Добавить по ссылке arXiv','inlink',importDialog,'external');
  const foot=tag('div','actions');foot.append(web);
  modal('Добавить документ',field,box,help,log,actions,foot);
}
function importDialog(){
  const form=tag('form','import-paper'),ref=tag('input');
  ref.type='text';ref.placeholder='https://arxiv.org/abs/2212.09748';
  ref.setAttribute('aria-label','Ссылка на статью или arXiv ID');
  ref.required=true;ref.maxLength=110;ref.autocomplete='off';
  const actions=tag('div','actions'),log=tag('div','note');log.setAttribute('role','status');
  const submit=tag('button','button primary','Добавить статью');
  submit.type='submit';actions.append(submit,button('Выбрать файл','quiet',uploadDialog));
  form.append(ref,tag('p','note','Введи ссылку или номер статьи. Запрос к arXiv содержит только идентификатор. Для PDF размером до 45 МиБ нужен интернет.'),actions,log);
  form.onsubmit=async e=>{
    e.preventDefault();
    if(ingesting||busy)return;
    form.inert=true;ingesting=true;setBusy(true);
    log.textContent='Проверяю версию, загружаю и индексирую PDF…';
    try{
      const data=await api('/api/arxiv',{method:'POST',headers:{'Content-Type':'application/json'},
        body:JSON.stringify({reference:ref.value})});
      docs=data.docs;updateDocs();
      const doc=docs.find(d=>d.key===data.key);
      if($('modal').open)about(doc);
      notify(data.created?'Статья добавлена':'Эта версия уже есть в библиотеке');
    }catch(error){log.textContent=error.message;notify(error.message)}
    finally{form.inert=false;ingesting=false;setBusy(false)}
  };
  modal('Статья с arXiv',form);ref.focus();
}
$('upload').onclick=uploadDialog;
function where(h) {
  return h.page?'с. '+h.page:'фр. '+h.n;
}
function fragmentView(h,claims) {
  const text=tag('p','evidence');
  let pos=0;
  for(const c of claims.slice().sort((a,b)=>a.start-b.start)) {
    if(c.start<pos)continue;
    text.append(document.createTextNode(h.text.slice(pos,c.start)),tag('mark','',h.text.slice(c.start,c.end)));
    pos=c.end;
  }
  text.append(document.createTextNode(h.text.slice(pos)));
  const actions=tag('div','actions');
  actions.append(link(h.page?'Открыть PDF на с. '+h.page:'Скачать оригинал',fileURL(h.doc,h.page),'button primary'));
  if(h.arxiv)actions.append(link('arXiv '+h.arxiv,'https://arxiv.org/abs/'+h.arxiv));
  modal(h.short+', '+where(h),tag('p','block',h.title),text,
        tag('p','note','Фрагмент '+h.n+'. Косинусное сходство с вопросом '+h.cosine.toFixed(3).replace('.',',')+'.'),actions);
}
function pickSource(n) {
  const unit=$('evidence'+n);
  document.querySelectorAll('.source-unit,.cite').forEach(e=>e.classList.toggle('active',e.dataset.num===String(n)));
  unit.scrollIntoView({block:'nearest',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});
  unit.focus({preventScroll:true});
}
function sourceCard(h,n,claims) {
  const card=tag('article','source-unit');card.id='evidence'+n;card.dataset.num=n;card.tabIndex=-1;
  const line=tag('div','source-name');
  line.append(tag('span','badge',n),tag('h3','',h.short),tag('small','',where(h)));
  card.append(line);
  if(h.arxiv)card.append(tag('p','source-paper',h.title+' ('+h.year+')'));
  const excerpt=tag('p','preview');
  const val=claims.length?claims[0].quote:h.text;
  let str=val;
  const words=str.split(/\s+/);
  if(words.length>22)str=words.slice(0,22).join(' ').replace(/[,;:]$/,'')+'…';
  if(str.length>255)str=str.slice(0,250).replace(/\s+\S*$/,'')+'…';
  if(claims.length)excerpt.append(tag('mark','',str));else excerpt.textContent=str;
  card.append(excerpt);
  const controls=tag('div','cite-bar');
  controls.append(button('Фрагмент','quiet',()=>fragmentView(h,claims)));
  const urls=tag('div','links');
  if(h.url)urls.append(link('arXiv',h.url));
  urls.append(link(h.page?'PDF, с. '+h.page:'Скачать файл',fileURL(h.doc,h.page)));
  controls.append(urls);
  card.append(controls);return card;
}
function explain(r) {
  const steps=$('steps');steps.replaceChildren();
  steps.append(tag('p','','В поиске участвовали '+count(r.documents)+' и '+parts(r.pool)+'.'));
  if(r.english)steps.append(tag('p','','Английская версия запроса для поиска — '+r.english));
  if(r.queries?.length){
    steps.append(tag('strong','','Запросы к локальной базе'));
    for(const q of r.queries)steps.append(tag('p','query',q));
  }
  if(r.refinement)steps.append(tag('strong','','После чтения первых фрагментов'),tag('p','query',r.refinement));
  for(const item of r.targeted||[]) {
    const purpose=item.purpose==='recipe'?'Где искал настройки эксперимента':'Где искал сравнение методов';
    steps.append(tag('p','',purpose+' — '+item.paper+'.'));
  }
  if(r.reviewed?.length)steps.append(tag('p','','В кандидаты попали '+parts(r.sources.length)+' из '+count(r.found_papers)+'. Для ответа отобрано '+parts(r.reviewed.length)+'.'));
  steps.append(tag('p','','Модель '+r.embedding+' оценивает близость по смыслу. Поиск BM25 учитывает совпадения слов. При сравнении в выборку попадают фрагменты каждой названной статьи.'));
  const extra=r.reason==='low_similarity'?'Совпадения ниже порога '+r.threshold.toString().replace('.',',')+'. Генерация ответа пропущена.':
    r.reason==='outside'?'Вопрос за пределами тем найденных статей.':
    r.reason==='not_in_sources'?'Модель не нашла достаточной опоры для ответа.':
    r.reason==='citation'?'Проверка ссылок не пройдена. Ответ скрыт.':
    'Модель '+r.model+' составила ответ. Приложение сопоставило номера предложений с текстом источников. Правильность вывода можно проверить по оригиналу.';
  steps.append(tag('p','',extra),tag('p','','Ниже — косинусное сходство с исходным вопросом. Оно не показывает вероятность правильного ответа.'));
  const list=tag('ol');
  for(const h of r.sources) {
    const row=tag('li');
    row.append(button(h.short+', '+where(h)+'  ('+h.cosine.toFixed(3).replace('.',',')+')','',()=>fragmentView(h,r.claims.filter(c=>c.source===h.id))));
    list.append(row);
  }
  steps.append(list);
}
const roles={choice:'С чего начать',setup:'Пример из статьи',alternative:'Когда выбрать другой метод',check:'Что проверить'};
function context(value=''){
  previous=value;
  $('context').hidden=!value;
  $('contextText').textContent='Уточняем вопрос «'+value+'»';
  $('contextText').title=value;
  $('question').placeholder=value?'Добавь условия задачи или уточни ответ…':'Задай новый вопрос';
}
$('clearContext').onclick=()=>{context();$('question').focus()};
$('clarify').onclick=()=>{
  if(current)context([current.previous,current.question].filter(Boolean).join(' ').slice(-650));
  $('question').focus();$('composer').scrollIntoView({block:'center'});
};
function drawResult(entry) {
  const r=entry.result;
  current=r;
  $('asked').textContent=r.question;
  $('prior').textContent=r.previous?'Уточнение к вопросу «'+r.previous+'»':'';
  $('prior').hidden=!r.previous;
  $('clarify').hidden=!r.follow_up;
  if(r.follow_up)$('clarify').replaceChildren(icon('arrowRight'),tag('span','',r.follow_up));
  context(r.claims.length?[r.previous,r.question].filter(Boolean).join(' ').slice(-650):'');
  $('answer').replaceChildren();$('sourceList').replaceChildren();
  const bySource=new Map();
  for(const claim of r.claims) {
    if(!bySource.has(claim.source))bySource.set(claim.source,bySource.size+1);
  }
  if(r.claims.length) {
    const title=tag('h2','',r.mode==='advice'?'Рекомендация':'Ответ');
    const logo=tag('img');logo.src='/assets/mark.svg';logo.alt='';
    title.prepend(logo);$('answer').append(title);
    for(const claim of r.claims) {
      const n=bySource.get(claim.source),p=tag('p','',claim.text);
      if(roles[claim.role]&&claim.role!=='choice')p.prepend(tag('strong','role',roles[claim.role]));
      const citation=button(n,'cite',()=>pickSource(n));
      citation.dataset.num=n;
      citation.setAttribute('aria-label','Перейти к источнику '+n);
      p.append(citation);$('answer').append(p);
    }
    if(r.limitation)$('answer').append(tag('p','caution',r.limitation));
  } else {
    $('answer').append(tag('p','',r.notice));
    $('answer').append(tag('p','subtle','Попробуй уточнить задачу или добавить документ по теме.'));
    if(!['low_similarity','outside'].includes(r.reason))r.sources.slice(0,2).forEach(h=>bySource.set(h.id,bySource.size+1));
  }
  $('sources').hidden=bySource.size===0;
  $('sourcesTitle').textContent=r.claims.length?'Источники ответа':'Ближайшие фрагменты';
  $('sourceCount').textContent=bySource.size;
  for(const [id,n] of bySource) {
    const h=r.sources.find(x=>x.id===id);
    $('sourceList').append(sourceCard(h,n,r.claims.filter(c=>c.source===id)));
  }
  $('responseTools').hidden=false;
  $('elapsed').textContent=(r.total_ms/1000).toFixed(1).replace('.',',')+' с';
  $('trace').hidden=false;$('trace').open=false;explain(r);
  $('pending').hidden=true;$('question').value='';
  resizeInput();
}
function plain(r) {
  const lines=[r.previous,r.question].filter(Boolean),refs=[];lines.push('');
  if(!r.claims.length)lines.push(r.notice);
  for(const c of r.claims) {
    const h=r.sources.find(s=>s.id===c.source);
    const ref=h.title+', '+where(h)+(h.url?' '+h.url:'');
    if(!refs.includes(ref))refs.push(ref);
    if(roles[c.role])lines.push(roles[c.role]);
    lines.push(c.text+' ['+(refs.indexOf(ref)+1)+']','');
  }
  if(r.limitation)lines.push(r.limitation,'');
  if(r.follow_up)lines.push(r.follow_up,'');
  refs.forEach((v,i)=>lines.push('['+(i+1)+'] '+v));
  return lines.join('\n');
}
$('copy').onclick=async()=>{
  if(!current)return;
  try {await navigator.clipboard.writeText(plain(current));notify('Ответ со ссылками скопирован')}
  catch{const field=tag('textarea');field.readOnly=true;field.value=plain(current);modal('Скопируй ответ',field);field.select()}
};
$('save').onclick=()=>{
  if(!current)return;
  const a=tag('a');
  a.href=URL.createObjectURL(new Blob([plain(current)],{type:'text/plain;charset=utf-8'}));
  a.download='PaperLens.txt';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);
};
function resizeInput(){
  const q=$('question');
  q.rows=Math.max(2,Math.min(5,q.value.split('\n').length));
}
function home(focus) {
  if(busy)return;
  $('landing').hidden=false;$('result').hidden=true;
  context();$('inputHome').append($('composer'));
  $('question').value='';$('question').placeholder='Например, какой оптимизатор взять для диффузионной модели?';
  current=null;resizeInput();window.scrollTo(0,0);
  if(focus)$('question').focus({preventScroll:true});
}
function showResult(q) {
  $('landing').hidden=true;$('result').hidden=false;
  $('inputResult').append($('composer'));
  $('question').value='';$('question').placeholder=previous?'Добавь условия задачи или уточни ответ…':'Задай новый вопрос';
  $('prior').hidden=true;$('clarify').hidden=true;
  $('asked').textContent=q;$('answer').replaceChildren();
  $('sources').hidden=true;$('trace').hidden=true;$('responseTools').hidden=true;
  $('asked').focus({preventScroll:true});window.scrollTo(0,0);
}
function setBusy(value) {
  busy=value;
  for(const id of ['edit','clearContext','history','mine','upload','back','question'])$(id).disabled=busy;
  $('send').disabled=value||!docs.length;
}
async function ask(q) {
  if(busy)return;
  q=q.trim();
  if(q.length<3){notify('Напиши вопрос хотя бы из трёх символов.');$('question').focus();return}
  if(!docs.length){uploadDialog();return}
  const prior=previous;
  const hint=prior&&current?current.claims.filter(c=>c.role!=='check'&&c.role!=='setup')
    .map(c=>c.text).join(' ').slice(0,540):'';
  showResult(q);setBusy(true);current=null;
  $('pending').hidden=false;$('progress').textContent='Ищу подходящие исследования…';
  const ticket=crypto.randomUUID();
  const slow=setInterval(async()=>{
    try{
      const data=await api('/api/progress/'+ticket);
      if(data.step&&busy)$('progress').textContent=data.step;
    }catch{}
  },700);
  try{
    const result=await api('/api/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:q,previous:prior,hint,ticket})});
    const entry={result};
    recent.unshift(entry);recent=recent.slice(0,25);drawResult(entry);
  }catch(e){
    $('pending').hidden=true;
    $('answer').append(tag('p','',e.message),button('Повторить запрос','button secondary',()=>ask(q)));
    $('question').value=q;
  }finally{clearInterval(slow);setBusy(false)}
}
$('history').onclick=()=>{
  const items=recent.map(entry=>button(entry.result.question,'hist',()=>{
    close();
    showResult(entry.result.question);drawResult(entry);
  }));
  if(!items.length)items.push(tag('p','','Здесь появятся вопросы из текущей вкладки.'));
  items.push(tag('p','note','История хранится в памяти вкладки до перезагрузки. При уточнении поиск учитывает предыдущий вопрос и может свериться с названиями из ответа.'));
  if(recent.length)items.push(button('Очистить историю','inlink',()=>{recent=[];close()}));
  modal('История вопросов',...items);
};
$('back').onclick=()=>home(true);
$('edit').onclick=()=>{const q=$('asked').textContent;home(true);$('question').value=q;resizeInput()};
$('logo').onclick=e=>{e.preventDefault();home(false)};
$('composer').onsubmit=e=>{e.preventDefault();ask($('question').value)};
$('question').oninput=resizeInput;
$('question').onkeydown=e=>{
  if(e.key==='Enter'&&!e.shiftKey&&!e.isComposing){e.preventDefault();ask($('question').value)}
};
for(const [symbol,q] of [
  ['sliders','Какой оптимизатор выбрать для обучения диффузионной модели?'],
  ['network','Как дообучить языковую модель, если мало видеопамяти?'],
  ['compare','Чем QLoRA отличается от LoRA в работе с весами модели?']
]) {
  const item=button(q,'example',()=>ask(q),symbol);
  item.append(icon('arrowRight'));$('prompts').append(item);
}
refresh(true);
