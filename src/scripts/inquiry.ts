/**
 * Sends the inquiry as JSON to PUBLIC_INQUIRY_ENDPOINT (an n8n webhook, for example).
 * Without an endpoint it opens the visitor's email app with the message written out, and says so.
 */
export {};

const form = document.querySelector<HTMLFormElement>('[data-inquiry]')!;
const statusLine = form.querySelector<HTMLElement>('[data-status]')!;
const submit = form.querySelector<HTMLButtonElement>('[type="submit"]')!;
const submitLabel = submit.querySelector<HTMLElement>('[data-label]')!;
const endpoint = form.dataset.endpoint;
const email = form.dataset.email!;
const fields = Array.from(form.querySelectorAll<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>('[data-field]'));
const opened = Date.now();

const messages: Record<string, string> = {
  name: 'Enter your name so we know who to reply to.',
  email: 'Enter an email address like name@example.com.',
  type: 'Choose the option closest to your project.',
  message: 'Tell us a little about the project, at least 20 characters.',
};
function validate(field: (typeof fields)[number]) {
  const error = form.querySelector<HTMLElement>(`#${field.id}-error`);
  if (!error) return true;
  const ok = field.checkValidity();
  field.setAttribute('aria-invalid', String(!ok));
  error.textContent = ok ? '' : (messages[field.name] ?? field.validationMessage);
  return ok;
}
fields.forEach((f) => {
  f.addEventListener('blur', () => f.value && validate(f));
  f.addEventListener('input', () => f.getAttribute('aria-invalid') === 'true' && validate(f));
});
const say = (text: string, kind: 'ok' | 'error' | '') => { statusLine.textContent = text; statusLine.dataset.kind = kind; };

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const invalid = fields.filter((f) => !validate(f));
  if (invalid.length) { say('Check the highlighted fields, then send again.', 'error'); invalid[0]!.focus(); return; }

  const { company, ...data } = Object.fromEntries(new FormData(form)) as Record<string, string>;
  if (company || Date.now() - opened < 2500) { say('That was very quick. Wait a moment, then send again.', 'error'); return; } // honeypot and speed check

  if (!endpoint) {
    const body = [`Name: ${data.name}`, `Email: ${data.email}`, `Project: ${data.type}`, `Location: ${data.location || 'Not given'}`, '', data.message].join('\n');
    location.href = `mailto:${email}?subject=${encodeURIComponent(`Project inquiry from ${data.name}`)}&body=${encodeURIComponent(body)}`;
    say(`Your email app should now be open with the message ready. Press send there. If nothing opened, write to ${email}.`, 'ok');
    return;
  }

  submit.disabled = true; submitLabel.textContent = 'Sending';
  say('', '');
  try {
    const res = await fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify({ ...data, page: location.href, sentAt: new Date().toISOString() }), signal: AbortSignal.timeout(15000) });
    if (!res.ok) throw new Error(String(res.status));
    form.reset();
    say('Inquiry sent. We will reply to the email address you gave.', 'ok');
  } catch {
    say(`The inquiry did not go through. Your text is still here, so try again, or email ${email}.`, 'error');
  } finally {
    submit.disabled = false; submitLabel.textContent = 'Send inquiry';
  }
});
