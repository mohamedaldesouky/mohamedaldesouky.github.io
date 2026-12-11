(function () {
  var API = 'https://api.github.com';
  var LS_TOKEN = 'aa_token', LS_REPO = 'aa_repo', LS_OWNER = 'aa_owner';
  var $ = function (id) { return document.getElementById(id); };

  var MONTHS = ['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];
  function todayAr() {
    var d = new Date();
    return d.getDate() + ' ' + MONTHS[d.getMonth()] + ' ' + d.getFullYear();
  }

  function b64utf8(s) {
    var bytes = new TextEncoder().encode(s), bin = '';
    for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    return btoa(bin);
  }
  function unb64utf8(b64) {
    var bin = atob((b64 || '').replace(/\s/g, ''));
    var bytes = Uint8Array.from(bin, function (c) { return c.charCodeAt(0); });
    return new TextDecoder().decode(bytes);
  }
  function setMsg(el, text, kind) {
    el.textContent = text;
    el.className = 'msg' + (kind ? ' ' + kind : '');
  }
  function token() { return localStorage.getItem(LS_TOKEN) || ''; }
  function repo() {
    var r = localStorage.getItem(LS_REPO) || 'mohamedaldesouky.github.io';
    if (r === 'analytical-archive') { r = 'mohamedaldesouky.github.io'; localStorage.setItem(LS_REPO, r); }
    return r;
  }
  function owner() { return localStorage.getItem(LS_OWNER) || ''; }

  async function gh(path, opts) {
    opts = opts || {};
    var res = await fetch(API + path, {
      method: opts.method || 'GET',
      headers: {
        'Authorization': 'Bearer ' + token(),
        'Accept': 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28'
      },
      body: opts.body ? JSON.stringify(opts.body) : undefined
    });
    var data = null;
    var text = await res.text();
    try { data = text ? JSON.parse(text) : null; } catch (e) { data = null; }
    if (!res.ok) {
      var m = (data && data.message) || res.status + ' ' + res.statusText;
      throw new Error(m);
    }
    return data;
  }

  async function saveSetup() {
    var t = $('token').value.trim(), r = $('repo').value.trim();
    if (!t) { setMsg($('setupMsg'), 'الصق التوكن الأول.', 'err'); return; }
    if (!r) { setMsg($('setupMsg'), 'اكتب اسم المستودع.', 'err'); return; }
    localStorage.setItem(LS_TOKEN, t);
    localStorage.setItem(LS_REPO, r);
    setMsg($('setupMsg'), 'بختبر الاتصال…');
    try {
      var user = await gh('/user');
      localStorage.setItem(LS_OWNER, user.login);
      var rep = await gh('/repos/' + user.login + '/' + r);
      setMsg($('setupMsg'), 'تمام ✅ متصل بحساب ' + user.login + ' والمستودع ' + rep.name + ' — الفرع: ' + rep.default_branch, 'ok');
    } catch (e) {
      setMsg($('setupMsg'), 'مشكلة في الاتصال: ' + e.message, 'err');
    }
  }

  function fileToB64(file) {
    return new Promise(function (resolve, reject) {
      var fr = new FileReader();
      fr.onload = function () {
        var s = String(fr.result);
        resolve(s.slice(s.indexOf(',') + 1));
      };
      fr.onerror = function () { reject(new Error('مش قادر أقرا الصورة')); };
      fr.readAsDataURL(file);
    });
  }

  async function publish() {
    var btn = $('publishBtn'), msg = $('msg');
    var title = $('title').value.trim();
    var cat = $('cat').value.trim() || 'تحليل سياسي';
    var type = $('type').value === 'news' ? 'news' : 'article';
    var date = $('date').value.trim() || todayAr();
    var summary = $('summary').value.trim();
    var bodyText = $('body').value.trim();
    var coverFile = $('cover').files[0];

    if (!token() || !repo() || !owner()) { setMsg(msg, 'كمّل الإعداد فوق الأول (التوكن واسم المستودع).', 'err'); return; }
    if (title.length < 3) { setMsg(msg, 'اكتب عنوان المقال.', 'err'); return; }
    if (bodyText.length < 40) { setMsg(msg, 'نص المقال قصير جدًا.', 'err'); return; }
    if (!coverFile) { setMsg(msg, 'لازم ترفع صورة غلاف للمقال قبل النشر.', 'err'); return; }

    btn.disabled = true;
    try {
      setMsg(msg, 'بجهّز المقال…');
      var path = '/repos/' + owner() + '/' + repo() + '/contents/articles.json';
      var cur = await gh(path);
      var list = JSON.parse(unb64utf8(cur.content));
      if (!Array.isArray(list)) throw new Error('ملف المقالات غير متوقع');

      var now = new Date();
      var slug = 'maqal-' + now.getFullYear() + String(now.getMonth() + 1).padStart(2, '0') + String(now.getDate()).padStart(2, '0') + '-' + Math.random().toString(36).slice(2, 6);
      var coverPath = null;

      if (coverFile) {
        setMsg(msg, 'برفع صورة الغلاف…');
        var ext = (coverFile.name.split('.').pop() || 'jpg').toLowerCase();
        if (['jpeg', 'jpg', 'png', 'webp'].indexOf(ext) < 0) ext = 'jpg';
        coverPath = 'covers/' + slug + '.' + ext;
        await gh('/repos/' + owner() + '/' + repo() + '/contents/' + coverPath, {
          method: 'PUT',
          body: { message: 'غلاف: ' + title, content: await fileToB64(coverFile) }
        });
      }

      var paras = bodyText.split(/\n\s*\n/).map(function (p) { return p.trim(); }).filter(Boolean);
      var items = paras.map(function (p, i) { return { t: i === 0 ? 'lead' : 'p', x: p.replace(/\s*\n\s*/g, ' ') }; });

      var entry = {
        type: type,
        cat: [cat, cat],
        date: [date, date],
        t: [title, title],
        s: [summary || paras[0].slice(0, 160), summary || paras[0].slice(0, 160)],
        author: ['محمد سعد الدسوقي', 'Mohamed Saad Eldesouky'],
        href: slug + '.html',
        items: items
      };
      if (coverPath) entry.cover = coverPath;

      list.unshift(entry);

      setMsg(msg, 'بنشر المقال…');
      await gh(path, {
        method: 'PUT',
        body: {
          message: 'مقال جديد: ' + title,
          content: b64utf8(JSON.stringify(list, null, 1)),
          sha: cur.sha
        }
      });

      setMsg(msg, 'تم النشر ✅ الموقع هيتحدّث خلال دقيقة تقريبًا.\nمتابعة البناء: https://github.com/' + owner() + '/' + repo() + '/actions', 'ok');
      $('title').value = ''; $('summary').value = ''; $('body').value = ''; $('cover').value = '';
    } catch (e) {
      setMsg(msg, 'حصلت مشكلة: ' + e.message, 'err');
    } finally {
      btn.disabled = false;
    }
  }

  $('date').value = todayAr();
  if (token()) $('token').value = token();
  $('repo').value = repo();
  $('saveBtn').addEventListener('click', saveSetup);
  $('publishBtn').addEventListener('click', publish);
})();
