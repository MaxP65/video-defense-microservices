const $ = id => document.getElementById(id);
const svgIcon = name => `<svg class="icon" aria-hidden="true" focusable="false"><use href="/assets/icons.svg#${name}"></use></svg>`;
const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt = (value, digits=2) => Number.isFinite(value) ? value.toLocaleString('ru-RU', {maximumFractionDigits:digits}) : '—';
const labels = {BasketballDunk:'Бросок в кольцо', Biking:'Езда на велосипеде', Diving:'Прыжки в воду', HorseRiding:'Верховая езда', PlayingGuitar:'Игра на гитаре', PlayingPiano:'Игра на пианино', SkateBoarding:'Скейтбординг', Skiing:'Катание на лыжах', Surfing:'Сёрфинг', BrushingTeeth:'Чистка зубов'};
const isModelRun = run => run.type!=='experiment';
const kindName = kind => kind === 'classifier' ? 'Классификатор' : 'Очиститель';
const className = value => labels[value] || value || '—';
const statusNames = {created:'Создана',training:'Обучение',queued:'В очереди',running:'Выполняется',completed:'Завершён',trained:'Обучена',failed:'Ошибка',interrupted:'Прерван',passed:'Проверено',inconclusive:'Неопределённо'};
const state = {user:null, videos:[], models:[], runs:[], services:{}, sources:[], settings:{}, page:0, result:null, playing:false, frame:0};
const pending = new Set();
let toastTimer, refreshing=false;

function canWrite(){return state.user?.role==='researcher';}
function setUser(user){
  state.user=user;
  document.body.classList.toggle('signed-in',Boolean(user));
  document.body.classList.toggle('read-only',Boolean(user)&&!canWrite());
  const role=user?.role==='researcher'?'Исследователь':'Наблюдатель';
  $('accountName').textContent=user?.username||'';$('accountRole').textContent=role;$('topbarRole').textContent=user?role:'';
  $('roleNotice').hidden=!user||canWrite();
  const hero=document.querySelector('.hero [data-go]');hero.dataset.go=canWrite()?'experiment':'history';hero.innerHTML=(canWrite()?'Перейти к сравнению':'Открыть историю')+svgIcon('arrow-right');
  $('experimentEmpty').querySelector('h2').textContent=canWrite()?'Один клип. Три состояния.':'Сохранённые эксперименты';
  $('experimentEmpty').querySelector('p').textContent=canWrite()?'Выберите параметры выше и запустите эксперимент. Здесь появятся кадры, предсказания и метрики.':'Откройте результат из раздела «История и отчёты». Новые эксперименты создаёт исследователь.';
  if(!user){state.videos=[];state.models=[];state.runs=[];state.result=null;state.playing=false;$('password').value='';$('experimentResult').hidden=true;$('experimentEmpty').hidden=false;if($('runDialog').open)$('runDialog').close();}
  navigate();renderControls();
}

function pill(status, title) {
  const tone = ['passed','completed','trained'].includes(status) ? 'success' : ['failed','interrupted'].includes(status) ? 'danger' : ['training','running','queued','inconclusive'].includes(status) ? 'warning' : 'neutral';
  return `<span class="pill ${tone}">${esc(title || statusNames[status] || status)}</span>`;
}
function toast(message, error=false) {
  clearTimeout(toastTimer);
  $('toast').textContent=message;
  $('toast').className='toast'+(error?' error':'');
  $('toast').hidden=false;
  toastTimer=setTimeout(()=>$('toast').hidden=true, error?10000:5000);
}
async function api(path, body) {
  const response=await fetch('/api/'+path,body===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  const data=response.status===204?null:await response.json();
  if(!response.ok) {
    const detail=typeof data.detail==='string'?data.detail:JSON.stringify(data.detail);
    const messages={'authentication required':'Войдите в аккаунт.','invalid username or password':'Неверный логин или пароль.','researcher role required':'Это действие доступно только исследователю.','prepare UCF101 first: python scripts/prepare_data.py':'Сначала подготовьте набор: python scripts/prepare_data.py','external source unavailable; try again later':'Источник временно недоступен. Попробуйте загрузить клип позже.','another task is running; wait for completion':'Дождитесь завершения текущего обучения.','wait until training completes':'Дождитесь завершения обучения.','diagnostics inconclusive; use val for the technical demonstration':'Диагностика не пройдена. Для технического примера выберите validation и отключите адаптивную атаку.','FastDVDnet requires a classifier trained on contiguous frames':'Сначала обучите новую версию классификатора на соседних кадрах.','source group belongs to another split':'Группа этого клипа уже относится к другой выборке. Импорт остановлен, чтобы избежать пересечения данных.'};
    if(response.status===401&&path!=='auth/login')setUser(null);
    const error=new Error(messages[detail]||detail||'Сервис не ответил на запрос.');error.status=response.status;throw error;
  }
  return data;
}
function nameOf(model) {
  if(!model)return 'Модель';
  return model.name || `${kindName(model.kind)} ${String(state.models.filter(m=>m.kind===model.kind).findIndex(m=>m.id===model.id)+1).padStart(2,'0')}`;
}
function modelById(id){return state.models.find(m=>m.id===id);}
function activeRun(){return state.runs.find(r=>['running','queued'].includes(r.status));}
function score(value){return value?.n ? `${value.correct}/${value.n} · ${fmt(100*value.correct/value.n,1)}%` : '—';}
function stat(label,value,note,icon=''){return `<div class="stat"><div class="stat-label">${esc(label)}<span>${icon?svgIcon(icon):''}</span></div><div class="stat-value">${esc(value)}</div><div class="stat-note">${esc(note)}</div></div>`;}
function options(id,items,label,empty='Нет доступных вариантов') {
  const select=$(id);
  if(document.activeElement===select)return;
  const previous=select.value;
  const html=items.length?items.map(v=>`<option value="${esc(v.id)}">${esc(label(v))}</option>`).join(''):`<option value="">${esc(empty)}</option>`;
  if(select.innerHTML!==html){select.innerHTML=html;if(items.some(v=>v.id===previous))select.value=previous;}
}
function navigate(){
  const pages={overview:['Обзор лаборатории','От исходного клипа до проверяемого результата.'],data:['Данные для исследования','Небольшой набор с известными метками и прозрачным разделением.'],models:['Обучение и версии моделей','Создавайте версии, следите за loss и проверяйте диагностику.'],experiment:['Атака и очистка','Сравните поведение классификатора на одном видеоклипе.'],history:['История и отчёты','Сохранённые результаты, параметры и воспроизводимые запуски.']};
  const page=Object.hasOwn(pages,location.hash.slice(1))?location.hash.slice(1):'overview';
  document.querySelectorAll('.view').forEach(el=>el.hidden=el.id!==page);
  document.querySelectorAll('[data-nav]').forEach(el=>{el.classList.toggle('active',el.dataset.nav===page);if(el.dataset.nav===page)el.setAttribute('aria-current','page');else el.removeAttribute('aria-current');});
  $('pageTitle').textContent=pages[page][0];$('pageDescription').textContent=pages[page][1];
  if(state.user&&!canWrite()&&page==='models'){$('pageTitle').textContent='Версии моделей';$('pageDescription').textContent='Результаты обучения, графики и независимая диагностика.';}
  if(state.user&&!canWrite()&&page==='experiment'){$('pageTitle').textContent='Результаты экспериментов';$('pageDescription').textContent='Открывайте сохранённые сравнения из истории.';}
  $('breadcrumb').textContent='Рабочее пространство / '+document.querySelector(`[data-nav="${page}"]`).textContent.trim();
  window.scrollTo(0,0);
}
function renderOverview(){
  const healthy=Object.values(state.services).filter(s=>s.status==='ok').length;
  const trained=state.models.filter(m=>m.status==='trained');
  const experiments=state.runs.filter(r=>r.type==='experiment');
  $('stats').innerHTML=stat('Видеоклипы',state.videos.length,`${state.settings.classes?.length||10} действий · train / val / test`,'video')+stat('Обученные модели',trained.length,'Классификаторы и очистители','model')+stat('Эксперименты',experiments.length,'Сохранены в истории','experiment')+stat('Сервисы онлайн',`${healthy} / 5`,'Независимые Docker-контейнеры','server');
  const steps=[['Данные подготовлены',`${state.videos.length} клипов в хранилище`,'data',state.videos.some(v=>v.split==='train')&&state.videos.some(v=>v.split==='val')],['Классификатор обучен','Определение действия в клипе','models',trained.some(m=>m.kind==='classifier')],['Очиститель готов','FastDVDnet и сохранённые версии','models',trained.some(m=>m.kind==='purifier')]];
  $('readiness').innerHTML=steps.map(([title,note,go,done],i)=>`<div class="readiness-step"><span class="step-number ${done?'done':''}">${done?svgIcon('check'):'0'+(i+1)}</span><div><h3>${title}</h3><p>${esc(note)}</p></div><a href="#${go}" aria-label="${esc(title)}">${svgIcon('arrow-right')}</a></div>`).join('');
  const recent=[...state.runs].reverse().slice(0,4);
  $('recent').innerHTML=recent.length?recent.map(r=>`<div class="recent-row"><span class="recent-icon">${svgIcon(isModelRun(r)?'model':'experiment')}</span><div class="recent-name"><b>${esc(runTitle(r))}</b><small>${esc(r.id.slice(0,8))} · ${isModelRun(r)?(r.type==='preparation'?'подготовка':'обучение'):esc(r.adaptive?'adaptive FGSM':'FGSM')}</small></div>${pill(r.status)}<button data-open="${esc(r.id)}" aria-label="Открыть запуск ${esc(r.id.slice(0,8))}">${svgIcon('arrow-right')}</button></div>`).join(''):'<p class="empty-inline">Запусков пока нет. Начните с импорта данных.</p>';
  const names={storage:'Storage',collector:'Collector',ml:'ML Service',master:'Web Master',visualization:'Visualization'};
  $('services').innerHTML=Object.entries(names).map(([id,title])=>`<div class="service-row"><span>${title}</span><span class="service-status">${svgIcon(state.services[id]?.status==='ok'?'status-ok':'status-error')}${state.services[id]?.status==='ok'?'Работает':'Недоступен'}</span></div>`).join('');
  $('connection').innerHTML=`<span class="live-dot ${healthy<5?'bad':''}"></span><span>Сервисы ${healthy}/5</span>`;
}
function renderClasses(){
  const classes=state.settings.classes||[];
  for(const id of ['classFilter','experimentClass'])options(id,[{id:'',title:'Все действия'},...classes.map(c=>({id:c,title:className(c)}))],v=>v.title);
  $('classList').innerHTML=classes.map(c=>`<span class="pill neutral">${esc(className(c))}</span>`).join('');
}
function renderVideos(){
  const query=$('videoSearch').value.toLowerCase(),split=$('splitFilter').value,action=$('classFilter').value;
  const items=state.videos.filter(v=>(!split||v.split===split)&&(!action||v.class===action)&&`${v.path} ${v.class} ${className(v.class)}`.toLowerCase().includes(query));
  state.page=Math.max(0,Math.min(state.page,Math.ceil(items.length/10)-1));
  $('videoCount').textContent=state.videos.length;
  $('splitCounts').textContent=['train','val','test'].map(s=>`${s}: ${state.videos.filter(v=>v.split===s).length}`).join(' · ');
  $('videoRows').innerHTML=items.slice(state.page*10,state.page*10+10).map(v=>`<tr><td><span class="filename" title="${esc(v.path)}">${esc(v.path)}</span><small>Группа ${esc(v.group)}</small></td><td>${esc(className(v.class))}</td><td>${pill('neutral',v.split==='val'?'validation':v.split)}</td><td>${String(v.source).startsWith('https://')?`<a href="${esc(v.source.replace('/resolve/','/blob/').split('#')[0])}" target="_blank" rel="noopener">Внешний источник ${svgIcon('external')}</a>`:'UCF101 subset'}</td></tr>`).join('')||'<tr><td colspan="4"><div class="empty-inline">Нет подходящих видео. Измените фильтр или импортируйте набор.</div></td></tr>';
  $('videoRange').textContent=items.length?`${state.page*10+1}–${Math.min(state.page*10+10,items.length)} из ${items.length}`:'0 видео';
  $('prevPage').disabled=state.page===0;$('nextPage').disabled=(state.page+1)*10>=items.length;
}
function chart(history){
  if(!history?.length)return '<div class="empty-inline">График появится после первой эпохи.</div>';
  const top=Math.max(...history.flatMap(r=>[r.train_loss,r.val_loss]),1e-12);
  const series=[['train_loss','#0f609b'],['val_loss','#00a4bd']].map(([key,color])=>`<polyline fill="none" stroke="${color}" stroke-width="2.5" points="${history.map((r,i)=>`${30+i*560/Math.max(history.length-1,1)},${138-r[key]/top*115}`).join(' ')}"/>`).join('');
  return `<svg class="loss-chart" viewBox="0 0 620 165" role="img" aria-label="Train и validation loss по эпохам"><path d="M30 15V138H600" fill="none" stroke="#e0e6dc"/>${series}<g fill="#8b988d" font-size="10"><text x="30" y="160">Эпоха 1</text><text x="545" y="160">${history.length}</text><text x="30" y="12">${esc(fmt(top,4))}</text></g></svg><div class="chart-legend"><span><b></b>Train loss</span><span><b></b>Validation loss</span></div>`;
}
function renderModels(){
  $('modelCards').innerHTML=state.models.map(m=>{
    const d=m.diagnostics,run=state.runs.find(r=>r.id===m.run_id)||state.runs.find(r=>r.model_id===m.id);
    const metric=d?(m.kind==='classifier'?`Validation: ${score(d.validation)}`:m.architecture==='fastdvdnet'?`PSNR Gaussian: ${fmt(d.gaussian_baseline?.psnr_db,1)} → ${fmt(d.gaussian_purified?.psnr_db,1)} дБ`:`MSE: ${fmt(d.initial_val_loss,6)} → ${fmt(d.best_val_loss,6)}`):'Метрики появятся после обучения';
    return `<article class="model-item"><div class="section-heading"><h3>${esc(nameOf(m))}</h3>${pill(m.status,m.architecture==='fastdvdnet'&&m.status==='trained'?'Готова':undefined)}</div><p>${esc(m.kind==='classifier'?'ResNet-18 + временная CNN · 10 действий':m.architecture==='fastdvdnet'?`FastDVDnet · 5 соседних кадров · σ ${m.noise_sigma||10}/255`:'Residual CNN · покадровая очистка')}</p><p>${esc(metric)}</p>${d?pill(d.decision,d.decision==='passed'?'Диагностика пройдена':m.architecture==='fastdvdnet'?'Экспериментальная настройка':'Диагностика не пройдена'):''}<div class="model-id" title="${esc(m.id)}">ID ${esc(m.id.slice(0,12))}</div>${run?`<button class="button secondary" data-open="${esc(run.id)}">Подробнее ${svgIcon('arrow-right')}</button>`:''}</article>`;
  }).join('')||'<p class="empty-inline">Моделей пока нет. Импортируйте данные и обучите первую версию.</p>';
  const active=activeRun();$('trainingProgress').hidden=!active;
  if(active?.type==='preparation'){$('trainingProgress').innerHTML=`<div class="section-heading"><h2>Подготовка FastDVDnet</h2>${pill(active.status)}</div><p class="small muted">Готовые веса проверяются на validation: качество, соседние кадры и градиенты. Обучение с нуля не выполняется.</p>`;}
  else if(active){const total=active.parameters?.epochs||1,epoch=active.epoch||0;$('trainingProgress').innerHTML=`<div class="section-heading"><h2>${esc(nameOf(modelById(active.model_id)))} · ${epoch>=total?'проверка диагностики':'обучение'}</h2>${pill(active.status)}</div><p class="small muted">Эпоха ${epoch} из ${total}. Validation проверяется отдельно от train.</p><div class="progress-track"><i style="width:${100*epoch/total}%"></i></div>${chart(active.history)}`;}
}
function renderOptions(){
  const classifiers=[...state.models].reverse().filter(m=>m.kind==='classifier'&&m.status==='trained');
  options('classifier',classifiers,nameOf,'Сначала обучите классификатор');
  options('trainClassifierSelect',classifiers.filter(m=>m.sampling==='contiguous'),nameOf,'Нужен классификатор на соседних кадрах');
  options('purifier',[...state.models].reverse().filter(m=>m.kind==='purifier'&&m.status==='trained'&&m.classifier_id===$('classifier').value).sort((a,b)=>Number(b.diagnostics?.decision==='passed')-Number(a.diagnostics?.decision==='passed')),m=>m.architecture==='fastdvdnet'?`${nameOf(m)} · σ ${m.noise_sigma}/255${m.diagnostics?.decision==='passed'?'':' · экспериментальный'}`:nameOf(m),'Нет очистителя для этой версии');
  const clips=state.videos.filter(v=>v.split===$('experimentSplit').value&&(!$('experimentClass').value||v.class===$('experimentClass').value));
  options('video',clips,v=>`${className(v.class)} · ${v.split} · ${v.path}`,'Сначала импортируйте видео');
  options('source',state.sources,v=>v.title,'Источники не настроены');
  renderControls();
}
function renderControls(){
  const readonly=!canWrite();
  const training=Boolean(activeRun()),purifier=modelById($('purifier').value),video=state.videos.find(v=>v.id===$('video').value),admitted=purifier?.diagnostics?.decision==='passed';
  $('adaptive').disabled=readonly||!admitted;if(!admitted)$('adaptive').checked=false;
  $('run').disabled=readonly||training||pending.has('run')||!video||!purifier||(!admitted&&video.split==='test');
  $('trainClassifier').disabled=readonly||training||pending.size>0||!state.videos.some(v=>v.split==='train');
  $('trainPurifier').disabled=readonly||training||pending.size>0||!$('trainClassifierSelect').value;
  $('collect').disabled=readonly||pending.has('collect')||training;$('importRemote').disabled=readonly||pending.has('importRemote')||training||!$('source').value;
  $('experimentHint').textContent=training?'Выполняется обучение или подготовка модели. Дождитесь завершения.':!purifier?'Для сравнения нужны классификатор и обученный для него очиститель.':!admitted?'Диагностика не пройдена: доступны только технические примеры на validation, без адаптивной атаки.':`${state.settings.frames||8} кадров ${state.settings.size||224}×${state.settings.height||168} · ε ограничивает изменение пикселей. Один клип не является оценкой устойчивости на наборе.`;
}
function runTitle(r){return isModelRun(r)?nameOf(modelById(r.model_id))+(r.type==='preparation'?' · подготовка':''):`${className(r.true_class)} · ${r.adaptive?'adaptive FGSM':'FGSM'}`;}
function renderHistory(){
  const query=$('historySearch').value.toLowerCase(),kind=$('historyFilter').value;
  const runs=[...state.runs].reverse().filter(r=>(!kind||(kind==='training'?isModelRun(r):r.type===kind))&&`${r.id} ${runTitle(r)} ${r.protocol||''}`.toLowerCase().includes(query));
  $('historyRows').innerHTML=runs.map(r=>{
    const result=isModelRun(r)?(r.diagnostics?statusNames[r.diagnostics.decision]:r.type==='preparation'?'Подготовка весов':'Эпоха '+(r.epoch||0)):(r.adaptive?'Адаптивная атака':r.restored?'Класс восстановлен':r.attack_success?'Класс не восстановлен':r.clean?.correct&&!r.purified?.correct?'Ошибка после очистки':'Атака без успеха');
    return `<tr><td><span class="filename">${esc(runTitle(r))}</span><small>${esc(r.id.slice(0,8))} · ${isModelRun(r)?(r.type==='preparation'?'подготовка':'обучение'):esc(r.split||'—')}</small></td><td>${pill(r.status)}</td><td>${esc(result)}</td><td>${fmt(r.seconds)} с</td><td><div class="row-actions"><button data-open="${esc(r.id)}">Открыть</button><a href="/api/runs/${encodeURIComponent(r.id)}/report" title="Скачать HTML-отчёт">Отчёт ${svgIcon('download')}</a></div></td></tr>`;
  }).join('')||'<tr><td colspan="5"><p class="empty-inline">Запусков не найдено. После обучения или сравнения они появятся здесь.</p></td></tr>';
}
async function refresh(){
  if(refreshing||!state.user)return;refreshing=true;
  try{
    const [services,videos,models,runs,sources,settings,own]=await Promise.all([api('status'),api('videos'),api('models'),api('runs'),api('sources'),api('settings'),fetch('/health').then(r=>r.json())]);
    Object.assign(state,{services:{...services,visualization:own},videos,models,runs,sources,settings});
    $('offline').hidden=true;
    $('apiDocs').href=`http://${location.hostname}:${settings.api_port}/docs`;
    renderClasses();renderOverview();renderVideos();renderModels();renderOptions();renderHistory();
    $('updatedAt').textContent='Обновлено '+new Date().toLocaleTimeString('ru-RU',{hour:'2-digit',minute:'2-digit'});
  }catch(error){$('offline').hidden=false;$('connection').innerHTML='<span class="live-dot bad"></span>Нет соединения';throw error;}finally{refreshing=false;}
}
function drawFrame(){
  const previews=state.result?.previews;if(!previews)return;
  for(const key of ['clean','attacked','purified']){const image=$('image-'+key);if(image)image.src=previews[key][state.frame];}
  $('frame').value=state.frame;$('frameCount').textContent=`${state.frame+1} / ${previews.clean.length}`;
}
function renderResult(r){
  $('experimentClass').value=r.true_class||'';$('experimentSplit').value=r.split||'val';
  $('classifier').value=r.classifier_id;renderOptions();
  $('purifier').value=r.purifier_id;$('video').value=r.video_id;
  $('epsilon').value=Math.round(r.epsilon*255);$('epsilon').oninput();
  $('adaptive').checked=Boolean(r.adaptive);renderControls();
  state.result=r;state.frame=0;state.playing=Boolean(r.previews)&&!matchMedia('(prefers-reduced-motion: reduce)').matches;
  $('experimentEmpty').hidden=true;$('experimentResult').hidden=false;
  $('resultProtocol').textContent=r.adaptive?'АДАПТИВНАЯ АТАКА / ЧЕРЕЗ ВСЮ ЦЕПОЧКУ':'FGSM / АТАКА НА КЛАССИФИКАТОР';
  $('resultTitle').textContent=className(r.true_class);
  $('resultMeta').textContent=`${r.video_name||state.videos.find(v=>v.id===r.video_id)?.path||r.video_id} · ${r.split} · ${r.sampling==='contiguous'?'8 соседних кадров · ':''}${r.resolution?.join('×')||'48×48'} · n=${r.n||1} · ${r.id.slice(0,8)}`;
  $('resultReport').href='/api/runs/'+encodeURIComponent(r.id)+'/report';
  let notice=r.adaptive?(r.attack_success?'Адаптивная атака изменила предсказание защищённой цепочки.':'Адаптивная атака не была успешной на этом клипе.'):!r.clean.correct?'Исходное предсказание неверно: успех атаки и восстановление класса не оцениваются.':!r.attack_success?(r.purified.correct?'Атака не изменила правильный класс.':'Атака не изменила правильный класс, но после очистки предсказание стало неверным.'):r.restored?'После успешной атаки очиститель восстановил правильный класс.':'Атака изменила класс. Очиститель не восстановил правильное предсказание.';
  $('resultNotice').textContent=notice+' Это результат одного клипа, а не доказательство общей устойчивости.';
  $('resultNotice').className='notice'+(r.attack_success&&!r.restored?' danger':'');
  $('comparison').innerHTML=[['clean','Исходное','01'],['attacked','Атака','02'],['purified','Очистка','03']].map(([key,label,index])=>{
    const p=r[key],confidence=Math.max(0,Math.min(1,p.confidence));
    return `<article class="comparison-card"><div class="comparison-label">${label}<small>${index} / КЛИП</small></div>${r.previews?`<img id="image-${key}" alt="${label} видео" src="${esc(r.previews[key][0])}">`:'<div class="empty-inline" style="padding:30px 15px">Кадры не сохранены<br>в старой версии</div>'}<div class="prediction"><div class="section-heading"><b>${esc(className(p.class))}</b>${pill(p.correct?'passed':'failed',p.correct?'Верно':'Ошибка')}</div><div class="confidence-track"><i class="${p.correct?'':'wrong'}" style="width:${100*confidence}%"></i></div><small>Уверенность ${fmt(100*confidence,1)}%</small></div></article>`;
  }).join('');
  $('playback').hidden=!r.previews;
  if(r.previews){$('frame').max=r.previews.clean.length-1;drawFrame();}
  $('playPause').innerHTML=svgIcon(state.playing?'pause':'play');
  $('resultMetrics').innerHTML=stat('PSNR, дБ',`${fmt(r.attacked_quality?.psnr_db)} → ${fmt(r.purified_quality?.psnr_db)}`,'После атаки → после очистки')+stat('Фактический L∞',fmt(r.linf,5),'Изменение атакованного входа')+stat('Время обработки',`${fmt(r.seconds)} с`,'Один клип, один шаг атаки')+stat('Бюджет атаки',`${fmt(r.epsilon*255,1)} / 255`,'EOT 1 · voting 1');
}
async function openRun(id){
  const run=await api('runs/'+encodeURIComponent(id));
  if(run.type==='experiment'){renderResult(run);location.hash='experiment';return;}
  const d=run.diagnostics||{},model=modelById(run.model_id);
  $('dialogType').textContent=(run.type==='preparation'?'ПОДГОТОВКА / ':'ОБУЧЕНИЕ / ')+run.id.slice(0,8);$('dialogTitle').textContent=nameOf(model);
  const detail=(label,value)=>`<div class="detail-item"><span>${esc(label)}</span><strong>${esc(value)}</strong></div>`;
  $('dialogContent').innerHTML=`${pill(run.status)} ${d.decision?pill(d.decision):''}<div class="detail-grid">${run.type==='preparation'?detail('Веса','Готовый FastDVDnet')+detail('Уровень подавления',`${run.noise_sigma??run.parameters?.noise_sigma} / 255`):detail('Эпохи',`${run.epoch||0} / ${run.parameters?.epochs||'—'}`)}${detail('Время',fmt(run.seconds)+' с')}${run.type==='preparation'?detail('PSNR Gaussian до',fmt(d.gaussian_baseline?.psnr_db,2)+' дБ')+detail('PSNR после очистки',fmt(d.gaussian_purified?.psnr_db,2)+' дБ'):detail('Validation loss до',fmt(d.initial_val_loss,6))+detail('Лучший validation loss',fmt(d.best_val_loss,6))}</div>${run.error?`<p class="notice danger">${esc(run.error)}</p>`:''}${run.type==='preparation'?'':chart(run.history)}${d.validation?`<p class="small muted">Точность validation: ${esc(score(d.validation))}</p>`:''}${d.clean?`<p class="small muted">Исходные: ${score(d.clean)} · после FGSM: ${score(d.attacked_baseline)} · очистка: ${score(d.purified)}</p>`:''}<p class="small muted">Диагностика модели не является доказательством устойчивости. Подробные градиенты, контроли и настройки доступны в отчёте.</p><details><summary>Параметры и исходные данные</summary><pre>${esc(JSON.stringify(run,null,2))}</pre></details>`;
  $('dialogReport').href='/api/runs/'+encodeURIComponent(id)+'/report';$('dialogExport').href='/api/runs/'+encodeURIComponent(id)+'/export';
  $('runDialog').showModal();
}
async function train(kind){
  const input=$(kind==='purifier'?'noiseSigma':kind+'Epochs');if(!input.reportValidity())return;
  const model=await api('models',{kind});
  await api('models/'+model.id+'/train',kind==='purifier'?{noise_sigma:Number(input.value),classifier_id:$('trainClassifierSelect').value}:{epochs:Number(input.value)});
  toast(kind==='purifier'?'Подготовка FastDVDnet запущена. Результат появится в разделе «Модели».':'Обучение запущено. Прогресс и диагностика появятся в разделе «Модели».');await refresh();
}
function action(id,fn){$(id).onclick=async()=>{if(pending.has(id))return;pending.add(id);$(id).disabled=true;$(id).classList.add('loading');try{await fn();}catch(e){toast(e.message||'Не удалось выполнить запрос.',true);}finally{pending.delete(id);$(id).classList.remove('loading');$(id).disabled=false;renderControls();}};}
document.addEventListener('click',event=>{const go=event.target.closest('[data-go]'),open=event.target.closest('[data-open]');if(go)location.hash=go.dataset.go;if(open)openRun(open.dataset.open).catch(e=>toast(e.message,true));});
window.addEventListener('hashchange',navigate);
for(const id of ['videoSearch','splitFilter','classFilter'])$(id).addEventListener('input',()=>{state.page=0;renderVideos();});
for(const id of ['historySearch','historyFilter'])$(id).addEventListener('input',renderHistory);
$('prevPage').onclick=()=>{state.page--;renderVideos();};$('nextPage').onclick=()=>{state.page++;renderVideos();};
$('experimentClass').onchange=renderOptions;$('experimentSplit').onchange=renderOptions;
$('classifier').onchange=renderOptions;$('purifier').onchange=renderControls;$('video').onchange=renderControls;
$('epsilon').oninput=()=>$('epsilonValue').textContent=$('epsilon').value+' / 255';
$('playPause').onclick=()=>{state.playing=!state.playing;$('playPause').innerHTML=svgIcon(state.playing?'pause':'play');};
$('frame').oninput=()=>{state.playing=false;$('playPause').innerHTML=svgIcon('play');state.frame=Number($('frame').value);drawFrame();};
$('closeDialog').onclick=()=>$('runDialog').close();$('runDialog').onclick=e=>{if(e.target===$('runDialog')){const r=$('runDialog').getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)$('runDialog').close();}};
action('collect',async()=>{const r=await api('collect',{});toast(r.added?`Импортировано клипов: ${r.added}.`:'Набор уже загружен, дубликатов нет.');await refresh();});
action('importRemote',async()=>{const r=await api('collect/remote',{source_id:$('source').value});toast(r.added?'Клип загружен из внешнего источника.':'Этот клип уже есть в хранилище.');await refresh();});
action('trainClassifier',()=>train('classifier'));action('trainPurifier',()=>train('purifier'));
action('run',async()=>{const r=await api('experiments',{video_id:$('video').value,classifier_id:$('classifier').value,purifier_id:$('purifier').value,epsilon:Number($('epsilon').value)/255,adaptive:$('adaptive').checked});renderResult(r);await refresh();});
action('refresh',refresh);action('connection',refresh);
setInterval(()=>{if(state.playing&&state.result?.previews&&location.hash==='#experiment'){state.frame=(state.frame+1)%state.result.previews.clean.length;drawFrame();}},350);
setInterval(()=>{if(!document.hidden)refresh().catch(()=>{});},7000);
$('loginForm').onsubmit=async event=>{
  event.preventDefault();$('loginSubmit').disabled=true;$('loginError').textContent='';
  try{const user=await api('auth/login',{username:$('username').value.trim(),password:$('password').value});$('password').value='';setUser(user);await refresh();}
  catch(error){$('loginError').textContent=error.message||'Не удалось выполнить вход.';}
  finally{$('loginSubmit').disabled=false;}
};
async function logout(){try{await api('auth/logout',{});setUser(null);$('loginError').textContent='';$('username').focus();}catch(error){toast(error.message,true);}}
$('logout').onclick=logout;$('mobileLogout').onclick=logout;
navigate();api('auth/me').then(user=>{setUser(user);return refresh();}).catch(error=>{if(error.status!==401)$('loginError').textContent='Не удалось связаться с сервером.';});
