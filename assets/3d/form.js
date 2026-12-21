// Contact form: creates the lead in the Clutek CRM (web-to-lead endpoint).
(function () {
  var CRM_WEB_TO_LEAD_URL = 'https://crm-one-tan-23.vercel.app/api/web-to-lead/a215a230893149a78d0363a89d12c978';
  var loadedAt = Date.now();
  var form = document.getElementById('contactForm');
  if (!form) return;
  var errorBox = document.getElementById('formError');
  var button = form.querySelector('button[type=submit]');
  var fr = document.documentElement.lang === 'fr';

  // Phone is optional, but if filled it must look like a real number (7 to 15 digits).
  var phone = document.getElementById('phone');
  function checkPhone() {
    var v = phone.value.trim();
    var digits = v.replace(/\D/g, '').length;
    var ok = !v || (/^[0-9+()\-. ]+$/.test(v) && digits >= 7 && digits <= 15);
    phone.setCustomValidity(ok ? '' : (fr ? 'Entrez un numéro valide, par ex. 514 555-0123.' : 'Enter a valid phone number, e.g. 514 555-0123.'));
  }
  phone.addEventListener('input', checkPhone);
  phone.addEventListener('blur', checkPhone);

  function post(body) {
    return fetch(CRM_WEB_TO_LEAD_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
      keepalive: true
    }).then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { j.status = r.status; if (j.ok === undefined) j.ok = r.ok; return j; }); });
  }

  function sendLeadToCrm() {
    var v = function (name) { return ((form.elements[name] && form.elements[name].value) || '').trim(); };
    var lead = {
      first_name: v('first_name'),
      last_name: v('last_name'),
      email: v('email'),
      company: v('company') || '[not provided]',
      phone: v('phone'),
      description: v('description'),
      _elapsed: String(Date.now() - loadedAt)
    };
    if (!lead.phone) delete lead.phone;
    return post(lead).then(function (res) {
      // The CRM rejects phone numbers it can't parse; keep the lead and move the number into the message.
      if (!res.ok && lead.phone && /phone/i.test(res.message || '')) {
        var rest = Object.assign({}, lead);
        delete rest.phone;
        rest.description = (rest.description ? rest.description + '\n\n' : '') + 'Phone: ' + lead.phone;
        return post(rest);
      }
      return res;
    });
  }

  var thanks = document.getElementById('thanks');
  // Shows the visitor their request as the new lead it just became (only what they typed, in their own browser).
  function fillLead() {
    var v = function (name) { return ((form.elements[name] && form.elements[name].value) || '').trim(); };
    var set = function (id, text) { var el = document.getElementById(id); if (el) el.textContent = text; return el; };
    set('leadName', (v('first_name') + ' ' + v('last_name')).trim());
    set('leadCo', v('company')).hidden = !v('company');
    set('leadEmail', v('email'));
    set('leadPhone', v('phone'));
    var phoneRow = document.getElementById('leadPhoneRow');
    if (phoneRow) phoneRow.hidden = !v('phone');
  }
  function showThanks() {
    fillLead();
    thanks.hidden = false;
    document.getElementById('thanksClose').focus();
  }
  document.getElementById('thanksClose').addEventListener('click', function () { thanks.hidden = true; });
  thanks.addEventListener('keydown', function (e) { if (e.key === 'Escape') thanks.hidden = true; });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    checkPhone();
    if (!form.reportValidity()) return;
    errorBox.hidden = true;
    // Spam check: bots fill the hidden honeypot or submit within seconds of page load.
    var hp = document.getElementById('hp_website');
    if ((hp && hp.value) || Date.now() - loadedAt < 3000) {
      showThanks();
      form.reset();
      return;
    }
    button.disabled = true;
    sendLeadToCrm().then(function (res) {
      if (!res.ok) throw new Error(res.message || res.status);
      showThanks();
      form.reset();
    }).catch(function (err) {
      console.warn('CRM web-to-lead failed:', err);
      errorBox.hidden = false;
    }).then(function () { button.disabled = false; });
  });
})();
