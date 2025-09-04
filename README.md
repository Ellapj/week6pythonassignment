Assignment Summary – Ubuntu Image Fetcher Enhancements

This program improves the original Ubuntu Image Fetcher by addressing the four challenge questions:

Handle Multiple URLs

The program now accepts multiple URLs (comma-separated).

It loops through each URL and downloads the images one by one.

Precautions for Downloading from Unknown Sources

It checks the Content-Type header to ensure the file is an image (image/jpeg, image/png, etc.).

It checks the Content-Length header and skips files larger than 10MB.

Filenames are sanitized and adjusted to avoid overwriting.

Prevent Duplicate Downloads

A SHA-256 hash is generated for each file’s content.

If an identical file has already been downloaded, the program skips it.

Important HTTP Headers

Content-Type: Ensures only images are saved.

Content-Length: Prevents downloading overly large files.

ETag/Last-Modified (optional): Could help track updates for future versions.

Ubuntu Principles Reflected

Community → The program prevents duplicates and organizes downloads cleanly, respecting shared storage.

Mindfulness → Safety checks ensure users don’t unknowingly download harmful or overly large files.

Respect → The code includes clear comments and user-friendly messages.

✨ With these features, the program is robust, safe, and user-friendly, while staying faithful to Ubuntu’s principles of community and respect.
