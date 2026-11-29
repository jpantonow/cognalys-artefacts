# No action

MD5 is used only to turn API request keys into filenames in the app's private, temporary cache. It does not protect credentials or verify downloaded content. The cache can be repopulated from the API and entries expire after 48 hours.

Although MD5 is unsuitable where collision resistance is a security requirement, this use does not establish such a requirement. Changing the filename hash would invalidate existing cache entries without addressing a demonstrated security problem, so there is nothing to report to maintainers.
