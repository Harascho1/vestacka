*** VisioNN ***

NeuralNet blok
--------------
Layers 
	-> broj slojeva (racunajuci i ulazni sloj)
Neurons Per Layer 
	-> broj neurona u svakom od slojeva
Update 
	-> sluzi za update-obanje mreze po zadavanju konfiguracije
Neurons Output Function 
	-> selektovanje izlazne funkcije neurona (za sve slojeve sem ulaznog), sigmoidalna funkcija ide od 0 do 1, dok tangens hiperbolicki ide od -1 do 1

View blok
---------
- Moze se selektovati 1 (ili nijedan) od 3 ponudjena prikaza
Visualization 
	-> vizuelni prikaz mreze (ukoliko je mreza prevelika ova opcija je onemogucena). Boje neurona se krecu u nijansama zelene (ukoliko je izl. vred. pozitivna) ili crvene (izl. negativan) za nulu je crna boja. Tezine veza su takodje oznacene na ovaj nacin. 
	Pritiskom na levo dugme misa na neurone (okrugle) prikazuje se njihova izlazna funkcija (opseg od -20 do 20) sa konkretnom vrednoscu praga (tetha) za taj neuron.
Error 
	-> prikaz grafika greske pri treniranju
Weigths 
	-> tekstualni prikaz tezina veza izmedju odgovarajucih neurona

Inputs and Outputs blok
-----------------------
LowSym 
	-> simbol (1 karakter) niskog binarnog stanja neurona (za sigmoidalnu f-ju je ta vred. 0, dok je za tanh -1)
HighSym 
	-> simbol (1 karakter) visokog binarnog stanja neurona (i za sigmoidalnu i za tanh f-ju je ta vred. 1)
- Ovi simboli se koriste pri interpretaciji zadatih ulaza i ocekivanih izlaza.
EditBox 
	-> ovde se zadaju ulazi i izlazi. Komentari se pisu izmedju {...} zagrada, dok se ' ' \n \t. 
	Format zadavanja trening para (za treniranje) je 
		<niz_simbola_(ulaz)> : <niz_simbola_(ocekivani_izlaz)>
	Format zadavanja ulaza (za simulaciju) je 
		<niz_simbola_(ulaz)> ; 
	Broj simbola u ulazu i ocek. izl. mora da odovara konfiguraciji mreze. Po simuliranju se iza ocekivanih izlaza ili znaka ';' dodaju stvarni izlazi izmedju [...] zagrada.
Slider 
	-> koristi se pri Visualization View-u za prikaz stanja mreze pri odgocarajucem ulaznu (ulaznom paru).

Alowed Errors
-------------
Sim 
	-> dozvoljena razlika u stvarnom i ocekivanom izlazu koja se tolerise pri simulaciji (pri popunjavanju ocek. izl. u "Inputs and Outputs" bloku)
Train 
	-> dozvoljena razlika u stvarnom i ocekivanom izlazu koja se tolerise pri treniranju. Odredjuje zapravo kriterijum obucenosti mreze.

Backpropagation Coefitients
---------------------------
Etha 
	-> koef. uz vred. parcijalnog izvoda greske po ogovarajucoj tezini. Ovakvi clanovi se oduzimaju od odgovarajucih tezina.
Alpha 
	-> odredjuje moment. Njime se mnozi stari vektor promene tezina tako da se i on dodaju postojecim tezinama pri treniranju.