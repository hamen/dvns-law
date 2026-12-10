# Verifica dei 604 errori «probabili» sul testo vigente (issue #3)

Un esperimento, non un parere legale. È una proposta: `risultati/` e i teoremi non cambiano.

## In breve

- 604 errori controllati sul testo vigente all'8 dicembre 2026, il 9 dicembre 2026, da pagine Normattiva `/uri-res/`.
- Esiti: 586 `confermato`, 11 `non_confermato`, 7 `non_conclusivo`.
- Proposta: 466 a «certo», 68 «salvati da clausola» (l'atto abrogante rinvia alle disposizioni corrispondenti, #9), 11 «superati» (l'errore registrato non è più nel testo vigente), 59 restano «probabili». La colonna `motivo_proposta` di `verifica.csv` dice perché per ogni riga.
- Per 513 dei 515 rinvii a norma abrogata la pagina della norma citata porta la nota di abrogazione con lo stesso atto della `nota_ufficiale`; per i 77 casi in cui la nota è di un comma, la nota sta sul comma citato dal rinvio. Negli altri 2 il rinvio cita tutto l'articolo, ma è soppresso un solo comma.

## Come è stata fatta la verifica

Quattro controlli, con gli script in `scripts/`, e due letture a mano su file:

1. **Testo che cita** (`verifica.py`). Per ogni errore la pagina di `link_citante`. Il rinvio deve esserci, a parole intere. Poi testo e `citazione` sono normalizzati (minuscolo, senza punteggiatura) e il blocco più lungo di caratteri in comune deve coprire almeno l'80% della citazione. Uscita: `controlli/testo_citante.csv`.
2. **Norma citata** (`verifica_bersagli.py`). Per i 515 rinvii a norma abrogata, la pagina dell'articolo citato: deve avere, entro 400 caratteri dall'intestazione dell'articolo, una nota «ARTICOLO ABROGATO» o «SOPPRESSO» con lo stesso atto della `nota_ufficiale`. Se la `nota_ufficiale` è di un comma, una nota «COMMA ABROGATO» o «COMMA SOPPRESSO» deve stare nei primi 200 caratteri di un comma con il numero che il rinvio cita. Per ogni rinvio si guarda un solo articolo e un solo comma. Una pagina che mostra un articolo diverso da quello chiesto non conta (Normattiva mostra l'art. 1 quando l'articolo chiesto non esiste). Per i 3 rinvii a disposizione inesistente, il comma citato non deve essere tra i commi della pagina dell'articolo citato. Uscita: `controlli/norma_citata.csv`.
3. **Comma** (`verifica_comma.py`). Il controllo 1 cerca in tutto l'articolo, quindi un rinvio rimasto in un altro comma conterebbe come presente. Per le 565 righe confermate dal controllo 1, quando `dove` indica un comma (340 righe), lo stesso confronto è ripetuto sul primo comma con quel numero, senza le note redazionali «Note all'art.» in fondo alla pagina. Un articolo di modifica riporta testo con i suoi commi numerati: se il confronto riesce solo su un comma con lo stesso numero più avanti, o se il primo comma con quel numero sta tra virgolette, la riga va letta a mano. Lo stesso script segna le clausole che modificano la norma citata (colonna `clausola_modifica`). Uscita: `controlli/comma.csv`.
4. **Lettura a mano** (`lettura_manuale.tsv`, 46 righe). Le 39 righe che il controllo 1 non conferma e le 7 che il controllo 3 non conferma da solo. Ogni riga ha il link letto, un estratto copiato dalla pagina, il motivo, chi l'ha letta e, per le righe confermate, se il rinvio sta in una clausola di modifica (colonna `clausola_modifica`, decisa da chi legge).
5. **Parole ripetute** (`lettura_parole.tsv`, 56 righe). Ogni parola ripetuta confermata nel testo vigente, letta nella sua frase: è un refuso nel testo normativo o no (vedi sotto). `componi.py` si ferma se una parola ripetuta confermata non ha una riga, se una riga non è una parola ripetuta «probabile» o se un id compare due volte.
6. **Clausole di corrispondenza** (`clausole_corrispondenza.tsv`, 75 righe). Per i rinvii a norma abrogata che sarebbero «certi», la clausola dell'atto abrogante segnalata in #9, riletta sulla pagina ufficiale (vedi sotto). `componi.py` si ferma se una riga è incompleta, non è un rinvio a norma abrogata «probabile», compare due volte o non decide la proposta.

`componi.py` unisce tutto in `verifica.csv`, una riga per errore. La lettura a mano, se c'è, decide l'esito. La proposta «certo» richiede che passino tutti i controlli che valgono per la categoria; lo script si ferma se una riga non passa il controllo per comma e non ha una lettura a mano.

**Regola per `confermato`.** L'errore registrato è il rinvio (o la parola ripetuta) nella disposizione indicata. È confermato se c'è ancora nella stessa disposizione, anche con parole cambiate o un numero di comma diverso. È `non_confermato` se quella disposizione è abrogata o riscritta senza il rinvio, anche quando lo stesso rinvio compare in un altro comma: quello è un errore diverso, non registrato.

**Richieste.** 846 pagine: 567 dei testi che citano, 236 delle norme citate, 40 per le letture a mano e 3 per i rinvii a disposizione inesistente. Tutte il 9 dicembre 2026, ognuna una sola volta, poi lette dalla cache. Nel registro della cache locale (`indice.tsv`, non incluso: è fuori dal repository) l'intervallo più breve tra due di queste richieste è di 8 secondi (una volta); tutti gli altri sono di 10 secondi o più. Per le clausole di corrispondenza, 19 pagine (`controlli/url_clausole.txt`): 2 erano già in cache, 17 lette il 10 dicembre 2026, a 10 secondi o più l'una dall'altra. Solo `/uri-res/`, che `robots.txt` permette; nessuna pagina di ricerca.

**Chi.** I controlli 1-3 sono script. Le 46 letture a mano di `lettura_manuale.tsv` sono di Claude: 39 di un'istanza separata (una, E00343, con esito rivisto da me), 7 mie. Le 56 letture caso per caso di `lettura_parole.tsv` e le 75 righe di `clausole_corrispondenza.tsv` sono mie. La colonna `lettore` lo dice per ogni riga. Anche questo è un modello: per questo ogni riga a mano ha estratto e link.

## Risultati

| Categoria | Errori | `confermato` | `non_confermato` | `non_conclusivo` | «certo» | «salvato da clausola» | «probabile» | «superato» |
|---|---|---|---|---|---|---|---|---|
| `rinvio_a_norma_abrogata` | 515 | 501 | 11 | 3 | 418 | 68 | 18 | 11 |
| `parola_ripetuta` | 60 | 56 | 0 | 4 | 46 | 0 | 14 | 0 |
| `termine_scaduto_alla_pubblicazione` | 17 | 17 | 0 | 0 | 0 | 0 | 17 | 0 |
| `rinvio_che_si_rompera_il_2027` | 9 | 9 | 0 | 0 | 0 | 0 | 9 | 0 |
| `rinvio_a_disposizione_inesistente` | 3 | 3 | 0 | 0 | 2 | 0 | 1 | 0 |
| Totale | 604 | 586 | 11 | 7 | 466 | 68 | 59 | 11 |

**Perché 59 restano «probabili».**
- 10 parole ripetute che la lettura caso per caso non conferma come refuso nel testo normativo (sotto).
- 17 termini scaduti: la frase è nel testo vigente, ma le date non sono ricontrollate. `METODO.md` dà a questa classe una precisione di 16/22, e in #1 passa a «certo» solo caso per caso.
- 9 rinvii che si romperanno nel 2027: restano «probabili» come detto in #3; qui è controllata solo la frase.
- 7 non conclusivi (sotto).
- 7 rinvii con una clausola di corrispondenza che ha una condizione non controllata (sotto).
- 5 rinvii dentro una clausola che modifica la norma citata: E00077, E00081, E00462, E00463, E00584 (domanda 1).
- 2 rinvii a tutto l'art. 82 del d.P.R. 616/1977, di cui è soppresso un solo comma: E00747, E00748.
- 1 errore con frase e rinvio in un comma diverso da quello indicato in `dove`: E00593 (domanda 2).
- 1 rinvio a disposizione inesistente non dimostrato: per l'art. 352 del r.d. 1592/1933 (E00327) Normattiva mostra l'art. 1.

**Parole ripetute, lettura caso per caso (56).** `CONTRIBUTING.md` vuole questa classe a «certo» solo caso per caso. Per ognuna delle 56 parole ripetute confermate nel testo vigente, `lettura_parole.tsv` riporta la frase della pagina, l'esito e il motivo:
- 46 `refuso_nel_testo`: la ripetizione sta in una frase del testo normativo, o dentro una sola cella di tabella (E00849, E00887, E00888). Passano a «certo».
- 4 `tabella`: intestazioni o colonne di tabella fuse dal testo della pagina, con la ripetizione a cavallo di due celle (E00864, E00870, E00880, E00882).
- 2 `preambolo`: la ripetizione sta nel preambolo («Visto…», «Considerato che…»), non nella parte normativa (E00821, E00889).
- 1 `testo_guasto`: mancano parole intorno alla ripetizione (E00805).
- 3 `ocr`: la correzione cambia una lettera, non toglie una parola. «la la parte» è con ogni probabilità «la Ia parte», cioè la prima parte (E00855); «in in contributo» e «un un elenco» sono con ogni probabilità «in un contributo» (E00829) e «in un elenco» (E00903).

Le righe non `refuso_nel_testo` restano «probabili» e non diventano «superate»: la parola ripetuta è nel testo vigente, ma non è (o non è di sicuro) l'errore che la classe descrive. Toglierle dai risultati è una scelta di chi tiene il repository.

**Clausole di corrispondenza (75).** `METODO.md` conta un rinvio «salvato da una clausola» come superato, non rotto: l'atto che ha abrogato la norma dice che i rinvii valgono per le nuove disposizioni. La regola (`scripts/classify_storico.py`, `scripts/reg_classify.py`) non è applicata al blocco statale in vigore. #9 ha trovato le clausole. Per i 75 rinvii che qui sarebbero «certi» le ho rilette sulla pagina ufficiale (vigente all'8 dicembre 2026, lette il 10 dicembre 2026) e ho controllato che la norma citata sia tra quelle a cui la clausola si applica. `clausole_corrispondenza.tsv` riporta per ogni rinvio la clausola, il link, l'estratto, su cosa poggia l'ambito (colonne `ambito` e `riscontro`) e l'eventuale condizione non controllata (colonna `aperto`):
- 38 rinvii: la norma citata è nell'elenco di disposizioni abrogate a cui la clausola rinvia (d.lgs. 267/2000, art. 274: 16; d.P.R. 322/1998, art. 9, commi 8 e 9: 15; d.lgs. 74/2018, art. 21: 3; d.lgs. 193/2007, art. 3: 2; d.lgs. 219/2006, art. 158, comma 1: 1; d.lgs. 81/2008, art. 304, comma 1: 1);
- 7 rinvii: la clausola nomina l'atto o gli articoli citati (d.lgs. 28/2010: 5; d.lgs. 165/2001: 1; d.P.R. 126/2003: 1);
- 30 rinvii: la clausola del d.lgs. 101/2018 copre le disposizioni del d.lgs. 196/2003 «abrogate dal presente decreto», e la nota sulla pagina della norma citata (controllo 2) dice che è abrogata dal d.lgs. 101/2018. La clausola vale per «norme di legge e di regolamento»: 4 atti che citano sono leggi, decreti legislativi o decreti-legge, 25 si dichiarano regolamento nel titolo, 1 no (E00332, sotto).

Tre clausole escludono i «casi di abrogazione per incompatibilità» (d.lgs. 267/2000, art. 275; d.lgs. 165/2001, art. 73; d.lgs. 74/2018, art. 20). Per i 20 rinvii che usano queste clausole l'abrogazione della norma citata è espressa: sta nell'elenco dell'art. 274 del d.lgs. 267/2000, dell'art. 72, comma 1, lettera bb) del d.lgs. 165/2001 o dell'art. 21 del d.lgs. 74/2018.

68 passano a «salvato da clausola». 7 restano «probabili», perché la clausola ha una condizione che non ho controllato: E00240, E00241, E00243, E00244, E00245 (la clausola del d.lgs. 28/2010 vale per i «rinvii operati dalla legge», e l'atto che cita è un regolamento ministeriale); E00332 (la clausola del d.lgs. 101/2018 vale per «norme di legge e di regolamento», e l'atto che cita è un decreto ministeriale che non si dichiara regolamento); E00450 (la clausola del d.lgs. 81/2008 vale «fino all'emanazione dei decreti legislativi di cui al comma 2»).

Non è controllato, rinvio per rinvio, se una disposizione corrispondente esiste davvero; la regola di `METODO.md` guarda solo la clausola. #9 cita un caso senza disposizione corrispondente, `E00399`, che qui non c'è: è già «certo» nella v1.

**Superati (11).**
- In 9 casi il comma che citava è abrogato: E00183, E00246, E00352, E00438, E00465, E00524, E00736; in E00756 e E00757 tutto l'articolo che citava.
- In 2 casi la disposizione è stata riscritta e il rinvio non c'è più: E00597, E00744.
- Per E00183 e E00597 lo stesso rinvio compare in un altro comma dello stesso articolo.

**Non conclusivi (7).**
- E00343: la frase registrata (comma 9) non c'è più; il rinvio compare in un comma 8 riscritto. Dalla pagina non si capisce se è la stessa disposizione rinumerata o un testo nuovo.
- E00466 e E00467: Normattiva mostra l'art. 29 del d.l. 112/2008 solo a frammenti.
- E00801: articolo unico lungo; la pagina ne mostra solo la prima parte, il resto si apre da pagine che non uso.
- E00825, E00835, E00836: il record non indica l'articolo (`dove` vuoto) e non l'ho trovato nel limite di pagine che mi ero dato.

**Controllo per comma.** Delle 340 righe con un comma in `dove`, 333 si confermano sul primo comma con il numero indicato. Le altre 7, lette a mano, restano confermate:
- E00177, E00303, E00911: il comma 1 sostituisce un articolo e ne riporta il testo, che ha un suo comma 2. Il comma 2 dell'articolo che cita viene subito dopo la chiusura delle virgolette, e contiene frase e rinvio.
- E00593: il comma 3 indicato in `dove` è abrogato, ma la frase citata e il rinvio sono nel comma 8, vigente. Per questo resta «probabile».
- E00773, E00781, E00914: il comma 1 riporta il testo di una modifica con commi numerati al suo interno; la frase c'è, ma lo script non la trova intera in un solo pezzo. Anche qui il rinvio sta dentro una clausola di modifica; queste righe restano «probabili» per la loro categoria.

Le altre 225 righe confermate hanno solo il controllo sull'articolo: 199 hanno solo l'articolo in `dove`, 26 hanno `dove` vuoto.

**Rinvii a disposizioni inesistenti (3).** L'art. 29-quater del d.lgs. 152/2006 ha i commi 1-15, 5-bis e 8-bis, non un 9-bis (E00420). L'art. 22 del d.lgs. 82/2005 ha i commi 1-6, 1-bis e 4-bis, non un 3-ter (E00564). In tutti e due i casi la pagina mostra l'articolo intero, con una numerazione dei commi senza salti. E00327: vedi sopra.

## Limiti

- **La nota di abrogazione viene da Normattiva**, come la `nota_ufficiale` del dataset. Il controllo 2 mostra che la nota è sulla pagina vigente all'8 dicembre 2026, non è una prova indipendente dell'abrogazione.
- **Un solo articolo e un solo comma per rinvio.** Se un rinvio cita più articoli o più commi, il controllo 2 guarda solo il primo.
- **Note senza parentesi.** I controlli 2 e 3 riconoscono le note scritte «((COMMA ABROGATO …))». Una nota scritta senza parentesi non viene vista.
- **Parole ripetute.** La lettura caso per caso separa la prosa dalle tabelle, dai preamboli e dal testo guasto, ma non distingue un refuso della legge da uno della trascrizione di Normattiva.
- **Clausole di modifica.** Lo script le cerca solo nelle righe con un comma in `dove`, e le riconosce solo quando il comma si apre con «All'articolo…» o simili e il rinvio sta nei primi 250 caratteri; altre possono sfuggire. Nelle letture a mano lo decide chi legge. In tutto sono 9 righe: le 5 della domanda 1 e E00773, E00781, E00911, E00914, che restano «probabili» per la loro categoria.
- **Estratti.** Nelle righe `online` l'estratto è il testo normalizzato (minuscolo, senza punteggiatura); nelle righe `lettura_manuale` è copiato com'è.

## Domande per il progetto

1. **Rinvii dentro clausole di modifica.** In 5 casi il rinvio sta in una norma che modifica la norma citata (nel testo vigente di E00584: «All'articolo 9 … le parole … sono sostituite»). La modifica ha già avuto effetto quando la norma citata viene abrogata. Va contato come errore? Per ora li lascio «probabili».
2. **Campo `dove`.** E00593 indica il comma 3, ma la frase citata è nel comma 8; per ora resta «probabile». 36 record hanno `dove` vuoto (33 `parola_ripetuta`, 3 `termine_scaduto_alla_pubblicazione`). Va segnalato a parte?

## File

- `verifica.csv`: una riga per ognuno dei 604 errori, con esito, proposta e motivo.
- `lettura_manuale.tsv`: le 46 letture a mano.
- `lettura_parole.tsv`: la lettura caso per caso delle 56 parole ripetute confermate.
- `clausole_corrispondenza.tsv`: le clausole di corrispondenza rilette per 75 rinvii (#9).
- `controlli/url_clausole.txt`: le pagine lette per le clausole. Comprende le clausole di #9 per rinvii che qui non erano «certi» (d.P.R. 542/1999, art. 10; d.P.R. 461/2001, art. 19; d.lgs. 97/2016, art. 43) e gli artt. 4 e 6 del d.lgs. 193/2007, letti per trovare la clausola, che sta nell'art. 5.
- `controlli/`: le uscite dei tre controlli automatici e l'elenco delle pagine lette a mano.
- `scripts/`: `elenca_url.py`, `scarica.py` (download lento con cache), `verifica.py`, `verifica_bersagli.py`, `verifica_comma.py`, `componi.py`, `test_componi.py` (test di `componi.py`: `python3 -m unittest contributi/verifica_probabili/scripts/test_componi.py`).

Per rifare tutto, dalla radice del repository (`S=contributi/verifica_probabili/scripts`, `C=contributi/verifica_probabili/controlli`):

```
python3 $S/elenca_url.py . /tmp
DVNS_RITARDO=10 python3 $S/scarica.py /tmp/url_testi_citanti.txt
DVNS_RITARDO=20 python3 $S/scarica.py /tmp/url_norme_citate.txt
DVNS_RITARDO=20 python3 $S/scarica.py $C/url_lettura_manuale.txt
DVNS_RITARDO=10 python3 $S/scarica.py $C/url_clausole.txt
python3 $S/verifica.py . $C/testo_citante.csv
python3 $S/verifica_bersagli.py . $C/norma_citata.csv
python3 $S/verifica_comma.py . $C/testo_citante.csv $C/comma.csv
python3 $S/componi.py .
```
