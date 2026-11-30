<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Fix baosFromBase64

**Repository:** `BombusMod/BombusMod`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `3451a9747f93` |
| Solution revision | `363d02d08d` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `no` |
| Auto-apply allowed | `yes` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `494119bf7a6e76fe1b0ece763896f2c75580d294` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 3451a9747f93
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## What does this implement/fix?

| Property | Value |
|---|---|
| Method | `baosFromBase64` |
| Class | `util.Strconv` |
| File | `src/main/java/util/Strconv.java` |
| Specification | `Closeable_MeaninglessClose` |
| Analysis tool | `ares` |

## Summary

Remove the unnecessary close and its now-unnecessary exception handling. The decoding loop, writes, return type, and returned instance remain unchanged.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)
- [ ] Confirmed by a project maintainer

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving static analysis of Android apps.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

<details>
<summary>Original method</summary>

````java
    private static ByteArrayOutputStream baosFromBase64(String s) {
        int padding=0;
        int ibuf=1;
        ByteArrayOutputStream baos=new ByteArrayOutputStream(2048);
        for (int i=0; i<s.length(); i++) {
            int nextChar = s.charAt(i);
            //if( nextChar == -1 )
            //    throw new EndOfXMLException();
            int base64=-1;
            if (nextChar>'A'-1 && nextChar<'Z'+1) base64=nextChar-'A';
            else if (nextChar>'a'-1 && nextChar<'z'+1) base64=nextChar+26-'a';
            else if (nextChar>'0'-1 && nextChar<'9'+1) base64=nextChar+52-'0';
            else if (nextChar=='+') base64=62;
            else if (nextChar=='/') base64=63;
            else if (nextChar=='=') {base64=0; padding++;} else if (nextChar=='<') break;
            if (base64>=0) ibuf=(ibuf<<6)+base64;
            if (ibuf>=0x01000000){
                baos.write((ibuf>>16) &0xff);                   //00xx0000 0,1,2 =
                if (padding<2) baos.write((ibuf>>8) &0xff);     //0000xx00 0,1 =
                if (padding==0) baos.write(ibuf &0xff);         //000000xx 0 =
                //len+=3;
                ibuf=1;
            }
        }
        try { baos.close(); } catch (Exception e) {}
        //System.out.println(ibuf);
        //System.out.println(baos.size());
        return baos;
    }
````

</details>

### Corrected method

````java
private static ByteArrayOutputStream baosFromBase64(String s) {
    int padding=0;
    int ibuf=1;
    ByteArrayOutputStream baos=new ByteArrayOutputStream(2048);
    for (int i=0; i<s.length(); i++) {
        int nextChar = s.charAt(i);
        //if( nextChar == -1 )
        //    throw new EndOfXMLException();
        int base64=-1;
        if (nextChar>'A'-1 && nextChar<'Z'+1) base64=nextChar-'A';
        else if (nextChar>'a'-1 && nextChar<'z'+1) base64=nextChar+26-'a';
        else if (nextChar>'0'-1 && nextChar<'9'+1) base64=nextChar+52-'0';
        else if (nextChar=='+') base64=62;
        else if (nextChar=='/') base64=63;
        else if (nextChar=='=') {base64=0; padding++;} else if (nextChar=='<') break;
        if (base64>=0) ibuf=(ibuf<<6)+base64;
        if (ibuf>=0x01000000){
            baos.write((ibuf>>16) &0xff);                   //00xx0000 0,1,2 =
            if (padding<2) baos.write((ibuf>>8) &0xff);     //0000xx00 0,1 =
            if (padding==0) baos.write(ibuf &0xff);         //000000xx 0 =
            //len+=3;
            ibuf=1;
        }
    }
    //System.out.println(ibuf);
    //System.out.println(baos.size());
    return baos;
}
````

### Unified diff

````diff
diff --git a/src/main/java/util/Strconv.java b/src/main/java/util/Strconv.java
index d010a1c..819c099 100644
--- a/src/main/java/util/Strconv.java
+++ b/src/main/java/util/Strconv.java
@@ -163,7 +163,6 @@ public class Strconv {
                 ibuf=1;
             }
         }
-        try { baos.close(); } catch (Exception e) {}
         //System.out.println(ibuf);
         //System.out.println(baos.size());
         return baos;
````
