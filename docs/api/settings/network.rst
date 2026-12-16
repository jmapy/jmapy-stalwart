Network
=======

The objects under Settings › Network in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`SystemSettings <../objects/system_settings>`
     - Configures core server settings including hostname and network services.
     - ``get``, ``set``
   * - :doc:`NetworkListener <../objects/network_listener>`
     - Defines a network listener for accepting incoming connections.
     - ``get``, ``set``, ``query``
   * - :doc:`Http <../objects/http>`
     - Configures HTTP server settings including rate limiting, CORS, and security headers.
     - ``get``, ``set``
   * - :doc:`HttpForm <../objects/http_form>`
     - Configures the contact form submission endpoint.
     - ``get``, ``set``
   * - :doc:`Jmap <../objects/jmap>`
     - Configures JMAP protocol limits for requests, uploads, and push notifications.
     - ``get``, ``set``
   * - :doc:`Imap <../objects/imap>`
     - Configures IMAP protocol settings including authentication, timeouts, and rate limits.
     - ``get``, ``set``
   * - :doc:`WebDav <../objects/web_dav>`
     - Configures WebDAV protocol settings including property limits and locking.
     - ``get``, ``set``
   * - :doc:`Exchange <../objects/exchange>`
     - Configures the Exchange protocols: Exchange Web Services (EWS), Exchange ActiveSync (EAS), MAPI over HTTP and Exchange Autodiscover.
     - ``get``, ``set``
   * - :doc:`Metadata <../objects/metadata>`
     - Configures object metadata: JMAP metadata, WebDAV dead properties and IMAP annotations.
     - ``get``, ``set``
   * - :doc:`Asn <../objects/asn>`
     - Configures ASN and geolocation data sources for IP address lookups.
     - ``get``, ``set``
   * - :doc:`DnsServer <../objects/dns_server>`
     - Defines a DNS server for automatic record management.
     - ``get``, ``set``, ``query``
   * - :doc:`DnsResolver <../objects/dns_resolver>`
     - Configures the DNS resolver used for domain lookups.
     - ``get``, ``set``

.. toctree::
   :hidden:

   ../objects/system_settings
   ../objects/network_listener
   ../objects/http
   ../objects/http_form
   ../objects/jmap
   ../objects/imap
   ../objects/web_dav
   ../objects/exchange
   ../objects/metadata
   ../objects/asn
   ../objects/dns_server
   ../objects/dns_resolver
