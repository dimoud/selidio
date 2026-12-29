"""Σελίδες: κλειδί -> διεύθυνση, τίτλος, περιγραφή, όνομα στο μενού. Μία πρόθεση αναζήτησης ανά σελίδα.
Κανόνες (28/12/2026): η τιμή γράφεται μόνο στην ενότητα «Τιμές» της αρχικής· κάθε πληροφορία μία φορά· κανένας χρόνος παράδοσης σε ημέρες."""
SEL = {
 'arxiki': {'sv': '[[Κατασκευή ιστοσελίδων||Web design]]',
  'el': ('', 'Κατασκευή ιστοσελίδων για επαγγελματίες | Selidio', 'Κατασκευή ιστοσελίδων και landing pages για επαγγελματίες και επιχειρήσεις, με λύσεις φιλοξενίας χωρίς κόστος. Online ραντεβού, εύκολη διαχείριση και SEO.', 'Αρχική'),
  'en': ('en/', 'Web design in Greece for small businesses | Selidio', 'Websites and landing pages for professionals and small businesses in Greece and the EU, with no-cost hosting options, online booking, easy updates and SEO.', 'Home')},
 'istoselides': {'sv': '[[Κατασκευή ιστοσελίδας για επιχειρήσεις||Business website design]]',
  'el': ('istoselides/', 'Κατασκευή ιστοσελίδας για επιχειρήσεις | Selidio', 'Κατασκευή ιστοσελίδας για επιχειρήσεις και επαγγελματίες: landing page ή πλήρης παρουσίαση, σχεδίαση από την αρχή, φόρμα επικοινωνίας, δήλωση στη Google.', 'Ιστοσελίδες'),
  'en': ('en/websites/', 'Business websites and landing pages | Selidio', 'A landing page or a full website for your business, designed from scratch, with a contact form and submission to Google and Bing.', 'Websites')},
 'rantevou': {'sv': '[[Online σύστημα ραντεβού||Online booking system]]',
  'el': ('online-rantevou/', 'Online σύστημα ραντεβού στην ιστοσελίδα σας | Selidio', 'Πρόγραμμα ραντεβού για κομμωτήρια, ιατρεία, κέντρα αισθητικής και γραφεία, μέσα στην ιστοσελίδα σας, με email, Google Calendar και χωρίς συνδρομή.', 'Online ραντεβού'),
  'en': ('en/online-booking/', 'Online booking on your own website | Selidio', 'Appointment booking for hair salons, medical practices and offices, on your own website, with email, Google Calendar and no subscription.', 'Online booking')},
 'seo': {'sv': '[[Ανάλυση και αναβάθμιση SEO||SEO analysis and upgrade]]',
  'el': ('seo-geo/', 'SEO και GEO: ανάλυση και αναβάθμιση ιστοσελίδας | Selidio', 'Ανάλυση και αναβάθμιση SEO για την ιστοσελίδα σας: αναζητήσεις, ανταγωνισμός, κείμενα και τεχνικές διορθώσεις για τη Google, το ChatGPT και το Gemini.', 'SEO και GEO'),
  'en': ('en/seo-geo/', 'SEO and GEO: website analysis and upgrade | Selidio', 'SEO analysis and upgrade for your website: searches, competitors, text and technical fixes for Google, ChatGPT and Gemini.', 'SEO and GEO')},
 'ananeosi': {'sv': '[[Ανακατασκευή ιστοσελίδας||Website redesign]]',
  'el': ('anakataskevi-istoselidas/', 'Ανακατασκευή ιστοσελίδας χωρίς να χαθεί η θέση στη Google | Selidio', 'Ανακατασκευή παλιάς ιστοσελίδας: νέα σχεδίαση για κινητό και υπολογιστή, στην ίδια διεύθυνση, με μεταφορά κειμένων και ανακατευθύνσεις για τη Google.', 'Ανακατασκευή'),
  'en': ('en/website-redesign/', 'Website redesign that keeps your place on Google | Selidio', 'A new design for an old website, at the same address, with your text moved over and redirects in place for Google.', 'Redesign')},
 'dikigoroi': {'pa': 'istoselides', 'src': 'epaggelma',
  'el': ('istoselides/dikigoroi/', 'Κατασκευή ιστοσελίδων για δικηγόρους | Selidio', 'Κατασκευή ιστοσελίδων για δικηγόρους και δικηγορικά γραφεία, με σελίδα για κάθε τομέα δικαίου, ραντεβού στο γραφείο ή με βιντεοκλήση και δεύτερη γλώσσα.', 'Δικηγόροι'),
  'v': {'H': 'Ιστοσελίδες για&nbsp;δικηγόρους', 'LD': 'Με το κύρος του γραφείου και κείμενα που καταλαβαίνει ο πελάτης.', 'ER': 'nakou', 'H2': 'Τι χρειάζεται ένα δικηγορικό γραφείο',
   'LI': [('Σελίδα για κάθε τομέα δικαίου', 'Όποιος ψάχνει για κληρονομικά βρίσκει τη σελίδα για τα κληρονομικά.'), ('Ραντεβού στο γραφείο ή με βιντεοκλήση', 'Ο πελάτης διαλέγει ώρα και γράφει δυο λόγια για την υπόθεση.'), ('Κείμενα με μέτρο', 'Χωρίς υποσχέσεις για το αποτέλεσμα μιας υπόθεσης.'), ('Δεύτερη γλώσσα', 'Για πελάτες από το εξωτερικό με ακίνητα ή κληρονομιές στην Ελλάδα.')]}},
 'kommotiria': {'pa': 'istoselides', 'src': 'epaggelma',
  'el': ('istoselides/kommotiria/', 'Κατασκευή ιστοσελίδας για κομμωτήρια | Selidio', 'Κατασκευή ιστοσελίδας για κομμωτήρια και κέντρα αισθητικής, με online ραντεβού ανά κομμωτή, φωτογραφίες από δουλειές και εύκολη διαχείριση.', 'Κομμωτήρια'),
  'v': {'H': 'Ιστοσελίδες για&nbsp;κομμωτήρια', 'LD': 'Οι δουλειές σας μπροστά και το ραντεβού ένα πάτημα μακριά.', 'ER': 'giannis', 'H2': 'Τι χρειάζεται ένα κομμωτήριο',
   'LI': [('Ραντεβού με τον κομμωτή που θέλει ο πελάτης', 'Ο καθένας έχει τις δικές του υπηρεσίες, ώρες και ρεπό.'), ('Χρόνος ανά υπηρεσία', 'Μια βαφή πιάνει περισσότερη ώρα από ένα κούρεμα και το ημερολόγιο το υπολογίζει.'), ('Φωτογραφίες από δουλειές', 'Τις ανεβάζετε μόνοι σας, όπως στα κοινωνικά δίκτυα.'), ('Ωράριο και χάρτης', 'Στην πρώτη οθόνη του κινητού.')]}},
 'michanikoi': {'pa': 'istoselides', 'src': 'epaggelma',
  'el': ('istoselides/michanikoi/', 'Κατασκευή ιστοσελίδας για μηχανικούς | Selidio', 'Κατασκευή ιστοσελίδας για μηχανικούς και τεχνικά γραφεία, με σελίδα για κάθε υπηρεσία, δικαιολογητικά, έργα με φωτογραφίες και φόρμα για προσφορά.', 'Μηχανικοί'),
  'v': {'H': 'Ιστοσελίδες για&nbsp;μηχανικούς', 'LD': 'Οι υπηρεσίες του γραφείου εξηγημένες απλά, με έργα που τις δείχνουν.', 'ER': 'liapis', 'H2': 'Τι χρειάζεται ένα τεχνικό γραφείο',
   'LI': [('Σελίδα για κάθε υπηρεσία', 'Οικοδομική άδεια, ταυτότητα κτιρίου, τακτοποίηση, το καθένα χωριστά.'), ('Δικαιολογητικά', 'Ο πελάτης βλέπει τι να ετοιμάσει πριν τηλεφωνήσει.'), ('Έργα με φωτογραφίες', 'Πριν, κατά τη διάρκεια και μετά.'), ('Φόρμα για προσφορά', 'Ζητά όσα χρειάζεστε για να κοστολογήσετε.')]}},
 'psychologoi': {'pa': 'istoselides', 'src': 'epaggelma',
  'el': ('istoselides/psychologoi/', 'Κατασκευή ιστοσελίδας για ψυχολόγους και coaches | Selidio', 'Κατασκευή ιστοσελίδας για ψυχολόγους, συμβούλους και coaches, με ήρεμη σχεδίαση, παρουσίαση της προσέγγισής σας και κράτηση για συνεδρίες.', 'Ψυχολόγοι και coaches'),
  'v': {'H': 'Ιστοσελίδες για&nbsp;ψυχολόγους και&nbsp;coaches', 'LD': 'Ήρεμη σχεδίαση, για να νιώσει άνετα όποιος κάνει το πρώτο βήμα.', 'ER': 'moundo', 'H2': 'Τι χρειάζεται η ιστοσελίδα σας',
   'LI': [('Πώς δουλεύετε', 'Η προσέγγισή σας με απλά λόγια, χωρίς ορολογία.'), ('Σελίδα για κάθε θέμα', 'Σχέσεις, άγχος, αυτοπεποίθηση, ό,τι αναλαμβάνετε.'), ('Συνεδρίες από κοντά ή online', 'Με κράτηση σε όσες ώρες έχετε διαθέσιμες.'), ('Διακριτική φόρμα', 'Ζητά μόνο τα απαραίτητα για να απαντήσετε.')]}},
 'aporrito': {'el': ('aporrito/', 'Απόρρητο και cookies | Selidio', 'Ποια στοιχεία συλλέγει η φόρμα επικοινωνίας του selidio.gr, πού φυλάσσονται, για πόσο και πώς ζητάτε τη διαγραφή τους.', 'Απόρρητο'),
  'en': ('en/privacy/', 'Privacy and cookies | Selidio', 'What the selidio.gr contact form collects, where it is kept, for how long, and how to ask for it to be deleted.', 'Privacy')},
 'x404': {'el': ('404.html', 'Η σελίδα δεν βρέθηκε | Selidio', 'Η σελίδα δεν βρέθηκε.', '404')},
}
FAQ = {
 'istoselides': [
  ('[[Ποιος γράφει τα κείμενα;||Who writes the text?]]', '[[Εμείς, από όσα μας πείτε για τη δουλειά σας. Τα διαβάζετε και τα διορθώνετε πριν ανέβουν.||We do, from what you tell us about your work. You read and correct it before it goes live.]]'),
  ('[[Κι αν δεν έχω φωτογραφίες;||What if I have no photos?]]', '[[Σχεδιάζουμε γραφικά και κίνηση που ταιριάζουν στο επάγγελμά σας. Οι φωτογραφίες μπαίνουν όποτε τις έχετε.||We design graphics and motion that suit your profession. Photos can be added whenever you have them.]]'),
  ('[[Μπορεί να μεγαλώσει αργότερα;||Can it grow later?]]', '[[Ναι. Ξεκινάτε με μία σελίδα και προσθέτετε υπηρεσίες, δεύτερη γλώσσα ή ραντεβού χωρίς να ξαναγίνει από την αρχή.||Yes. Start with one page and add services, a second language or booking without starting again.]]')],
 'ananeosi': [
  ('[[Θα μείνει κλειστή όσο δουλεύετε;||Will it be offline while you work?]]', '[[Όχι. Η παλιά μένει ανοιχτή ώσπου να εγκρίνετε τη νέα.||No. The old one stays online until you approve the new one.]]'),
  ('[[Θα χάσω τη θέση μου στη Google;||Will I lose my place on Google?]]', '[[Κάθε παλιά διεύθυνση οδηγεί στην αντίστοιχη νέα, ώστε η Google να βρει τις σελίδες σας. Μικρές αυξομειώσεις τις πρώτες εβδομάδες είναι συνηθισμένες.||Every old address leads to the matching new one, so Google can find your pages. Small ups and downs in the first weeks are common.]]'),
  ('[[Κι αν δεν έχω τους κωδικούς της παλιάς;||What if I do not have the old passwords?]]', '[[Χρειαζόμαστε πρόσβαση μόνο στο όνομα (.gr). Αν λείπει, σας λέμε τι να ζητήσετε από την εταιρεία όπου το έχετε κατοχυρώσει.||We only need access to the domain name. If that is missing, we tell you what to ask the company where it is registered.]]')],
 'dikigoroi': [
  ('Μπορεί ο πελάτης να στείλει έγγραφα;', 'Μπορεί να τα αναφέρει στο μήνυμα και να τα στείλει στο email σας. Η φόρμα δεν ζητά στοιχεία της υπόθεσης.'),
  ('Θα μπουν άρθρα;', 'Αν γράφετε, ναι. Κάθε άρθρο παίρνει δική του σελίδα. Με πίνακα διαχείρισης το ανεβάζετε μόνοι σας.'),
  ('Χωρούν και οι συνεργάτες του γραφείου;', 'Ναι, με βιογραφικό και τομέα για τον καθένα.')],
 'kommotiria': [
  ('Δέχομαι και τηλεφωνικά ραντεβού. Θα μπερδευτούν;', 'Όχι. Τα γράφετε στο ίδιο ημερολόγιο και η ώρα κλείνει και στη σελίδα.'),
  ('Μπορώ να εγκρίνω κάθε ραντεβού;', 'Ναι, ή να αφήσετε το σύστημα να επιβεβαιώνει μόνο του.'),
  ('Πού φαίνονται οι τιμές;', 'Σε τιμοκατάλογο, με τη διάρκεια δίπλα σε κάθε υπηρεσία.')],
 'michanikoi': [
  ('Έχω λίγες φωτογραφίες από έργα. Φτάνουν;', 'Ναι. Συμπληρώνουμε με τεχνικά σχέδια και κίνηση, όπως μια τομή ή μια κάτοψη που σχεδιάζεται μπροστά στον επισκέπτη.'),
  ('Θα γράψετε εσείς τα τεχνικά κείμενα;', 'Τα ετοιμάζουμε και τα ελέγχετε εσείς, ώστε κάθε όρος και διάταξη να είναι σωστά.'),
  ('Μπορεί να δουλεύει για μία περιοχή;', 'Ναι. Η περιοχή γράφεται στις σελίδες των υπηρεσιών, ώστε να τη διαβάζει και η Google.')],
 'psychologoi': [
  ('Πρέπει να μπει φωτογραφία μου;', 'Δεν είναι υποχρεωτικό. Βοηθά όμως όποιον διαλέγει σε ποιον θα μιλήσει.'),
  ('Ο πελάτης γράφει γιατί έρχεται;', 'Μόνο αν το θέλετε. Για προσωπικά θέματα προτείνουμε η φόρμα να ζητά όνομα και τρόπο επικοινωνίας, τίποτα άλλο.'),
  ('Γίνεται και στα αγγλικά;', 'Ναι, για όσους κάνουν συνεδρίες online από το εξωτερικό.')],
 'arxiki': [
  ('[[Τι ανεβάζει την τιμή;||What makes the price go up?]]', '[[Οι περισσότερες σελίδες, μια δεύτερη γλώσσα, οι ειδικές κινήσεις και τα γραφικά. Τα συμφωνούμε όλα πριν ξεκινήσουμε.||More pages, a second language, custom motion and graphics. We agree on all of it before we start.]]'),
  ('[[Τι πληρώνω κάθε χρόνο;||What do I pay every year?]]', '[[Συνήθως μόνο την ανανέωση του ονόματος (.gr). Οι σελίδες που φτιάχνουμε είναι ελαφριές και μπαίνουν σε υπηρεσίες που δεν χρεώνουν τη φιλοξενία.||Usually only the renewal of your domain name. The sites we build are light and run on services that do not charge for hosting.]]'),
  ('[[Χρησιμοποιείτε WordPress;||Do you use WordPress?]]', '[[Όχι. Γράφουμε κάθε ιστοσελίδα από την αρχή, οπότε δεν υπάρχουν πρόσθετα που σταματούν να δουλεύουν ή θέλουν ενημέρωση.||No. We write every website from scratch, so there are no plugins to break or update.]]'),
  ('[[Τι χρειάζεστε από εμένα;||What do you need from me?]]', '[[Λίγα λόγια για τη δουλειά σας, το λογότυπο και φωτογραφίες, αν υπάρχουν. Με αυτά ετοιμάζουμε το πρώτο σχέδιο.||A few words about your work, your logo and photos if you have them. That is enough for a first design.]]')],
 'rantevou': [
  ('[[Υπάρχει μηνιαία συνδρομή;||Is there a monthly subscription?]]', '[[Όχι. Το σύστημα στήνεται στον δικό σας λογαριασμό Google και μένει δικό σας.||No. The system is set up in your own Google account and stays yours.]]'),
  ('[[Γίνεται για περισσότερους από έναν εργαζόμενους;||Does it work for more than one member of staff?]]', '[[Ναι, με ξεχωριστές υπηρεσίες, ώρες και ρεπό για τον καθένα.||Yes, with separate services, hours and days off for each person.]]'),
  ('[[Μπαίνει στην ιστοσελίδα που έχω ήδη;||Can it be added to my existing website?]]', '[[Στις περισσότερες περιπτώσεις ναι. Στείλτε μας τη διεύθυνση για να τη δούμε.||In most cases, yes. Send us the address and we will take a look.]]')],
 'seo': [
  ('[[Τι είναι το GEO;||What is GEO?]]', '[[Η προσαρμογή της ιστοσελίδας ώστε να τη διαβάζουν σωστά και να την αναφέρουν το ChatGPT, το Gemini και το Perplexity όταν τους ζητούν πρόταση.||Shaping your website so that ChatGPT, Gemini and Perplexity read it correctly and mention it when someone asks for a suggestion.]]'),
  ('[[Θα βγω πρώτος στη Google;||Will I rank first on Google?]]', '[[Κανείς δεν μπορεί να το υποσχεθεί. Μετράμε τη θέση σας πριν και μετά, ώστε να βλέπετε τι άλλαξε.||Nobody can promise that. We measure your position before and after, so you can see what changed.]]'),
  ('[[Πότε είναι η σωστή στιγμή;||When is the right time?]]', '[[Για νέα ιστοσελίδα, περίπου έναν μήνα μετά τη δημοσίευση, όταν υπάρχουν οι πρώτες μετρήσεις. Για παλιότερη, οποτεδήποτε.||For a new website, about a month after launch, once there are figures to work with. For an older one, at any time.]]')],
}
EPAG = ('dikigoroi', 'kommotiria', 'michanikoi', 'psychologoi')
