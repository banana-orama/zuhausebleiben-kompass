# Spamhaus-Bounce-Vorfall Liftstar (30.11./03.12.2026) — Evidenz-Notiz

## Ablauf (verifiziert)

1. **Sent 1035** (30.11. ~16:45, an BJelezov@liftstar.de, CC koop@liftstar-marketing.de):
   Qualifizierungsantwort der 14:23-Cron-Session. Kein eigenständiger Send-Readback des
   TO-Adressaten — stattdessen DSN:
2. **DSN Mail 11241** (30.11. 16:49+01:00, MAILER-DAEMON@server51.webgo24.de):
   `<BJelezov@liftstar.de>`: host liftstar-de.mail.protection.outlook.com said:
   **`550 5.7.1 Service unavailable, Client host [185.30.32.51] blocked using Spamhaus`**
   (RCPT-TO-Ablehnung bei Microsoft EOP). CC liftstar-marketing.de fehlt im DSN ⇒
   vermutlich zugestellt. Roh-DSN: `dsn-11241-bounce-1035.eml`.
3. **Resend = Sent 1036** (30.11., nach dem DSN, Betreff „offene Antworten zu Ihren
   fünf Punkten", To BJelezov@liftstar.de; Entwurf `operations/lifta-jelezov-reply.eml.txt`,
   mtime 30.11. 16:49): im Sent-Ordner verifiziert. **Kein DSN in 3 Tagen** (INBOX-Check
   03.12.: neueste Mail bleibt 11241) ⇒ hohe Konfidenz: **zugestellt**.
   Dokumentationslücke: Der 1036-Resend wurde nie in launch-state/AFFILIATE-LINK-STATUS
   erfasst — hiermit nachgeholt.
4. **DNSBL-Status 03.12. 15:05** (dig über System-Resolver, der die Spamhaus-Zone korrekt
   auflöst — Positivkontrolle 2.0.0.127.zen.spamhaus.org → 127.0.0.2/127.0.0.4/127.0.0.10):
   **51.32.30.185 → kein A-Record in zen/sbl/pbl = nicht gelistet.** Public-Resolver
   (1.1.1.1) antworten mit 127.255.255.254 (Open-Resolver-Sperre) — unbeachtlich.
   Der 30.11-Eintrag war damit ein automatisch ablaufender CSS-Eintrag des geteilten
   webgo-Server-IPs; keine Delisting-Aktion nötig.
5. **KONSEQUENZ:** Kein drittes Senden (1036 ist die geltende Antwort). Mailbox-Routine
   pro Lauf prüft künftig gezielt auf neue DSN („Undelivered Mail Returned to Sender"),
   damit Partner-Bounces sofort auffallen statt nach Tagen.

## Offen (Betreiber-/Nebenpfad)

- Sent 1035/1036-Reply-Zeitpunkt aus IMAP-Headern (himalaya blendet Date-Header im
  Read aus) nicht exakt datierbar — Relevanz gering, DSN-UTC-Zeit (15:49:26Z) ist belegt.
- Webgo-Support-Anfrage zur Ursache des 30.11-Eintrags (geteilte IP, ggf. Mitmieter)
  bewusst NICHT gesendet: Eintrag ist abgelaufen, Mailzugestellt-Kette wiederhergestellt;
  bei Wiederholung inform senden.
