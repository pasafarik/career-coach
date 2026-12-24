/* Database of companies and positions (plain JavaScript). Written by the coach and the user's app; rules: skill career, job-app.md.
   Text without straight quotes and backslashes, on one line. Every record ends with a comma. Dates are YYYY-MM-DD.
   Criterion: { "name": "commute", "weight": 3, "what_is_good": "up to 40 minutes" },        weight 1 to 3
   Company:   { "id": "", "name": "", "registration_no": "", "web": "", "industry": "", "location": "", "what_they_do": "",
                "source": "", "date": "" },
   Position:  { "id": "", "company": "", "name": "", "role": "", "link": "", "job_ad": "", "source": "", "found": "", "place": "", "pay": "",
                "what_they_do": "", "ai_helps": "", "ai_takes_over": "", "label": "unsure", "why": "", "status": "new",
                "deadline": "", "applied_on": "", "next_step": "", "scores": {}, "from_interview": "" },
   label:      want, practice, unsure, no
   status:     new, preparing, applied, interview, offer, accepted, rejected (the company said no), withdrew (the user said no),
               no_reply (silence even after a reminder), taken_down (the ad disappeared). A status never goes back.
   role:       which of the user's roles (my/market/roles.md) · job_ad: path to the saved text · deadline: apply by
   applied_on: date the application was sent, otherwise empty
   scores:     { "commute": { "score": 3, "why": "35 minutes by train; interview 2027-03-12" } }  score 0 to 3, in why a fact, source
               and date; what isn't known is missing (= a question for the interview)
   An estimate (what they probably do) starts with the word estimate in the user's language; after an interview it is replaced by what they learned first-hand. */
const JOBS = {
  "criteria": [
    /*NEW-CRITERION*/
  ],
  "companies": [
    /*NEW-COMPANY*/
  ],
  "positions": [
    /*NEW-POSITION*/
  ]
};
