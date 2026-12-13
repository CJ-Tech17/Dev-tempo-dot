
/*
Match 3 by Ebele Unodinma
GitHub | ebele-4a-reason
*/

// Importing URL module
const url = require("url");

// Validating the URL
try {
    // Creating a URL object
    const website = new url.URL("https://example.com/page?name=John&age=25&skill=js");

    // Extracting the query string
    console.log(website.search);

    // Accessing individual query parameters
    const params = website.searchParams;

    // Displaying individual query parameters
    for (const [key, value] of params) {
        console.log(`${key} = ${value}`);
    }

    // Checking if specific parameters exist
    console.log("Does name exist?", params.has("name"));
    console.log("Does email exist?", params.has("email"));
    console.log("Does skill exist?", params.has("skill"));

} catch (error) {
    // Displaying an error message if the URL is invalid
    console.log("Invalid URL");
}
