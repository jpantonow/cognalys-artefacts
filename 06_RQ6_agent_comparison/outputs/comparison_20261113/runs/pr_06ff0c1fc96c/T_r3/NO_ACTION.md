# No action

MD5 is used only to turn a Radio Browser request key into a filename in the app's local cache. It is not used to authenticate data, verify integrity, or protect secrets. A collision could cause one cached response to be returned for another request, but the cache is temporary and requests can be refreshed. This use does not warrant a security change on its own.
