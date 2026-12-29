"""Σελίδες: κλειδί -> διεύθυνση, τίτλος, περιγραφή, όνομα στο μενού. Μία πρόθεση αναζήτησης ανά σελίδα.
Τίτλοι: ονοματική φράση 1-4 λέξεων, ποτέ σύνθημα (29/12/2026).
Κανόνες (28/12/2026): οι τιμές γράφονται μόνο στον υπολογιστή κόστους (αρχική) και στη σελίδα κόστους· κάθε πληροφορία μία φορά· κανένας χρόνος παράδοσης σε ημέρες."""
SEL = {
 'arxiki': {'sv': '[[Κατασκευή ιστοσελίδων||Web design]]',
  'el': ('', 'Κατασκευή ιστοσελίδων για επαγγελματίες | Selidio', 'Κατασκευή ιστοσελίδων και landing pages για επαγγελματίες και επιχειρήσεις, με δωρεάν φιλοξενία. Online ραντεβού, εύκολη διαχείριση και SEO.', 'Αρχική'),
  'en': ('en/', 'Web design in Greece for small businesses | Selidio', 'Websites and landing pages for professionals and small businesses in Greece and the EU, with free hosting, online booking, easy updates and SEO.', 'Home')},
 'landing': {'sv': '[[Κατασκευή landing page||Landing page design]]',
  'el': ('landing-page/', 'Κατασκευή landing page για διαφημίσεις | Selidio', 'Κατασκευή landing page για διαφημίσεις στη Google, στο Facebook και στο Instagram: ένα θέμα, τηλέφωνο, σύντομη φόρμα, γρήγορο άνοιγμα και μέτρηση.', 'Landing pages'),
  'en': ('en/landing-pages/', 'Landing page design for ads | Selidio', 'Landing pages for ads on Google, Facebook and Instagram: one subject, a phone number, a short form, fast loading and measurement.', 'Landing pages')},
 'rantevou': {
  'el': ('online-rantevou/', 'Online σύστημα ραντεβού στην ιστοσελίδα σας | Selidio', 'Πρόγραμμα ραντεβού για κομμωτήρια, ιατρεία, κέντρα αισθητικής και γραφεία, μέσα στην ιστοσελίδα σας, με email, Google Calendar και χωρίς συνδρομή.', 'Online ραντεβού'),
  'en': ('en/online-booking/', 'Online booking on your own website | Selidio', 'Appointment booking for hair salons, medical practices and offices, on your own website, with email, Google Calendar and no subscription.', 'Online booking')},
 'seo': {'sv': '[[Ανάλυση και αναβάθμιση SEO||SEO analysis and upgrade]]',
  'el': ('seo-geo/', 'SEO και GEO: ανάλυση και αναβάθμιση ιστοσελίδας | Selidio', 'Ανάλυση και αναβάθμιση SEO για την ιστοσελίδα σας: αναζητήσεις, ανταγωνισμός, κείμενα και τεχνικές διορθώσεις για τη Google, το ChatGPT και το Gemini.', 'SEO και GEO'),
  'en': ('en/seo-geo/', 'SEO and GEO: website analysis and upgrade | Selidio', 'SEO analysis and upgrade for your website: searches, competitors, text and technical fixes for Google, ChatGPT and Gemini.', 'SEO and GEO')},
 'ananeosi': {'sv': '[[Ανακατασκευή ιστοσελίδας||Website redesign]]',
  'el': ('anakataskevi-istoselidas/', 'Ανακατασκευή ιστοσελίδας και νέα σχεδίαση | Selidio', 'Ανακατασκευή παλιάς ιστοσελίδας: νέα σχεδίαση για κινητό και υπολογιστή, στην ίδια διεύθυνση, με μεταφορά κειμένων και ανακατευθύνσεις για τη Google.', 'Ανακατασκευή'),
  'en': ('en/website-redesign/', 'Website redesign at the same address | Selidio', 'A new design for an old website, at the same address, with your text moved over and redirects in place for Google.', 'Redesign')},
 'dikigoroi': {'src': 'epaggelma',
  'el': ('istoselides/dikigoroi/', 'Κατασκευή ιστοσελίδων για δικηγόρους | Selidio', 'Κατασκευή ιστοσελίδων για δικηγόρους και δικηγορικά γραφεία, με σελίδα για κάθε τομέα δικαίου, ραντεβού στο γραφείο ή με βιντεοκλήση και δεύτερη γλώσσα.', 'Δικηγόροι'),
  'v': {'H': 'Κατασκευή ιστοσελίδας για&nbsp;δικηγόρους', 'LD': 'Τομείς δικαίου, βιογραφικό, ραντεβού και αγγλικά.', 'ER': 'nakou',
   'LI': [('Σελίδα για κάθε τομέα δικαίου', 'Κληρονομικά, οικογενειακά, εργατικά, ακίνητα.'), ('Ραντεβού στο γραφείο ή με βιντεοκλήση', 'Επιλογή ώρας και σύντομη περιγραφή της υπόθεσης.'), ('Κείμενα σύμφωνα με τη δεοντολογία', 'Χωρίς υποσχέσεις για το αποτέλεσμα μιας υπόθεσης.'), ('Δεύτερη γλώσσα', 'Για πελάτες από το εξωτερικό με ακίνητα ή κληρονομιές στην Ελλάδα.')]}},
 'kommotiria': {'src': 'epaggelma',
  'el': ('istoselides/kommotiria/', 'Κατασκευή ιστοσελίδας για κομμωτήρια | Selidio', 'Κατασκευή ιστοσελίδας για κομμωτήρια και κέντρα αισθητικής, με online ραντεβού ανά κομμωτή, φωτογραφίες από δουλειές και εύκολη διαχείριση.', 'Κομμωτήρια'),
  'v': {'H': 'Κατασκευή ιστοσελίδας για&nbsp;κομμωτήρια', 'LD': 'Online ραντεβού, τιμοκατάλογος και φωτογραφίες.', 'ER': 'giannis',
   'LI': [('Ραντεβού ανά κομμωτή', 'Χωριστές υπηρεσίες, ώρες και ρεπό.'), ('Χρόνος ανά υπηρεσία', 'Διαφορετική διάρκεια για κούρεμα, βαφή και θεραπεία.'), ('Φωτογραφίες από δουλειές', 'Συλλογή ανά υπηρεσία.'), ('Ωράριο και χάρτης', 'Στην πρώτη οθόνη του κινητού.')]}},
 'michanikoi': {'src': 'epaggelma',
  'el': ('istoselides/michanikoi/', 'Κατασκευή ιστοσελίδας για μηχανικούς | Selidio', 'Κατασκευή ιστοσελίδας για μηχανικούς και τεχνικά γραφεία, με σελίδα για κάθε υπηρεσία, δικαιολογητικά, έργα με φωτογραφίες και φόρμα για προσφορά.', 'Μηχανικοί'),
  'v': {'H': 'Κατασκευή ιστοσελίδας για&nbsp;μηχανικούς', 'LD': 'Υπηρεσίες, δικαιολογητικά, έργα και φόρμα για προσφορά.', 'ER': 'liapis',
   'LI': [('Σελίδα για κάθε υπηρεσία', 'Οικοδομική άδεια, ταυτότητα κτιρίου, τακτοποίηση αυθαιρέτων.'), ('Δικαιολογητικά', 'Λίστα εγγράφων για κάθε υπηρεσία.'), ('Έργα με φωτογραφίες', 'Πριν, κατά τη διάρκεια και μετά.'), ('Φόρμα για προσφορά', 'Με τα στοιχεία που χρειάζονται για την κοστολόγηση.')]}},
 'psychologoi': {'src': 'epaggelma',
  'el': ('istoselides/psychologoi/', 'Κατασκευή ιστοσελίδας για ψυχολόγους και coaches | Selidio', 'Κατασκευή ιστοσελίδας για ψυχολόγους, συμβούλους και coaches, με ήρεμη σχεδίαση, παρουσίαση της προσέγγισής σας και κράτηση για συνεδρίες.', 'Ψυχολόγοι και coaches'),
  'v': {'H': 'Κατασκευή ιστοσελίδας για&nbsp;ψυχολόγους και&nbsp;coaches', 'LD': 'Παρουσίαση, θέματα που αναλαμβάνετε και κράτηση συνεδριών.', 'ER': 'moundo',
   'LI': [('Προσέγγιση και σπουδές', 'Σε απλή γλώσσα, χωρίς ορολογία.'), ('Σελίδα για κάθε θέμα', 'Σχέσεις, άγχος, πένθος, αυτοπεποίθηση.'), ('Συνεδρίες από κοντά ή online', 'Με κράτηση σε όσες ώρες έχετε διαθέσιμες.'), ('Διακριτική φόρμα', 'Μόνο όνομα και τρόπος επικοινωνίας.')]}},
 'iatreia': {'src': 'epaggelma',
  'el': ('istoselides/iatreia/', 'Κατασκευή ιστοσελίδας για γιατρούς και ιατρεία | Selidio', 'Κατασκευή ιστοσελίδας για γιατρούς, οδοντιάτρους και ιατρεία, με online ραντεβού, ειδικότητες, ωράριο και οδηγίες πριν από την εξέταση.', 'Ιατρεία'),
  'v': {'H': 'Κατασκευή ιστοσελίδας για&nbsp;ιατρεία', 'LD': 'Ραντεβού, ειδικότητες, ωράριο και οδηγίες για ασθενείς.', 'ER': 'iat',
   'LI': [('Online ραντεβού', 'Μόνο οι ελεύθερες ώρες, με επιβεβαίωση στο email.'), ('Σελίδα για κάθε εξέταση ή θεραπεία', 'Περιγραφή, διάρκεια, προετοιμασία.'), ('Βιογραφικό και ειδικότητα', 'Σπουδές, κλινική εμπειρία, μέλος συλλόγων.'), ('Ωράριο, χάρτης, ασφαλιστικοί φορείς', 'Στην πρώτη οθόνη του κινητού.'), ('Φόρμα χωρίς ιατρικά στοιχεία', 'Όνομα, τηλέφωνο και επιθυμητή ώρα.')]}},
 'symvouloi': {'src': 'epaggelma',
  'el': ('istoselides/symvouloi/', 'Κατασκευή ιστοσελίδας για συμβούλους επιχειρήσεων | Selidio', 'Κατασκευή ιστοσελίδας για συμβούλους επιχειρήσεων, λογιστές και τεχνικούς ασφαλείας, με σελίδα για κάθε υπηρεσία και φόρμα για προσφορά.', 'Σύμβουλοι'),
  'v': {'H': 'Κατασκευή ιστοσελίδας για&nbsp;συμβούλους', 'LD': 'Για συμβούλους επιχειρήσεων, λογιστές και τεχνικούς ασφαλείας.', 'ER': 'malliaris',
   'LI': [('Σελίδα για κάθε υπηρεσία', 'Σε ποιους απευθύνεται και τι παραδίδεται.'), ('Κλάδοι πελατών', 'Βιομηχανία, εστίαση, κατασκευές, εμπόριο.'), ('Ομάδα', 'Ρόλοι, σπουδές, πιστοποιήσεις.'), ('Φόρμα για προσφορά', 'Αριθμός εργαζομένων, δραστηριότητα, περιοχή.'), ('Άρθρα και ενημερώσεις', 'Για αλλαγές στη νομοθεσία του κλάδου.')]}},
 'sxoleia': {'src': 'epaggelma',
  'el': ('istoselides/scholeia/', 'Κατασκευή ιστοσελίδας για σχολεία και φροντιστήρια | Selidio', 'Κατασκευή ιστοσελίδας για σχολεία, φροντιστήρια και παιδικούς σταθμούς, με ανακοινώσεις, αρχείο ανά σχολικό έτος και προσβασιμότητα.', 'Σχολεία'),
  'v': {'H': 'Κατασκευή ιστοσελίδας για&nbsp;σχολεία', 'LD': 'Για σχολεία, φροντιστήρια και παιδικούς σταθμούς.', 'ER': 'polichnis',
   'LI': [('Ανακοινώσεις με φωτογραφίες', 'Ανάρτηση από πίνακα διαχείρισης, και από κινητό.'), ('Αρχείο ανά σχολικό έτος', 'Με αναζήτηση.'), ('Προσβασιμότητα', 'Αντίθεση, μέγεθος γραμμάτων, πλοήγηση με πληκτρολόγιο.'), ('Προστασία δεδομένων μαθητών', 'Δημοσίευση φωτογραφιών μόνο με συγκατάθεση και άμεση αφαίρεση.'), ('Στοιχεία για γονείς', 'Ωράριο, εγγραφές, δικαιολογητικά, τηλέφωνα.')]}},
 'etaireia': {'el': ('poioi-eimaste/', 'Ποιοι είμαστε: κατασκευή ιστοσελίδων στην Αθήνα | Selidio', 'Το Selidio κατασκευάζει ιστοσελίδες για επαγγελματίες και επιχειρήσεις. Έδρα στην Αθήνα, πελάτες σε όλη την Ελλάδα και στο εξωτερικό.', 'Ποιοι είμαστε'),
  'en': ('en/about/', 'About Selidio: web design in Athens', 'Selidio builds websites for professionals and businesses. Based in Athens, with clients across Greece and abroad.', 'About us')},
 'technognosia': {'el': ('technognosia/', 'Τεχνογνωσία: κώδικας, ταχύτητα, προσβασιμότητα, SEO | Selidio', 'Οι τεχνολογίες και τα πρότυπα πίσω από τις ιστοσελίδες του Selidio: κώδικας από την αρχή, ταχύτητα, WCAG 2.2, δομημένα δεδομένα, προσωπικά δεδομένα.', 'Τεχνογνωσία'),
  'en': ('en/expertise/', 'Expertise: code, speed, accessibility, SEO | Selidio', 'The technology and standards behind Selidio websites: hand-written code, speed, WCAG 2.2, structured data and privacy.', 'Expertise')},
 'erotiseis': {
  'el': ('erotiseis/', 'Συχνές ερωτήσεις για την κατασκευή ιστοσελίδας | Selidio', 'Απαντήσεις για το κόστος, τη φιλοξενία, τα κείμενα, τη διαχείριση, τα online ραντεβού, τη Google και την ανακατασκευή παλιάς ιστοσελίδας.', 'Ερωτήσεις'),
  'en': ('en/questions/', 'Common questions about building a website | Selidio', 'Answers about cost, hosting, text, management, online booking, Google and the redesign of an old website, before you decide.', 'Questions')},
 'kostos': {'el': ('kostos-kataskevis-istoselidas/', 'Κόστος κατασκευής ιστοσελίδας και υπολογιστής τιμής | Selidio', 'Κόστος κατασκευής ιστοσελίδας: landing page 250 €, πλήρης ιστοσελίδα 450 €, online ραντεβού, διαχείριση, SEO. Υπολογιστής τιμής και δωρεάν φιλοξενία.', 'Τιμές'),
  'en': ('en/website-cost/', 'Website cost and price calculator | Selidio', 'Website cost: landing page €250, full website €450, online booking, management panel and SEO. Price calculator and free hosting.', 'Pricing')},
 'nea': {'el': ('nea/', 'Νέα για ιστοσελίδες, Google και ChatGPT | Selidio', 'Άρθρα για το υλικό μιας ιστοσελίδας, την εμφάνιση στη Google και την αναφορά μιας επιχείρησης στις απαντήσεις του ChatGPT.', 'Νέα')},
 'aporrito': {'el': ('aporrito/', 'Απόρρητο και cookies | Selidio', 'Ποια στοιχεία συλλέγει η φόρμα επικοινωνίας του selidio.gr, πού φυλάσσονται, για πόσο και πώς ζητάτε τη διαγραφή τους.', 'Απόρρητο'),
  'en': ('en/privacy/', 'Privacy and cookies | Selidio', 'What the selidio.gr contact form collects, where it is kept, for how long, and how to ask for it to be deleted.', 'Privacy')},
 'x404': {'el': ('404.html', 'Η σελίδα δεν βρέθηκε | Selidio', 'Η σελίδα δεν βρέθηκε.', '404')},
}
DE = {'dikigoroi': 'Δικηγορικό γραφείο σε Αθήνα και Θεσσαλονίκη. Παρουσίαση ανά τομέα δικαίου, online ραντεβού με πίνακα διαχείρισης, ελληνικά και αγγλικά.',
 'michanikoi': 'Πολιτικός μηχανικός σε Αθήνα και Λάρισα. 32 σελίδες στα ελληνικά και στα αγγλικά, με χωριστή σελίδα για κάθε υπηρεσία: Ηλεκτρονική Ταυτότητα Κτιρίου, ΠΕΑ, οικοδομική άδεια, τακτοποίηση αυθαιρέτων.',
 'kommotiria': 'Κομμωτήριο στην Πολίχνη Θεσσαλονίκης. Online ραντεβού με επιλογή κομμωτή και ώρας, πίνακας διαχείρισης, τιμοκατάλογος.',
 'psychologoi': 'The Inward Lab, life coach στο Λονδίνο. Χωριστή σελίδα για κάθε θέμα, κράτηση συνεδριών, αγγλικά, ελληνικά και ισπανικά.',
 'iatreia': 'Υπόδειγμα για παθολογικό ιατρείο. Το ραντεβού βρίσκεται στην πρώτη οθόνη, δίπλα στην ειδικότητα, και ο ασθενής λαμβάνει email με οδηγίες προετοιμασίας.',
 'symvouloi': 'Εταιρεία υγείας και ασφάλειας στην εργασία. 42 σελίδες στα ελληνικά και στα αγγλικά: υπηρεσίες, κλάδοι πελατών, ομάδα, οδηγοί για εργοδότες.',
 'sxoleia': '1ο Δημοτικό Σχολείο Πολίχνης, Θεσσαλονίκη. Ανακοινώσεις από πίνακα διαχείρισης, αρχείο ανά σχολικό έτος, αναζήτηση.'}   # δικό μας δείγμα ανά επάγγελμα, στοιχεία ελεγμένα στα αποθετήρια
from arthra import ARTHRA
SEL.update({k: {'src': 'arthro', 'pa': 'nea', 'ar': k, 'el': (v['p'], v['tit'], v['d'], v['t'])} for k, v in ARTHRA.items()})
FAQ = {
 'kostos': [
  ('[[Αλλάζει η τιμή μετά τη συμφωνία;||Does the price change after we agree?]]', '[[Όχι, για όσα έχουμε συμφωνήσει. Αν προσθέσετε κάτι νέο, το κόστος του συμφωνείται πριν γίνει.||No, not for what we have agreed. If you add something new, we agree on its cost before doing it.]]'),
  ('[[Προστίθενται επιλογές αργότερα;||Can options be added later?]]', '[[Ναι. Ραντεβού, διαχείριση και SEO προστίθενται και σε έτοιμη ιστοσελίδα.||Yes. Booking, management and SEO can be added to a finished website.]]'),
  ('[[Πόσες υποσελίδες έχει η πλήρης ιστοσελίδα;||How many subpages does the full website have?]]', '[[Όσες χρειάζονται οι υπηρεσίες σας. Για μεγάλο αριθμό σελίδων ή δεύτερη γλώσσα, η τιμή συμφωνείται πριν από την έναρξη.||As many as your services need. For a large number of pages or a second language, we agree on the price before starting.]]'),
  ('[[Τι σημαίνει δωρεάν φιλοξενία;||What does free hosting mean?]]', '[[Η ιστοσελίδα λειτουργεί σε υπηρεσία που δεν χρεώνει φιλοξενία. Πληρώνετε μόνο το όνομα, στην εταιρεία όπου το κατοχυρώνετε.||The website runs on a service that does not charge for hosting. You only pay for the domain name, to the company where you register it.]]')],
 'landing': [
  ('[[Αναλαμβάνετε και τις διαφημίσεις;||Do you run the ads as well?]]', '[[Όχι. Φτιάχνουμε τη σελίδα όπου οδηγεί η διαφήμιση. Τη διαφήμιση τη χειρίζεστε εσείς ή ο διαφημιστής σας.||No. We build the page the ad leads to. You or your advertiser run the ad itself.]]'),
  ('[[Μπαίνει σε ιστοσελίδα που έχω ήδη;||Can it be added to my existing website?]]', '[[Ναι, ως χωριστή σελίδα στο ίδιο όνομα.||Yes, as a separate page on the same domain.]]'),
  ('[[Γίνεται αργότερα πλήρης ιστοσελίδα;||Can it become a full website later?]]', '[[Ναι. Προστίθενται σελίδες για υπηρεσίες και έργα, χωρίς νέα κατασκευή από την αρχή.||Yes. Pages for services and past work are added without starting again.]]'),
  ('[[Χρειάζεται μπάρα για cookies;||Does it need a cookie banner?]]', '[[Ναι, όταν υπάρχει μέτρηση με Google Analytics ή Google Ads. Τίποτα δεν φορτώνει πριν από την αποδοχή.||Yes, when Google Analytics or Google Ads is used. Nothing loads before the visitor accepts.]]')],
 'iatreia': [
  ('Μπορεί ο ασθενής να ακυρώσει μόνος του;', 'Ναι, από τον σύνδεσμο στο email επιβεβαίωσης. Η ώρα ελευθερώνεται αμέσως.'),
  ('Συνδέεται με το ημερολόγιό μου;', 'Ναι, με το Google Calendar.'),
  ('Αποθηκεύονται ιατρικά στοιχεία;', 'Όχι. Η φόρμα ζητά μόνο στοιχεία επικοινωνίας και ώρα.')],
 'symvouloi': [
  ('Μπορεί να αλλάζει η φόρμα προσφοράς;', 'Ναι. Τα πεδία ορίζονται ανά υπηρεσία.'),
  ('Θα υπάρχουν άρθρα;', 'Αν τα γράφετε, ναι, με χωριστή σελίδα για το καθένα.'),
  ('Γίνεται και στα αγγλικά;', 'Ναι, με κείμενα γραμμένα στα αγγλικά και όχι αυτόματη μετάφραση.')],
 'sxoleia': [
  ('Ποιος ανεβάζει τις ανακοινώσεις;', 'Όσοι ορίσει η διεύθυνση, από τον πίνακα διαχείρισης. Η δημοσίευση μπορεί να θέλει έγκριση.'),
  ('Αφαιρείται μια φωτογραφία αν το ζητήσει γονέας;', 'Ναι, από τον πίνακα, χωρίς να μείνει στην ιστοσελίδα.'),
  ('Μεταφέρονται οι παλιές ανακοινώσεις;', 'Ναι, από WordPress ή από άλλη ιστοσελίδα, όταν υπάρχει πρόσβαση ή αντίγραφο.')],
 'ananeosi': [
  ('[[Θα μείνει κλειστή όσο δουλεύετε;||Will it be offline while you work?]]', '[[Όχι. Η παλιά μένει ανοιχτή ώσπου να εγκρίνετε τη νέα.||No. The old one stays online until you approve the new one.]]'),
  ('[[Θα χάσω τη θέση μου στη Google;||Will I lose my place on Google?]]', '[[Κάθε παλιά διεύθυνση οδηγεί στην αντίστοιχη νέα, ώστε η Google να βρει τις σελίδες σας. Μικρές αυξομειώσεις τις πρώτες εβδομάδες είναι συνηθισμένες.||Every old address leads to the matching new one, so Google can find your pages. Small ups and downs in the first weeks are common.]]'),
  ('[[Κι αν δεν έχω τους κωδικούς της παλιάς;||What if I do not have the old passwords?]]', '[[Χρειαζόμαστε πρόσβαση μόνο στο όνομα (.gr). Αν λείπει, σας λέμε τι να ζητήσετε από την εταιρεία όπου το έχετε κατοχυρώσει.||We only need access to the domain name. If that is missing, we tell you what to ask the company where it is registered.]]')],
 'dikigoroi': [
  ('Μπορεί ο πελάτης να στείλει έγγραφα;', 'Μπορεί να τα αναφέρει στο μήνυμα και να τα στείλει στο email σας. Η φόρμα δεν ζητά στοιχεία της υπόθεσης.'),
  ('Θα μπουν άρθρα;', 'Αν γράφετε, ναι. Κάθε άρθρο παίρνει δική του σελίδα. Με πίνακα διαχείρισης το ανεβάζετε μόνοι σας.'),
  ('Χωρούν και οι συνεργάτες του γραφείου;', 'Ναι, με βιογραφικό και τομέα για τον καθένα.')],
 'kommotiria': [
  ('Μπαίνουν και τα τηλεφωνικά ραντεβού;', 'Ναι. Τα γράφετε στο ίδιο ημερολόγιο και η ώρα κλείνει και στη σελίδα.'),
  ('Μπορώ να εγκρίνω κάθε ραντεβού;', 'Ναι, ή να αφήσετε το σύστημα να επιβεβαιώνει μόνο του.'),
  ('Πού φαίνονται οι τιμές;', 'Σε τιμοκατάλογο, με τη διάρκεια δίπλα σε κάθε υπηρεσία.')],
 'michanikoi': [
  ('Φτάνουν λίγες φωτογραφίες από έργα;', 'Ναι. Συμπληρώνουμε με τεχνικά σχέδια και κίνηση, όπως τομές και κατόψεις.'),
  ('Θα γράψετε εσείς τα τεχνικά κείμενα;', 'Τα ετοιμάζουμε και τα ελέγχετε εσείς, ώστε κάθε όρος και διάταξη να είναι σωστά.'),
  ('Μπορεί να δουλεύει για μία περιοχή;', 'Ναι. Η περιοχή γράφεται στις σελίδες των υπηρεσιών, ώστε να τη διαβάζει και η Google.')],
 'psychologoi': [
  ('Πρέπει να μπει φωτογραφία μου;', 'Δεν είναι υποχρεωτικό. Βοηθά όμως όποιον διαλέγει σε ποιον θα μιλήσει.'),
  ('Ο πελάτης γράφει γιατί έρχεται;', 'Μόνο αν το θέλετε. Για προσωπικά θέματα προτείνουμε η φόρμα να ζητά όνομα και τρόπο επικοινωνίας, τίποτα άλλο.'),
  ('Γίνεται και στα αγγλικά;', 'Ναι, για όσους κάνουν συνεδρίες online από το εξωτερικό.')],
 'arxiki': [
  ('[[Τι ανεβάζει την τιμή;||What makes the price go up?]]', '[[Οι περισσότερες σελίδες, η δεύτερη γλώσσα και οι ειδικές λειτουργίες, όπως τα online ραντεβού.||More pages, a second language and special features such as online booking.]]'),
  ('[[Τι πληρώνω κάθε χρόνο;||What do I pay every year?]]', '[[Μόνο το όνομα της ιστοσελίδας (domain). Η φιλοξενία είναι δωρεάν και δεν υπάρχει συνδρομή.||Only your domain name. Hosting is free and there is no subscription.]]'),
  ('[[Τι χρειάζεστε από εμένα;||What do you need from me?]]', '[[Κατάλογο υπηρεσιών, στοιχεία επικοινωνίας, λογότυπο και φωτογραφίες, αν υπάρχουν.||A list of services, contact details, your logo and photos if you have them.]]'),
  ('[[Ποιος γράφει τα κείμενα;||Who writes the text?]]', '[[Εμείς, από όσα μας πείτε για τη δουλειά σας. Τα διορθώνετε πριν δημοσιευτούν.||We do, from what you tell us about your work. You correct it before it is published.]]'),
  ('[[Κι αν δεν έχω φωτογραφίες;||What if I have no photos?]]', '[[Σχεδιάζουμε γραφικά για το επάγγελμά σας. Οι φωτογραφίες μπαίνουν όποτε τις έχετε.||We design graphics for your profession. Photos can be added whenever you have them.]]'),
  ('[[Χρησιμοποιείτε WordPress;||Do you use WordPress?]]', '[[Όχι. Ο κώδικας γράφεται από την αρχή, οπότε δεν υπάρχουν πρόσθετα που θέλουν ενημερώσεις.||No. The code is written from scratch, so there are no plugins to update.]]'),
  ('[[Αλλάζω μόνος μου κείμενα και φωτογραφίες;||Can I change text and photos myself?]]', '[[Ναι, με πίνακα διαχείρισης φτιαγμένο για την ιστοσελίδα σας. Χωρίς πίνακα, μας στέλνετε την αλλαγή και τη συμφωνούμε πριν γίνει.||Yes, with a management panel made for your website. Without one, you send us the change and we agree on it before we do it.]]'),
  ('[[Μπορεί να μεγαλώσει αργότερα;||Can it grow later?]]', '[[Ναι. Προστίθενται σελίδες, δεύτερη γλώσσα ή ραντεβού χωρίς νέα κατασκευή.||Yes. Pages, a second language or booking can be added without rebuilding it.]]'),
  ('[[Μπαίνουν online ραντεβού;||Can it take online bookings?]]', '[[Ναι, με τις ελεύθερες ώρες σας, email επιβεβαίωσης και σύνδεση με το Google Calendar. <a href="{{u:rantevou}}">Λειτουργίες</a>||Yes, with your free time slots, confirmation emails and Google Calendar. <a href="{{u:rantevou}}">Features</a>]]'),
  ('[[Πότε θα εμφανιστεί στη Google;||When will it appear on Google?]]', '[[Η ανίχνευση παίρνει από λίγες ημέρες έως λίγες εβδομάδες. Τη δηλώνουμε εμείς, μόλις δημοσιευτεί.||Crawling takes from a few days to a few weeks. We submit the website as soon as it is published.]]'),
  ('[[Έχω ήδη όνομα (.gr) και email. Θα χαθούν;||I already have a domain and email. Will I lose them?]]', '[[Όχι. Μένουν στην εταιρεία όπου τα έχετε και αλλάζει μόνο η ιστοσελίδα.||No. They stay with your current provider and only the website changes.]]'),
  ('[[Εξυπηρετείτε εκτός Αθήνας;||Do you work outside Athens?]]', '[[Ναι, σε όλη την Ελλάδα και στο εξωτερικό, με τηλέφωνο, email ή βιντεοκλήση.||Yes, across Greece and abroad, by phone, email or video call.]]')],
 'rantevou': [
  ('[[Υπάρχει μηνιαία συνδρομή;||Is there a monthly subscription?]]', '[[Όχι. Το σύστημα στήνεται στον δικό σας λογαριασμό Google και μένει δικό σας.||No. The system is set up in your own Google account and stays yours.]]'),
  ('[[Γίνεται για περισσότερους από έναν εργαζόμενους;||Does it work for more than one member of staff?]]', '[[Ναι, με ξεχωριστές υπηρεσίες, ώρες και ρεπό για τον καθένα.||Yes, with separate services, hours and days off for each person.]]'),
  ('[[Μπαίνει στην ιστοσελίδα που έχω ήδη;||Can it be added to my existing website?]]', '[[Στις περισσότερες περιπτώσεις ναι. Στείλτε μας τη διεύθυνση για να τη δούμε.||In most cases, yes. Send us the address and we will take a look.]]')],
 'seo': [
  ('[[Τι είναι το GEO;||What is GEO?]]', '[[Η προσαρμογή της ιστοσελίδας ώστε να τη διαβάζουν σωστά και να την αναφέρουν το ChatGPT, το Gemini και το Perplexity όταν τους ζητούν πρόταση.||Shaping your website so that ChatGPT, Gemini and Perplexity read it correctly and mention it when someone asks for a suggestion.]]'),
  ('[[Θα βγω πρώτος στη Google;||Will I rank first on Google?]]', '[[Κανείς δεν μπορεί να το υποσχεθεί. Μετράμε τη θέση σας πριν και μετά, ώστε να βλέπετε τι άλλαξε.||Nobody can promise that. We measure your position before and after, so you can see what changed.]]'),
  ('[[Πότε είναι η σωστή στιγμή;||When is the right time?]]', '[[Για νέα ιστοσελίδα, περίπου έναν μήνα μετά τη δημοσίευση, όταν υπάρχουν οι πρώτες μετρήσεις. Για παλιότερη, οποτεδήποτε.||For a new website, about a month after launch, once there are figures to work with. For an older one, at any time.]]')],
}
EPAG = ('dikigoroi', 'michanikoi', 'kommotiria', 'iatreia', 'psychologoi', 'symvouloi', 'sxoleia')

# σελίδα «Ερωτήσεις»: ομάδες από τις ίδιες απαντήσεις, χωρίς δεύτερη διατύπωση
_p = lambda k, *n: [FAQ[k][i] for i in n]
OMAD = [('[[Κόστος||Cost]]', _p('arxiki', 0, 1) + _p('kostos', 0, 3)),
 ('[[Κατασκευή||Building the website]]', _p('arxiki', 2, 3, 4, 5, 7, 11)),
 ('[[Διαχείριση και ραντεβού||Management and booking]]', _p('arxiki', 6, 8) + _p('rantevou', 0, 1)),
 ('[[Google και ChatGPT||Google and ChatGPT]]', _p('arxiki', 9) + _p('seo', 1, 0)),
 ('[[Παλιά ιστοσελίδα||Existing website]]', _p('arxiki', 10) + _p('ananeosi', 0, 1, 2))]
FAQ['erotiseis'] = [x for _, xs in OMAD for x in xs]
