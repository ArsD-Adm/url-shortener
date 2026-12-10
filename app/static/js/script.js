
const form = document.getElementById("shorten-form");
const result = document.getElementById("result");

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const formData = new FormData(form);

    try {
        const response = await fetch("/shorten", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        result.textContent = "";

        if (!response.ok) {
            result.textContent = data.error;
            return;
        }

        const shortLink = document.createElement("a");
        shortLink.href = data.short_url;
        shortLink.textContent = data.short_url;
        shortLink.target = "_blank";
        shortLink.rel = "noopener noreferrer";

        const copyButton = document.createElement("button");
        copyButton.textContent = "Copy";

        copyButton.addEventListener("click", async function() {
            try {
                await navigator.clipboard.writeText(data.short_url);
                copyButton.textContent = "Copied!";
            } catch (error) {
                copyButton.textContent = "Copy failed";
            }
        });

        result.appendChild(shortLink);
        result.appendChild(document.createElement("br"));
        result.appendChild(copyButton);

    } catch (error) {
        result.textContent = "Something went wrong. Please try again.";
    }
});
