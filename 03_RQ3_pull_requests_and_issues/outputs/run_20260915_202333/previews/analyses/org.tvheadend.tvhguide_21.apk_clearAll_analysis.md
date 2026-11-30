<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `clearAll`

**Project:** `org.tvheadend.tvhguide_21.apk`  
**Class:** `org.tvheadend.tvhguide.TVHGuideApplication`  
**Specification:** `Collections_SynchronizedCollection`  
**Decision:** `FIX_SUPPORTED`  
**Review status:** `FIX_SUPPORTED`

## Interpretation

The evidence supports generating a code correction.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

Collections_SynchronizedCollection A synchronized collection was accessed in a thread-unsafe manner.

## Confirmed cause

C-001 and C-002 establish that `channels` and `subscriptions` are synchronized-list wrappers traversed by enhanced-for loops in `clearAll`; C-003 establishes no local synchronization encloses either traversal. C-004 defines the rule branch requiring the tracked wrapper monitor during iterator creation or subsequent iterator use, and C-005 documents that traversal of a synchronized wrapper must synchronize on the returned wrapper. The rendered finding message corroborates that a matching runtime rule branch occurred.

## Confirmed facts

- TVHGuideApplication initializes tags, channels, recordings, and subscriptions by directly assigning the results of Collections.synchronizedList(new ArrayList<...>()) to those fields.
- clearAll directly clears tags and recordings, traverses channels and subscriptions with enhanced-for statements, clears channels and subscriptions after those traversals, and adds a new ChannelTag to tags.
- clearAll contains no synchronized statement enclosing its enhanced-for traversal of channels or its enhanced-for traversal of subscriptions.
- The Collections_SynchronizedCollection property tracks a returned wrapper from one of four supported Collections.synchronized* factories and matches either iterator creation without holding that wrapper's monitor or later Iterator use without holding the wrapper monitor after synchronized iterator creation.
- The documented synchronized-wrapper traversal contract requires manual synchronization on the returned wrapper during Iterator traversal.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether either relevant synchronizedList factory completes and returns the exact runtime object traversed by clearAll.
- Whether the enhanced-for statements produce Iterator events that the monitor observes for the channels and subscriptions wrappers.
- Whether the current thread holds the exact channels or subscriptions wrapper monitor at iterator creation and throughout Iterator use.
- Whether any other thread accesses or mutates channels or subscriptions while clearAll traverses them.
- Whether the reported diagnostic is attributable to a complete runtime property match associated with clearAll, rather than an unresolved static approximation or another location.
- Whether the app.clearAll() occurrence in HTSService.onStartCommand semantically resolves to TVHGuideApplication.clearAll().

## Predicate assessment

### `A supported synchronized-wrapper factory completes and returns the wrapper traversed by clearAll for each relevant collection.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The field initializers directly assign supported synchronizedList call results to channels and subscriptions in source, but the monitor's sync event requires a factory call to complete normally and bind its returned runtime wrapper.

### `The current thread holds the exact returned wrapper object's monitor when each relevant iterator is created during clearAll traversal.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001, WEB-002. clearAll has no enclosing synchronized statement for either enhanced-for loop, but the supplied source does not establish whether an enclosing caller already holds the exact channels or subscriptions wrapper monitor at runtime.

### `The current thread holds the exact returned wrapper object's monitor immediately before every monitored Iterator operation during clearAll traversal.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001, WEB-002. The target method does not locally acquire either wrapper monitor around its loops, while runtime monitor ownership and the concrete iterator operations produced for the enhanced-for loops are not established.

### `A complete Collections_SynchronizedCollection monitor match occurs during execution associated with clearAll.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. A match requires the monitored factory-return, iterator receiver, Iterator receiver, event ordering, and Thread.holdsLock conditions. The supplied source does not establish those runtime facts.

### `Each Iterator traversal of a returned synchronized wrapper performed by clearAll is synchronized on that returned wrapper for the relevant traversal interval.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-002. The documented contract requires synchronization on the returned wrapper. The method itself has no enclosing synchronized block, but caller-held locking cannot be excluded from the supplied evidence.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Use the documented `Collections.synchronizedList` traversal discipline by synchronizing on the wrapper currently stored in each field for the entire enhanced-for traversal. Preserve collection representation, element-processing order, and data/API behavior.

- TVHGuideApplication initializes tags, channels, recordings, and subscriptions by directly assigning the results of Collections.synchronizedList(new ArrayList<...>()) to those fields.
- clearAll directly clears tags and recordings, traverses channels and subscriptions with enhanced-for statements, clears channels and subscriptions after those traversals, and adds a new ChannelTag to tags.
- clearAll contains no synchronized statement enclosing its enhanced-for traversal of channels or its enhanced-for traversal of subscriptions.
- The Collections_SynchronizedCollection property tracks a returned wrapper from one of four supported Collections.synchronized* factories and matches either iterator creation without holding that wrapper's monitor or later Iterator use without holding the wrapper monitor after synchronized iterator creation.
- The documented synchronized-wrapper traversal contract requires manual synchronization on the returned wrapper during Iterator traversal.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C-001, C-002, C-003, C-004, C-005

**Strategy:** Use the documented `Collections.synchronizedList` traversal discipline by synchronizing on the wrapper currently stored in each field for the entire enhanced-for traversal. Preserve collection representation, element-processing order, and data/API behavior.

## External sources

- [primary](https://raw.githubusercontent.com/runtimeverification/property-db/master/annotated-java-api/java/util/Collections_SynchronizedCollection.mop) — `Collections_SynchronizedCollection` is the name of a JavaMOP monitoring property, not a documented JDK API class. It monitors returns from four `Collections.synchronized*` factory methods, calls to `Collection+.iterator()`, calls to `Iterator.*(..)`, and monitor ownership through `Thread.holdsLock`. Its accepted sequences are `(sync asyncCreateIter) | (sync syncCreateIter accessIter)`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Collections.html) — The synchronized collection wrappers are thread-safe views backed by the specified collection. To guarantee serial access, access to the backing collection must be through the returned wrapper. During traversal via `Iterator`, `Spliterator`, or `Stream`, users must manually synchronize on the returned wrapper; failure to follow this advice can result in non-deterministic behavior. The wrappers are serializable if and only if their backing collections are serializable.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Iterator.html) — Iterator behavior is unspecified if the underlying collection is modified while iteration is in progress in any way other than through the iterator's own `remove` method, unless an overriding implementation specifies a concurrent-modification policy.
- [official](https://docs.oracle.com/javase/6/docs/api/java/util/Collections.html) — The Java SE 6 Collections documentation also documents the synchronized-wrapper APIs; this is the API-documentation version linked from the supplied property source.
