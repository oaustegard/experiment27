+++
id = "sill-agent--python-ssl-one-thread-per-sslsocket-no"
kind = "gotcha"
title = "Python `ssl`: one thread per `SSLSocket`, and no verify callback"
source = "2026:sill-agent"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1394"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Python `ssl`: one thread per `SSLSocket`, and no verify callback.** OpenSSL does not support
  reading and writing one connection from two threads at once; a blocking reader thread plus
  writers elsewhere failed about one run in thirty with an `EBADF` and a lost message. Own the
  socket with one I/O thread (non-blocking, `select`, a socketpair to wake it, `pending()` after
  each recv) or hold one lock over both recv and send. For a test server that must accept a
  self-signed client key it then pins, load that certificate as the CA with
  `verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN`; a client pins by `CERT_NONE` plus
  `getpeercert(binary_form=True)` checked before the first send. (`sill-agent/RESULTS.md` F5)
