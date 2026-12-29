"""Κείμενα υποσελίδων: κλειδί -> [(τίτλος, [παράγραφοι]), ...]. Μορφή [[ελληνικά||English]] όπου η σελίδα είναι δίγλωσση.
Τίτλος = ονοματική φράση. Κείμενο = τι περιλαμβάνει και πώς γίνεται, σε ονοματικές φράσεις, χωρίς ύφος φυλλαδίου (29/12/2026).
Ό,τι λέει ήδη η λίστα της σελίδας δεν ξαναγράφεται εδώ. Καμία υπόσχεση θέσης, κανένας αριθμός χωρίς πηγή."""
KEIM = {
 'landing': [
  ('[[Χρήση||When it is used]]', ['[[Διαφημίσεις στη Google, στο Facebook και στο Instagram, εκδηλώσεις, σεμινάρια, νέα προϊόντα, εποχικές προσφορές.||Ads on Google, Facebook and Instagram, events, seminars, new products, seasonal offers.]]', '[[Ο σύνδεσμος της διαφήμισης ανοίγει κατευθείαν τη σελίδα της υπηρεσίας και όχι την αρχική.||The link in the ad opens the page for that service, not your home page.]]']),
  ('[[Δομή της σελίδας||Page structure]]', ['[[Πρώτη οθόνη: τίτλος με την υπηρεσία, εικόνα, τηλέφωνο και κουμπί για τη φόρμα.||First screen: a headline with the service, an image, the phone number and a button to the form.]]', '[[Στη συνέχεια: περιγραφή, δείγματα δουλειάς, συχνές ερωτήσεις και φόρμα μόνο με τα απαραίτητα πεδία.||Below it: a description, samples of work, common questions and a form with only the fields you need.]]']),
  ('[[Μέτρηση||Measurement]]', ['[[Καταγραφή κλήσεων, μηνυμάτων και πατημάτων στο Google Analytics, μετά από αποδοχή των cookies.||Calls, messages and clicks recorded in Google Analytics, once the visitor accepts cookies.]]', '[[Δυνατότητα σύνδεσης με Google Ads και Meta.||Can be connected to Google Ads and Meta.]]'])],
 'ananeosi': [
  ('[[Ενδείξεις παλιάς ιστοσελίδας||Signs of an outdated website]]', ['[[Μικρά γράμματα στο κινητό, αργό άνοιγμα, ένδειξη «Μη ασφαλής» στον περιηγητή, παλιά στοιχεία επικοινωνίας, φόρμα που δεν στέλνει μηνύματα.||Tiny text on phones, slow loading, a “Not secure” label in the browser, old contact details, a form that does not send.]]', '[[Επίσης, όταν δεν υπάρχει πια πρόσβαση για αλλαγές.||Also when nobody has access to make changes any more.]]']),
  ('[[Μεταφορά||Moving the website]]', ['[[Καταγραφή όλων των παλιών διευθύνσεων και μόνιμη ανακατεύθυνση της καθεμίας στην αντίστοιχη νέα σελίδα.||We list every old address and redirect each one permanently to the matching new page.]]', '[[Το email δεν επηρεάζεται. Αλλάζει μόνο η εγγραφή DNS της ιστοσελίδας.||Email is not affected. Only the DNS record for the website changes.]]']),
  ('[[Έλεγχος πριν από την παράδοση||Checks before delivery]]', ['[[Όλες οι σελίδες σε κινητό, tablet και υπολογιστή, δοκιμαστική αποστολή από κάθε φόρμα και έλεγχος κάθε ανακατεύθυνσης.||Every page on phone, tablet and computer, a test submission from each form and a check of every redirect.]]'])],
 'rantevou': [
  ('[[Εγκατάσταση||Setup]]', ['[[Χρειάζονται ένας λογαριασμός Google, οι υπηρεσίες με τη διάρκειά τους και το ωράριό σας.||We need a Google account, your services with their length, and your opening hours.]]', '[[Πριν από τη δημοσίευση γίνονται δοκιμαστικές κρατήσεις, αλλαγές και ακυρώσεις.||Before launch we run test bookings, changes and cancellations.]]']),
  ('[[Επαγγέλματα||Businesses]]', ['[[Κομμωτήρια, κέντρα αισθητικής, ιατρεία, ψυχολόγοι, δικηγόροι, γυμναστές, συνεργεία.||Hair salons, beauty clinics, medical practices, psychologists, lawyers, trainers, garages.]]', '[[Παράδειγμα σε κομμωτήριο: βαφή 90 λεπτά, κούρεμα 30 λεπτά. Στο ημερολόγιο δεσμεύεται ο αντίστοιχος χρόνος.||Example for a hair salon: colour 90 minutes, haircut 30 minutes. The calendar blocks the matching time.]]']),
  ('[[Δεδομένα και κόστος||Data and cost]]', ['[[Τα ραντεβού αποθηκεύονται στον δικό σας λογαριασμό Google, σε ημερολόγιο και υπολογιστικό φύλλο. Δεν υπάρχει μηνιαία συνδρομή ή προμήθεια ανά κράτηση.||Bookings are stored in your own Google account, in a calendar and a spreadsheet. There is no monthly subscription and no commission per booking.]]', '[[Από τον πελάτη ζητούνται όνομα, τηλέφωνο και email.||Clients are asked for a name, phone number and email.]]'])],
 'seo': [
  ('[[Τι είναι το SEO||What SEO is]]', ['[[Βελτίωση της ιστοσελίδας για τα αποτελέσματα της Google: κείμενα, δομή σελίδων, ταχύτητα και κώδικας.||Improving a website for Google results: text, page structure, speed and code.]]', '[[Βάση είναι οι λέξεις που γράφουν οι πελάτες. Παράδειγμα: «χαρτιά για πώληση σπιτιού» και όχι μόνο «Ηλεκτρονική Ταυτότητα Κτιρίου».||It is based on the words clients type. Example: “documents for selling a house”, not only “Electronic Building Identity”.]]']),
  ('[[Τι είναι το GEO||What GEO is]]', ['[[Η αντίστοιχη δουλειά για τις απαντήσεις του ChatGPT, του Gemini και του Perplexity.||The same kind of work for the answers of ChatGPT, Gemini and Perplexity.]]', '[[Περιλαμβάνει σαφείς απαντήσεις στην αρχή κάθε σελίδας, κείμενο μέσα στο HTML, πρόσβαση για τα ρομπότ τους και ίδια στοιχεία επιχείρησης σε όλους τους καταλόγους.||It covers clear answers at the top of each page, text inside the HTML, access for their crawlers and the same business details in every directory.]]']),
  ('[[Παραδοτέα||What you receive]]', ['[[Κατάλογος αναζητήσεων με μηνιαίο όγκο όπου υπάρχει μέτρηση, σύγκριση με ανταγωνιστές και ενέργειες κατά προτεραιότητα.||A list of searches with monthly volume where available, a comparison with competitors and actions in order of priority.]]', '[[Εφαρμογή όσων εγκρίνετε και νέα μέτρηση με τον ίδιο τρόπο. Η θέση στα αποτελέσματα ορίζεται από τη Google και δεν είναι εγγυημένη.||We apply the actions you approve and measure again in the same way. Google decides the position in results and it cannot be guaranteed.]]']),
  ('[[Τοπικές αναζητήσεις||Local searches]]', ['[[Αναζητήσεις όπως «ηλεκτρολόγος Παγκράτι», όπου η Google δείχνει και χάρτη.||Searches such as “electrician Pagrati”, where Google also shows a map.]]', '[[Έλεγχος του Προφίλ Επιχείρησης και των στοιχείων επικοινωνίας, ώστε να είναι ίδια σε προφίλ, ιστοσελίδα και καταλόγους.||We check your Business Profile and contact details, so they match across the profile, the website and directories.]]']),
  ('[[Τεχνικός έλεγχος||Technical check]]', ['[[Ταχύτητα σε κινητό, τίτλοι και περιγραφές, σπασμένοι σύνδεσμοι, διπλές σελίδες, sitemap, robots.txt και δομημένα δεδομένα. Κάθε εύρημα με τη διόρθωσή του.||Speed on phones, titles and descriptions, broken links, duplicate pages, sitemap, robots.txt and structured data. Each finding comes with its fix.]]']),
  ('[[Χρόνος αποτελεσμάτων||How long it takes]]', ['[[Τεχνικές διορθώσεις: λίγες εβδομάδες. Νέες σελίδες για αναζητήσεις με ανταγωνισμό: μήνες.||Technical fixes: a few weeks. New pages for competitive searches: months.]]', '[[Σύγκριση με μετρήσεις πριν και μετά.||Compared with measurements before and after.]]'])],
 'dikigoroi': [
  ('Σελίδες ανά θέμα', ['Διαδικασία, βήματα και απαραίτητα έγγραφα σε κάθε σελίδα.', 'Παραδείγματα: διατροφή παιδιού, αποποίηση κληρονομιάς, απόλυση χωρίς αποζημίωση.']),
  ('Βιογραφικό', ['Φωτογραφία, σπουδές, δικηγορικός σύλλογος, εμπειρία και διεύθυνση γραφείου.']),
  ('Σύνταξη κειμένων', ['Κείμενα σε απλή γλώσσα, με διόρθωση και έγκριση από εσάς πριν από τη δημοσίευση. Χωρίς στοιχεία πελατών.'])],
 'michanikoi': [
  ('Σελίδες υπηρεσιών', ['Διαδικασία, δικαιολογητικά και χρόνος σε κάθε σελίδα.', 'Παραδείγματα αναζητήσεων: «ηλεκτρονική ταυτότητα κτιρίου κόστος», «τακτοποίηση ημιυπαίθριου».']),
  ('Παρουσίαση έργων', ['Περιοχή, είδος εργασίας, επιφάνεια και φωτογραφίες.', 'Όπου δεν υπάρχουν φωτογραφίες, σχέδια με τομές, κατόψεις και διαγράμματα.']),
  ('Τεχνικά κείμενα', ['Όροι του κλάδου, με σύντομη εξήγηση για τον ιδιώτη και παραπομπή στη διάταξη όπου χρειάζεται.'])],
 'kommotiria': [
  ('Πρώτη οθόνη', ['Ραντεβού, τηλέφωνο, ωράριο και χάρτης.', 'Στη συνέχεια: φωτογραφίες από δουλειές και τιμοκατάλογος.']),
  ('Χρόνος εργασίας και αναμονής', ['Υπολογισμός και των δύο στο ημερολόγιο. Παράδειγμα: στην αναμονή μιας βαφής χωρά ένα κούρεμα.']),
  ('Instagram και ιστοσελίδα', ['Instagram: φωτογραφίες και νέα.', 'Ιστοσελίδα: τιμές, ωράριο, κρατήσεις και αναζητήσεις στη Google, όπως «κομμωτήριο στην Πολίχνη».'])],
 'iatreia': [
  ('Πληροφορίες για τον ασθενή', ['Κόστος επίσκεψης, ασφαλιστικοί φορείς, νηστεία πριν από εξέταση και έγγραφα που χρειάζονται.']),
  ('Γραμματεία', ['Πρόγραμμα ημέρας στον πίνακα διαχείρισης, με τα online και τα τηλεφωνικά ραντεβού στο ίδιο σημείο.']),
  ('Προσωπικά δεδομένα', ['Χωρίς ερωτήσεις για συμπτώματα ή ιστορικό. Ο τόπος και ο χρόνος αποθήκευσης αναγράφονται στη σελίδα απορρήτου.'])],
 'psychologoi': [
  ('Παρουσίαση', ['Φωτογραφία, σπουδές, άδεια άσκησης όπου απαιτείται και τρόπος δουλειάς.', 'Διάρκεια και κόστος συνεδρίας.']),
  ('Κείμενα για κάθε θέμα', ['Περιγραφή του θέματος και του τρόπου που γίνεται η συνεδρία, χωρίς διαγνώσεις και χωρίς υποσχέσεις.']),
  ('Κράτηση συνεδρίας', ['Επιλογή ημέρας και ώρας. Στις online συνεδρίες, ο σύνδεσμος της βιντεοκλήσης στέλνεται με το email επιβεβαίωσης.'])],
 'symvouloi': [
  ('Σελίδες υπηρεσιών', ['Υπόχρεοι, νομοθεσία, διαδικασία και παραδοτέα.', 'Παραδείγματα: τεχνικός ασφαλείας, φορολογικός έλεγχος, επιδοτήσεις, πιστοποιήσεις.']),
  ('Σελίδες κλάδων', ['Απαιτήσεις και υπηρεσίες ανά κλάδο. Παράδειγμα: άλλες για εστιατόριο, άλλες για βιομηχανία.'])],
 'sxoleia': [
  ('Πρώτη οθόνη', ['Τελευταίες ανακοινώσεις και τηλέφωνο, στο κινητό και στον υπολογιστή.']),
  ('Διαχείριση από το προσωπικό', ['Ανάρτηση κειμένου και φωτογραφιών από τους εκπαιδευτικούς.', 'Δικαιώματα ανά χρήστη και, αν το επιλέξει η διεύθυνση, έγκριση πριν από τη δημοσίευση.'])],
 'etaireia': [
  ('[[Στάδια συνεργασίας||How we work]]', ['[[Συζήτηση στο τηλέφωνο, συμφωνία για περιεχόμενο και κόστος, σχέδιο σε πραγματική διεύθυνση, διορθώσεις, δημοσίευση.||A phone call, agreement on content and cost, a design at a real address, corrections, launch.]]', '[[Μετά τη δημοσίευση: δήλωση σε Google και Bing και δοκιμαστική αποστολή από τις φόρμες.||After launch: submission to Google and Bing and a test message from each form.]]']),
  ('[[Σχεδίαση||Design]]', ['[[Γράμματα, χρώματα και κίνηση ξεχωριστά για κάθε πελάτη, με βάση το λογότυπο και το επάγγελμά του.||Type, colours and motion chosen for each client, based on their logo and line of work.]]'])],
}
