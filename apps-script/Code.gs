// Im Google Sheet: Erweiterungen > Apps Script. Token in Projekteinstellungen > Skripteigenschaften als TOKEN.
const TABS = {
  saetze: ['datum', 'einheit', 'uebung', 'satz', 'kg', 'reps'],
  einheiten: ['datum', 'typ'],           // typ: gym | box | joggen
  koerpergewicht: ['datum', 'kg'],
};

function out(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function tab(name) {
  const ss = SpreadsheetApp.getActive();
  return ss.getSheetByName(name) || (ss.insertSheet(name).appendRow(TABS[name]), ss.getSheetByName(name));
}
function ok(t) { return t === PropertiesService.getScriptProperties().getProperty('TOKEN'); }

// GET ?token=..&action=daten  |  &action=kalender&von=YYYY-MM-DD&bis=YYYY-MM-DD
function doGet(e) {
  const p = e.parameter;
  if (!ok(p.token)) return out({ fehler: 'token' });
  if (p.action === 'daten') {
    const r = {};
    for (const n in TABS) r[n] = tab(n).getDataRange().getDisplayValues().slice(1);
    return out(r);
  }
  if (p.action === 'kalender') {
    const von = new Date(p.von + 'T00:00:00'), bis = new Date(p.bis + 'T23:59:59');
    const ev = [];
    CalendarApp.getAllCalendars().filter(c => c.isMyCalendar()).forEach(c => c.getEvents(von, bis).forEach(x => ev.push({
      id: x.getId(), titel: x.getTitle(), start: x.getStartTime(), ende: x.getEndTime(), ganztags: x.isAllDayEvent(),
      farbe: x.getColor() || c.getColor(), kalender: c.getName(), beschreibung: x.getDescription(),
    })));
    return out(ev);
  }
  return out({ fehler: 'action' });
}

// POST (Content-Type text/plain, JSON-Body): {token, action:'add', tab, row:[...]}  |  {token, action:'delEvent', id}
function doPost(e) {
  const b = JSON.parse(e.postData.contents);
  if (!ok(b.token)) return out({ fehler: 'token' });
  if (b.action === 'add' && TABS[b.tab]) { tab(b.tab).appendRow(b.row); return out({ ok: 1 }); }
  if (b.action === 'delEvent') { CalendarApp.getEventById(b.id).deleteEvent(); return out({ ok: 1 }); }
  return out({ fehler: 'action' });
}
