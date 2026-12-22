// Im Google Sheet: Erweiterungen > Apps Script. Token in Projekteinstellungen > Skripteigenschaften als TOKEN.
const TABS = {
  saetze: ['datum', 'einheit', 'uebung', 'satz', 'kg', 'reps'],
  einheiten: ['datum', 'typ'],           // typ: gym | box | joggen | calisthenics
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
    CalendarApp.getAllCalendars().filter(c => c.isOwnedByMe()).forEach(c => c.getEvents(von, bis).forEach(x => ev.push({
      id: x.getId(), titel: x.getTitle(), start: x.getStartTime(), ende: x.getEndTime(), ganztags: x.isAllDayEvent(),
      farbe: x.getColor() || c.getColor(), kalender: c.getName(), beschreibung: x.getDescription(),
    })));
    return out(ev);
  }
  return out({ fehler: 'action' });
}

// POST (Content-Type text/plain, JSON-Body): {token, action:'add'|'del', tab, rows:[[...],...]}  |  {token, action:'delEvent', id}
// Spalten als Text speichern, sonst macht Sheets aus "2026-12-21" ein Datum.
function doPost(e) {
  const b = JSON.parse(e.postData.contents);
  if (!ok(b.token)) return out({ fehler: 'token' });
  if (b.action === 'add' && TABS[b.tab] && b.rows.length) {
    const s = tab(b.tab);
    s.getRange(s.getLastRow() + 1, 1, b.rows.length, TABS[b.tab].length).setNumberFormat('@').setValues(b.rows);
    return out({ ok: 1 });
  }
  if (b.action === 'del' && TABS[b.tab]) { // je Eintrag die letzte passende Zeile entfernen
    const s = tab(b.tab), key = r => r.map(v => String(v).replace(',', '.')).join('|');
    b.rows.forEach(r => {
      const i = s.getDataRange().getDisplayValues().map(key).lastIndexOf(key(r));
      if (i > 0) s.deleteRow(i + 1);
    });
    return out({ ok: 1 });
  }
  if (b.action === 'delEvent') { CalendarApp.getEventById(b.id).deleteEvent(); return out({ ok: 1 }); }
  return out({ fehler: 'action' });
}
