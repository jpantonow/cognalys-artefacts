<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `scrub`

**Project:** `io.heckel.ntfy_32.apk`  
**Class:** `io.heckel.ntfy.util.Log`  
**Specification:** `Collections_SynchronizedMap`  
**Decision:** `FIX_SUPPORTED`  
**Review status:** `FIX_SUPPORTED`

## Interpretation

The evidence supports generating a code correction.

## Reported finding

Collections_SynchronizedMap A collection view of a synchronized map was accessed in a thread-unsafe manner.

## Confirmed cause

Log.scrub traverses entries of scrubTerms, which is directly the map wrapper returned by Collections.synchronizedMap, without holding that returned wrapper's monitor for the complete traversal. The supplied direct call paths also do not acquire that monitor. This violates the documented Collections.synchronizedMap traversal requirement.

## Confirmed facts

- The reported location is io.heckel.ntfy.util.Log.scrub.
- app/src/main/java/io/heckel/ntfy/util/Log.kt line 22 directly initializes scrubTerms with Collections.synchronizedMap(mutableMapOf<String, ReplaceTerm>()).
- The scrub method traverses scrubTerms at supplied line 96 using "scrubTerms.forEach { (scrubTerm, replaceTerm) ->".
- The traversal is not enclosed by synchronization on scrubTerms in the supplied scrub method.
- The supplied direct scrub call paths invoke scrub without acquiring scrubTerms' monitor: getFormatted invokes it for settings at line 40, and scrubEntries invokes it for LogEntry.message and LogEntry.exception at lines 88-89.
- The supplied surrounding context mutates the same scrubTerms wrapper through "scrubTerms[term] = ReplaceTerm(...)" at line 77.
- The return of scrub is assigned to formatted settings, log-entry messages, and log-entry exceptions according to the supplied value_usage_graph edges.
- The input provides a detector finding but no concrete runtime exception, stack trace, observed concurrent mutation, or runtime monitor-state record.
- No dependency artifact, version, or build declaration is implicated by this finding.

## Unsupported hypotheses

- The supplied finding proves that a concurrent mutation or data race has occurred at runtime.
- The supplied finding proves nondeterministic output, a ConcurrentModificationException, or any other concrete runtime failure.
- Replacing scrubTerms with ConcurrentHashMap is required.
- Changing the scrub replacement order, replacement strings, nullable-input behavior, log formatting, database schema, backup serialization, or network behavior is required.
- The finding is attributable to an external dependency rather than application source in app/src/main/java/io/heckel/ntfy/util/Log.kt.

## Missing evidence

- Runtime contention evidence would be needed to characterize observed impact, but it is not needed to repair the confirmed synchronized-map traversal contract violation.
- No repository test source is supplied for Log, so the exact test-file location for regression coverage is not established.

## Predicate assessment

### `synchronizedMap` — confirmed

Repository evidence for app/src/main/java/io/heckel/ntfy/util/Log.kt line 22 states: "private val scrubTerms = Collections.synchronizedMap(mutableMapOf<String, ReplaceTerm>())". Thus scrubTerms directly holds the map wrapper returned by Collections.synchronizedMap.

### `collectionView` — confirmed

The supplied scrub method at lines 94-99 contains: "scrubTerms.forEach { (scrubTerm, replaceTerm) ->". The one-parameter destructuring lambda receives a map entry, so this is an entry traversal of scrubTerms rather than the two-argument Java Map.forEach(BiConsumer) overload.

### `iteratorTraversal` — violated

The direct synchronized-map wrapper is created at Log.kt line 22 and its entries are traversed at lines 94-99 by "scrubTerms.forEach { (scrubTerm, replaceTerm) -> ... }". Neither scrub nor its supplied direct callers acquire scrubTerms' monitor: getFormatted calls scrub at line 40, scrubEntries calls scrub at lines 88-89, and the shown bodies contain no synchronization on scrubTerms. The same wrapper is mutated through "scrubTerms[term] = ReplaceTerm(...)" at line 77. Oracle's synchronizedMap documentation requires holding the returned map's monitor for traversal of its views.

### `spliteratorOrStreamTraversal` — unknown

No supplied source snippet invokes spliterator(), stream(), or parallelStream() on scrubTerms.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** 

- The affected state is an in-memory field: "private val scrubTerms = Collections.synchronizedMap(mutableMapOf<String, ReplaceTerm>())".
- The repair concerns synchronization during traversal only; it does not alter a persisted identifier, backup format, protocol field, password representation, public API, or cache key.
- The value_usage_graph shows scrub output assigned to formatted settings, log-entry message, and log-entry exception values, but the proposed synchronization strategy does not change those values or their representation.

## Forward compatibility

**Status:** `preserved`

The wrapper object is explicitly retained in the field declaration: "private val scrubTerms = Collections.synchronizedMap(...)". The official API contract identifies that returned wrapper as the required lock object. The proposed strategy does not pin a JDK, Android release, collection implementation, or replacement map type; it preserves the existing wrapper, insertion behavior at line 77, replacement sequence, and scrub return values.

**Strategy:** Preserve Collections.synchronizedMap and synchronize on its returned wrapper, scrubTerms, for the entire existing entry traversal in Log.scrub. This uses the stable documented contract, coordinates with existing wrapper-mediated writes, and leaves map selection, replacement ordering, output representation, and all downstream consumers unchanged.

## External sources

- [Collections (Java SE 25 & JDK 25) — Collections.synchronizedMap(Map)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Collections.html#synchronizedMap(java.util.Map)) — The map returned by Collections.synchronizedMap must be used as the synchronization object while traversing any of its collection views; the documentation's example synchronizes on the returned map, not on a view.
- [Kotlin Standard Library API — Map.forEach](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/for-each.html) — The Kotlin Map.forEach operation performs its action for each entry of a map. In the supplied source, the one-argument destructuring lambda is an entry traversal rather than Java Map.forEach(BiConsumer), which takes separate key and value arguments.
