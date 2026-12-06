/* ------------------------------------------------------------------
   The Morning Mist — site settings
   Edit this file to connect your forms. No other code changes needed.

   FORM ENDPOINTS
   Create a free form at a service such as Formspree (formspree.io),
   Basin (usebasin.com) or Getform (getform.io), then paste the form's
   URL below, e.g.  "https://formspree.io/f/abcdwxyz"
   You can use one endpoint for everything or a separate one per form.

   If an endpoint is left empty, the form opens the visitor's email app
   with the details filled in, addressed to the email below. That works
   on any host, but a real endpoint is much better for guests.
------------------------------------------------------------------- */
window.TMM_CONFIG = {
  email: "info@themorningmist.com",
  endpoints: {
    reservation: "https://formspree.io/f/mzegbgrk",   // "Reserve Now" form on the Cottages page
    contact: "https://formspree.io/f/mzegbgrk",       // "Request Information" form on the Contact page
    newsletter: "https://formspree.io/f/mzegbgrk"     // Newsletter sign-up (footer and Contact page)
  }
};
