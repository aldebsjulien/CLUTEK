// Contact form: posts to Salesforce Web-to-Lead (into the hidden sf_target iframe)
// and also creates the lead in the Clutek CRM. Same behaviour as the previous site.
(function () {
  var CRM_WEB_TO_LEAD_URL = 'https://crm-one-tan-23.vercel.app/api/web-to-lead/a215a230893149a78d0363a89d12c978';
  var loadedAt = Date.now();
  var form = document.getElementById('contactForm');
  if (!form) return;

  // Phone is optional, but if filled it must look like a real number (7 to 15 digits).
  var phone = document.getElementById('phone');
  function checkPhone() {
    var v = phone.value.trim();
    var digits = v.replace(/\D/g, '').length;
    var ok = !v || (/^[0-9+()\-. ]+$/.test(v) && digits >= 7 && digits <= 15);
    phone.setCustomValidity(ok ? '' : 'Enter a valid phone number, e.g. 514 555-0123.');
  }
  phone.addEventListener('input', checkPhone);
  phone.addEventListener('blur', checkPhone);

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
    var post = function (body) {
      return fetch(CRM_WEB_TO_LEAD_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
        keepalive: true
      }).then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { j.status = r.status; return j; }); });
    };
    post(lead).then(function (res) {
      // The CRM rejects phone numbers it can't parse; keep the lead and move the number into the message.
      if (!res.ok && lead.phone && /phone/i.test(res.message || '')) {
        var rest = Object.assign({}, lead);
        delete rest.phone;
        rest.description = (rest.description ? rest.description + '\n\n' : '') + 'Phone: ' + lead.phone;
        return post(rest);
      }
      return res;
    }).then(function (res) {
      if (!res.ok) console.warn('CRM web-to-lead failed:', res.message || res.status);
    }).catch(function (err) { console.warn('CRM web-to-lead failed:', err); });
  }

  var thanks = document.getElementById('thanks');
  function showThanks() {
    thanks.hidden = false;
    document.getElementById('thanksClose').focus();
  }
  document.getElementById('thanksClose').addEventListener('click', function () { thanks.hidden = true; });
  thanks.addEventListener('keydown', function (e) { if (e.key === 'Escape') thanks.hidden = true; });

  form.addEventListener('submit', function (e) {
    checkPhone();
    // Spam check: bots fill the hidden honeypot or submit within seconds of page load.
    var hp = document.getElementById('hp_website');
    if ((hp && hp.value) || Date.now() - loadedAt < 3000) {
      e.preventDefault();
      showThanks();
      setTimeout(function () { form.reset(); }, 100);
      return;
    }
    // Let the form POST into the hidden iframe (Salesforce), and also send it to the Clutek CRM.
    sendLeadToCrm();
    showThanks();
    setTimeout(function () { form.reset(); }, 100);
  });
})();
