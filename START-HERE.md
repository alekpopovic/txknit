# TxKnit · početak rada

Ovaj paket je spreman za razvoj u Codexu. Sadrži 128 zadataka u 16 faza, dokumentaciju, lokalni alat i brending. Početno stanje je 0/128. Verzije su ciljevi razvoja. Nema objavljenog Go modula niti se u paketu nalazi implementacija v2.0.

## Prvo pokretanje

Raspakuj ZIP u prazan direktorijum. Radi iz direktorijuma koji sadrži AGENTS.md i tools/. Za postojeći repo prvo uporedi datoteke i sačuvaj lokalne izmene. Predlog putanje je github.com/alekpopovic/txknit. Ako izabereš drugi repo, promeni predlog u AGENTS.md i dokumentaciji pre zadatka 001. Repo nije rezervisan.

Potreban je Python 3.10+ bez dodatnih paketa. Za razvoj koristi aktuelan podržan Go, Git i Codex. Za integracije od v0.3 potrebna je izolovana test baza ili kontejneri. CLI varijanta podrazumeva prijavljen Codex i lokalni Git repo.

```sh
# Samo ako je ovo nov direktorijum bez Git repozitorijuma
git init
python3 tools/txkit.py check
python3 tools/txkit.py next
```

**U Codex aplikaciji** otvori ovaj direktorijum i nalepi sledeći tekst.

> Pročitaj AGENTS.md i START-HERE.md. Pokreni python3 tools/txkit.py next i izvrši samo prvi nezavršen zadatak iz izlaza. Proveri rezultat i upiši izveštaj prema AGENTS.md. Zatim pokreni python3 tools/txkit.py sync i prikaži mi izmene, rezultate provera i ID sledećeg zadatka. Bez commit-a, push-a i objave.

**Iz terminala** možeš umesto toga koristiti lokalni alat.

```sh
python3 tools/txkit.py run --dry-run
python3 tools/txkit.py run
python3 tools/txkit.py status
python3 tools/txkit.py run --limit 8
```

Poslednja komanda obrađuje do osam zadataka, redom, do prve prepreke ili kraja trenutne faze. Svaki zadatak pokreće zaseban poziv Codex CLI-ja i može trošiti kvotu. Alat predlaže medium ili high po zadatku. Koristi podrazumevani model iz svog Codexa. Ako želiš drugačiji nivo, dodaj --effort high ili --effort medium. U aplikaciji ručno izaberi podržani nivo.

## Nastavak i pregled

- Otvori [TxKnit-Board.html](TxKnit-Board.html) u pregledaču. Radi bez servera. Pretraži cilj ili test, izaberi verziju i kopiraj ceo prompt. [ROADMAP.md](ROADMAP.md) prikazuje redosled.
- Za pregled konkretnog zadatka koristi `python3 tools/txkit.py show 023`. Za nastavak u aplikaciji ponovi početni tekst. CLI sam sinhronizuje tablu posle uspešnog poziva.
- Izvor stanja su zapisi u codex/evidence/. Posle ručne izmene pokreni `python3 tools/txkit.py sync`, zatim osveži HTML. Izdvojena kopija van projekta ostaje snimak početnog stanja.
- Ako je zadatak blokiran, pregledaj JSON, reši uzrok i pokreni `python3 tools/txkit.py run --retry-blocked`. Ne menjaj status bez testa. Ako je Codex prekinut usred rada, proveri git diff i poslednji izveštaj pre nastavka. Samo ako nema aktivnog procesa, ukloni praznu zaostalu bravu komandom `rmdir codex/.runner.lock`.
- Sačuvaj izveštaje uz kod. Posle svake faze pregledaj promene, pokreni relevantne testove i napravi lokalnu kontrolnu tačku u svom Git toku rada. Alat proverava strukturu izveštaja i redosled. Rezultate testova potvrđuju razvojno okruženje i CI.
- Uputstva za GitHub su u [branding/README.md](branding/README.md). Izdavanje, izbor licence, podešavanje repozitorijuma i objava ostaju na vlasniku.

Kompletna lista za čitanje je u [codex/ALL-PROMPTS.md](codex/ALL-PROMPTS.md). Izvršavaj pojedinačne promptove. Preflight za sam paket je `python3 tools/selftest.py`.
