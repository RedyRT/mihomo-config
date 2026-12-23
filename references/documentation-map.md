# Official documentation coverage and field lookup

Inventory: **79 configuration pages** from MetaCubeX/Meta-Docs commit `ae1be0ea31418552f79529cd54d3f7333b3cf7bf`, checked 2026-12-23: 78 English pages plus the untranslated SUB-RULE page used by the English site fallback. This is a technical navigation index, not a verbatim copy or a declaration that all examples are compatible with every build. The linked local guides explain semantics, safe use and stable-version differences.

The wiki includes China-specific sample data and rolling/development options. Field names below are lookup vocabulary, **not recommended settings**. Use official v1.19.35 source when the wiki and stable core disagree; see [sources](sources.md) and [migration](migration.md).

## Page coverage

| Official page | Local explanation |
|---|---|
| [dns/diagram](https://wiki.metacubex.one/en/config/dns/diagram/) — Resolution Flow | [dns-routing.md](dns-routing.md) |
| [dns/hosts](https://wiki.metacubex.one/en/config/dns/hosts/) — hosts | [dns-routing.md](dns-routing.md) |
| [dns](https://wiki.metacubex.one/en/config/dns/) — DNS | [dns-routing.md](dns-routing.md) |
| [dns/type](https://wiki.metacubex.one/en/config/dns/type/) — Supported Types | [dns-routing.md](dns-routing.md) |
| [experimental](https://wiki.metacubex.one/en/config/experimental/) — Experimental configuration | [config-schema.md](config-schema.md) |
| [general](https://wiki.metacubex.one/en/config/general/) — General configuration | [config-schema.md](config-schema.md) |
| [inbound](https://wiki.metacubex.one/en/config/inbound/) — Inbound Configuration | [network-modes.md](network-modes.md) |
| [inbound/listeners/anytls](https://wiki.metacubex.one/en/config/inbound/listeners/anytls/) — AnyTLS | [listeners.md](listeners.md) |
| [inbound/listeners/http](https://wiki.metacubex.one/en/config/inbound/listeners/http/) — HTTP | [listeners.md](listeners.md) |
| [inbound/listeners/hysteria2-realm](https://wiki.metacubex.one/en/config/inbound/listeners/hysteria2-realm/) — Hysteria2 Realm | [listeners.md](listeners.md) |
| [inbound/listeners/hysteria2](https://wiki.metacubex.one/en/config/inbound/listeners/hysteria2/) — Hysteria2 | [listeners.md](listeners.md) |
| [inbound/listeners](https://wiki.metacubex.one/en/config/inbound/listeners/) — LISTENERS | [listeners.md](listeners.md) |
| [inbound/listeners/mieru](https://wiki.metacubex.one/en/config/inbound/listeners/mieru/) — Mieru | [listeners.md](listeners.md) |
| [inbound/listeners/mixed](https://wiki.metacubex.one/en/config/inbound/listeners/mixed/) — MIXED | [listeners.md](listeners.md) |
| [inbound/listeners/redirect](https://wiki.metacubex.one/en/config/inbound/listeners/redirect/) — REDIRECT | [listeners.md](listeners.md) |
| [inbound/listeners/shadowquic](https://wiki.metacubex.one/en/config/inbound/listeners/shadowquic/) — ShadowQUIC | [listeners.md](listeners.md) |
| [inbound/listeners/snell](https://wiki.metacubex.one/en/config/inbound/listeners/snell/) — Snell | [listeners.md](listeners.md) |
| [inbound/listeners/socks](https://wiki.metacubex.one/en/config/inbound/listeners/socks/) — SOCKS | [listeners.md](listeners.md) |
| [inbound/listeners/ss](https://wiki.metacubex.one/en/config/inbound/listeners/ss/) — ShadowSocks | [listeners.md](listeners.md) |
| [inbound/listeners/sudoku](https://wiki.metacubex.one/en/config/inbound/listeners/sudoku/) — Sudoku | [listeners.md](listeners.md) |
| [inbound/listeners/tproxy](https://wiki.metacubex.one/en/config/inbound/listeners/tproxy/) — TPROXY | [listeners.md](listeners.md) |
| [inbound/listeners/trojan](https://wiki.metacubex.one/en/config/inbound/listeners/trojan/) — Trojan | [listeners.md](listeners.md) |
| [inbound/listeners/trusttunnel](https://wiki.metacubex.one/en/config/inbound/listeners/trusttunnel/) — TrustTunnel | [listeners.md](listeners.md) |
| [inbound/listeners/tuic-v4](https://wiki.metacubex.one/en/config/inbound/listeners/tuic-v4/) — TUIC V4 | [listeners.md](listeners.md) |
| [inbound/listeners/tuic-v5](https://wiki.metacubex.one/en/config/inbound/listeners/tuic-v5/) — TUIC V5 | [listeners.md](listeners.md) |
| [inbound/listeners/tun](https://wiki.metacubex.one/en/config/inbound/listeners/tun/) — TUN | [listeners.md](listeners.md) |
| [inbound/listeners/tunnel](https://wiki.metacubex.one/en/config/inbound/listeners/tunnel/) — TUNNEL | [listeners.md](listeners.md) |
| [inbound/listeners/vless](https://wiki.metacubex.one/en/config/inbound/listeners/vless/) — VLESS | [listeners.md](listeners.md) |
| [inbound/listeners/vmess](https://wiki.metacubex.one/en/config/inbound/listeners/vmess/) — VMESS | [listeners.md](listeners.md) |
| [inbound/port](https://wiki.metacubex.one/en/config/inbound/port/) — Proxy Ports | [network-modes.md](network-modes.md) |
| [inbound/tun](https://wiki.metacubex.one/en/config/inbound/tun/) — TUN | [network-modes.md](network-modes.md) |
| [configuration index](https://wiki.metacubex.one/en/config/) — Configuration | [config-schema.md](config-schema.md) |
| [ntp](https://wiki.metacubex.one/en/config/ntp/) — NTP | [config-schema.md](config-schema.md) |
| [proxies/anytls](https://wiki.metacubex.one/en/config/proxies/anytls/) — AnyTLS | [protocols.md](protocols.md) |
| [proxies/built-in](https://wiki.metacubex.one/en/config/proxies/built-in/) — Preset outbound | [protocols.md](protocols.md) |
| [proxies/dialer-proxy](https://wiki.metacubex.one/en/config/proxies/dialer-proxy/) — dialer-proxy | [protocols.md](protocols.md) |
| [proxies/direct](https://wiki.metacubex.one/en/config/proxies/direct/) — DIRECT | [protocols.md](protocols.md) |
| [proxies/dns](https://wiki.metacubex.one/en/config/proxies/dns/) — DNS | [protocols.md](protocols.md) |
| [proxies/easytier](https://wiki.metacubex.one/en/config/proxies/easytier/) — EasyTier | [protocols.md](protocols.md) |
| [proxies/http](https://wiki.metacubex.one/en/config/proxies/http/) — HTTP | [protocols.md](protocols.md) |
| [proxies/hysteria](https://wiki.metacubex.one/en/config/proxies/hysteria/) — Hysteria | [protocols.md](protocols.md) |
| [proxies/hysteria2](https://wiki.metacubex.one/en/config/proxies/hysteria2/) — Hysteria2 | [protocols.md](protocols.md) |
| [proxies](https://wiki.metacubex.one/en/config/proxies/) — Common Fields | [protocols.md](protocols.md) |
| [proxies/masque](https://wiki.metacubex.one/en/config/proxies/masque/) — MASQUE | [protocols.md](protocols.md) |
| [proxies/mieru](https://wiki.metacubex.one/en/config/proxies/mieru/) — Mieru | [protocols.md](protocols.md) |
| [proxies/openvpn](https://wiki.metacubex.one/en/config/proxies/openvpn/) — OpenVPN | [protocols.md](protocols.md) |
| [proxies/rematch](https://wiki.metacubex.one/en/config/proxies/rematch/) — Rematch | [protocols.md](protocols.md) |
| [proxies/shadowquic](https://wiki.metacubex.one/en/config/proxies/shadowquic/) — ShadowQUIC | [protocols.md](protocols.md) |
| [proxies/snell](https://wiki.metacubex.one/en/config/proxies/snell/) — Snell | [protocols.md](protocols.md) |
| [proxies/socks](https://wiki.metacubex.one/en/config/proxies/socks/) — SOCKS | [protocols.md](protocols.md) |
| [proxies/ss](https://wiki.metacubex.one/en/config/proxies/ss/) — Shadowsocks | [protocols.md](protocols.md) |
| [proxies/ssh](https://wiki.metacubex.one/en/config/proxies/ssh/) — SSH | [protocols.md](protocols.md) |
| [proxies/ssr](https://wiki.metacubex.one/en/config/proxies/ssr/) — ShadowsocksR | [protocols.md](protocols.md) |
| [proxies/sudoku](https://wiki.metacubex.one/en/config/proxies/sudoku/) — Sudoku | [protocols.md](protocols.md) |
| [proxies/tailscale](https://wiki.metacubex.one/en/config/proxies/tailscale/) — Tailscale | [protocols.md](protocols.md) |
| [proxies/tls](https://wiki.metacubex.one/en/config/proxies/tls/) — TLS Configuration | [transports-tls.md](transports-tls.md) |
| [proxies/transport](https://wiki.metacubex.one/en/config/proxies/transport/) — Transport Configuration | [transports-tls.md](transports-tls.md) |
| [proxies/trojan](https://wiki.metacubex.one/en/config/proxies/trojan/) — Trojan | [protocols.md](protocols.md) |
| [proxies/trusttunnel](https://wiki.metacubex.one/en/config/proxies/trusttunnel/) — TrustTunnel | [protocols.md](protocols.md) |
| [proxies/tuic](https://wiki.metacubex.one/en/config/proxies/tuic/) — TUIC | [protocols.md](protocols.md) |
| [proxies/vless](https://wiki.metacubex.one/en/config/proxies/vless/) — VLESS | [protocols.md](protocols.md) |
| [proxies/vmess](https://wiki.metacubex.one/en/config/proxies/vmess/) — VMess | [protocols.md](protocols.md) |
| [proxies/wg](https://wiki.metacubex.one/en/config/proxies/wg/) — WireGuard | [protocols.md](protocols.md) |
| [proxies/zerotier](https://wiki.metacubex.one/en/config/proxies/zerotier/) — ZeroTier | [protocols.md](protocols.md) |
| [proxy-groups/built-in](https://wiki.metacubex.one/en/config/proxy-groups/built-in/) — Predefined Proxy Group | [providers-groups.md](providers-groups.md) |
| [proxy-groups/fallback](https://wiki.metacubex.one/en/config/proxy-groups/fallback/) — Fallback | [providers-groups.md](providers-groups.md) |
| [proxy-groups](https://wiki.metacubex.one/en/config/proxy-groups/) — General Fields | [providers-groups.md](providers-groups.md) |
| [proxy-groups/load-balance](https://wiki.metacubex.one/en/config/proxy-groups/load-balance/) — Load-balance | [providers-groups.md](providers-groups.md) |
| [proxy-groups/relay](https://wiki.metacubex.one/en/config/proxy-groups/relay/) — Relay | [providers-groups.md](providers-groups.md) |
| [proxy-groups/select](https://wiki.metacubex.one/en/config/proxy-groups/select/) — Select | [providers-groups.md](providers-groups.md) |
| [proxy-groups/url-test](https://wiki.metacubex.one/en/config/proxy-groups/url-test/) — Url-test | [providers-groups.md](providers-groups.md) |
| [proxy-providers/content](https://wiki.metacubex.one/en/config/proxy-providers/content/) — Content of the proxy-providers file | [providers-groups.md](providers-groups.md) |
| [proxy-providers](https://wiki.metacubex.one/en/config/proxy-providers/) — Proxy Providers | [providers-groups.md](providers-groups.md) |
| [rule-providers/content](https://wiki.metacubex.one/en/config/rule-providers/content/) — Contents of the rule-providers file | [rule-sets.md](rule-sets.md) |
| [rule-providers](https://wiki.metacubex.one/en/config/rule-providers/) — rule-provider | [rule-sets.md](rule-sets.md) |
| [rules](https://wiki.metacubex.one/en/config/rules/) — Routing Rules | [routing.md](routing.md) |
| [sniff](https://wiki.metacubex.one/en/config/sniff/) — Domain Sniffing | [dns-routing.md](dns-routing.md) |
| [tunnels](https://wiki.metacubex.one/en/config/tunnels/) — TUNNEL | [config-schema.md](config-schema.md) |
| [sub-rule](https://wiki.metacubex.one/en/config/sub-rule/) — SUB-RULE | [routing.md](routing.md) |

## Field lookup

Names are scoped by the linked page: the same spelling can mean different things in a proxy, listener, provider or group. Example-only labels are not schema keys.
### dns/diagram
[Official reference](https://wiki.metacubex.one/en/config/dns/diagram/) · [Local guide](dns-routing.md)

Example field names: `direct-nameserver`, `dns`, `domain`, `fallback`, `fallback-filter`, `geoip`, `geoip-code`, `geosite`, `https`, `ipcidr`, `nameserver`, `nameserver-policy`, `rules`.
Sections: Example Configuration; Flow.

### dns/hosts
[Official reference](https://wiki.metacubex.one/en/config/dns/hosts/) · [Local guide](dns-routing.md)

Example field names: `hosts`.

### dns
[Official reference](https://wiki.metacubex.one/en/config/dns/) · [Local guide](dns-routing.md)

Example field names: `cache-algorithm`, `default-nameserver`, `direct-nameserver`, `direct-nameserver-follow-policy`, `dns`, `domain`, `enable`, `enhanced-mode`, `fake-ip-filter`, `fake-ip-filter-mode`, `fake-ip-range`, `fake-ip-range6`, `fake-ip-ttl`, `fallback`, `fallback-filter`, `fallback-lazy-query`, `geoip`, `geoip-code`, `geosite`, `https`, `ipcidr`, `ipv6`, `listen`, `name`, `nameserver`, `nameserver-policy`, `prefer-h3`, `proxies`, `proxy-server-nameserver`, `proxy-server-nameserver-policy`, `respect-rules`, `rule-set`, `tls`, `type`, `use-hosts`, `use-system-hosts`.
Sections: enable; cache-algorithm; prefer-h3; listen; IPV6; enhanced-mode; fake-ip-range; fake-ip-range6; fake-ip-filter; fake-ip-filter-mode; fake-ip-ttl; use-hosts; use-system-hosts; respect-rules; default-nameserver; nameserver-policy; proxy-server-nameserver; proxy-server-nameserver-policy; direct-nameserver; direct-nameserver-follow-policy; nameserver; fallback; fallback-filter; geoip; geoip-code; geosite; ipcidr; domain; fallback-lazy-query; Additional Parameters; Example; DNS specifies proxy/interface for connection; h3; skip-cert-verify; name-cert-verify; ecs; ecs-override; disable-ipv4; disable-ipv6; disable-qtype-\<int\>.

### dns/type
[Official reference](https://wiki.metacubex.one/en/config/dns/type/) · [Local guide](dns-routing.md)

Example field names: `dhcp`, `et`, `https`, `quic`, `rcode`, `system`, `tcp`, `tls`, `ts`, `udp`.
Sections: UDP; TCP; DNS over TLS; DNS over HTTPS; DNS over QUIC; system; dhcp; tailscale; easytier; rcode.

### experimental
[Official reference](https://wiki.metacubex.one/en/config/experimental/) · [Local guide](config-schema.md)

Example field names: `dialer-ip4p-convert`, `experimental`, `quic-go-disable-ecn`, `quic-go-disable-gso`.
Sections: quic-go-disable-gso; quic-go-disable-ecn; dialer-ip4p-convert.

### general
[Official reference](https://wiki.metacubex.one/en/config/general/) · [Local guide](config-schema.md)

Example field names: `allow-lan`, `allow-origins`, `allow-private-network`, `asn`, `authentication`, `bind-address`, `certificate`, `disable-keep-alive`, `ech-key`, `etag-support`, `external-controller`, `external-controller-cors`, `external-controller-pipe`, `external-controller-routing-mark`, `external-controller-tls`, `external-controller-unix`, `external-doh-server`, `external-ui`, `external-ui-name`, `external-ui-url`, `find-process-mode`, `geo-auto-update`, `geo-update-interval`, `geodata-loader`, `geodata-mode`, `geoip`, `geosite`, `geox-url`, `global-ua`, `interface-name`, `ipv6`, `keep-alive-idle`, `keep-alive-interval`, `lan-allowed-ips`, `lan-disallowed-ips`, `log-level`, `mmdb`, `mode`, `private-key`, `profile`, `routing-mark`, `secret`, `skip-auth-prefixes`, `store-fake-ip`, `store-selected`, `tcp-concurrent`, `tls`, `unified-delay`, `user1`, `user2`.
Sections: Allow LAN; User Authentication; Operation Mode; Log Level; IPv6; TCP Keep Alive Settings; Process Matching Mode; External Control (API); External User Interface; Custom External User Interface Name; Custom External User Interface Download URL; Cache; Unified Delay; TCP Concurrency; Outbound Interface; Routing Mark; TLS; Global Client Fingerprint; GEO Data Mode; GEO File Loading Mode; Auto Update GEO; Custom GEO Download Address; Custom Global UA; ETag Support.

### inbound
[Official reference](https://wiki.metacubex.one/en/config/inbound/) · [Local guide](network-modes.md)

Example field names: `alpn`, `authentication-timeout`, `certificate`, `congestion-controller`, `enable`, `listen`, `listeners`, `max-idle-time`, `max-udp-relay-packet-size`, `name`, `port`, `private-key`, `proxy`, `rule`, `ss-config`, `token`, `tuic-server`, `type`, `udp`, `users`, `vmess-config`.
Sections: Configuration Methods; Proxy Ports; TUN; Listeners; Listener Types; Shortcut Inbounds.

### inbound/listeners/anytls
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/anytls/) · [Local guide](listeners.md)

Example field names: `allow-insecure`, `certificate`, `client-auth-cert`, `client-auth-type`, `dest`, `ech-key`, `enable`, `handshake`, `jls-config`, `listen`, `listeners`, `name`, `padding-scheme`, `password`, `port`, `private-key`, `res-tls`, `routing-mark`, `shadow-tls`, `type`, `username`, `username1`, `username2`, `users`, `version`.
Sections: padding-scheme.

### inbound/listeners/http
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/http/) · [Local guide](listeners.md)

Example field names: `certificate`, `client-auth-cert`, `client-auth-type`, `ech-key`, `listen`, `listeners`, `name`, `password`, `port`, `private-key`, `routing-mark`, `type`, `username`, `users`.
Sections: General Fields; Protocol Configuration; User Authentication.

### inbound/listeners/hysteria2-realm
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/hysteria2-realm/) · [Local guide](listeners.md)

Example field names: `alpn`, `certificate`, `client-auth-cert`, `client-auth-type`, `ech-key`, `listen`, `listeners`, `max-realms`, `max-realms-per-ip`, `name`, `port`, `private-key`, `realm-name-pattern`, `routing-mark`, `token`, `trusted-proxy-header`, `type`.
Sections: General Fields; Protocol Configuration.

### inbound/listeners/hysteria2
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/hysteria2/) · [Local guide](listeners.md)

Example field names: `alpn`, `bbr-profile`, `brutal`, `certificate`, `client-auth-cert`, `client-auth-type`, `down`, `ech-key`, `enable`, `enabled`, `ignore-client-bandwidth`, `listen`, `listeners`, `masquerade`, `mux-option`, `name`, `obfs`, `obfs-password`, `padding`, `port`, `private-key`, `realm-id`, `realm-opts`, `routing-mark`, `server-url`, `stun-servers`, `token`, `type`, `up`, `user1`, `user2`, `users`.
Sections: General Fields; Protocol Configuration; users; up/down; ignore-client-bandwidth; obfs; obfs-password; masquerade; realm-opts; alpn; certificate/private-key.

### inbound/listeners
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/) · [Local guide](listeners.md)

Example field names: `listen`, `listeners`, `name`, `port`, `proxy`, `routing-mark`, `rule`, `type`.
Sections: name; type; listen; port; routing-mark; rule; proxy.

### inbound/listeners/mieru
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/mieru/) · [Local guide](listeners.md)

Example field names: `listen`, `listeners`, `name`, `port`, `routing-mark`, `tcp-idle-timeout`, `traffic-pattern`, `transport`, `type`, `user-hint-is-mandatory`, `username1`, `username2`, `users`.

### inbound/listeners/mixed
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/mixed/) · [Local guide](listeners.md)

Example field names: `certificate`, `client-auth-cert`, `client-auth-type`, `ech-key`, `listen`, `listeners`, `name`, `password`, `port`, `private-key`, `routing-mark`, `type`, `udp`, `username`, `users`.
Sections: General Fields; Protocol Configuration; udp; User Authentication.

### inbound/listeners/redirect
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/redirect/) · [Local guide](listeners.md)

Example field names: `listen`, `listeners`, `name`, `port`, `type`.
Sections: General Fields.

### inbound/listeners/shadowquic
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/shadowquic/) · [Local guide](listeners.md)

Example field names: `addr`, `alpn`, `bbr-profile`, `congestion-controller`, `cwnd`, `disable-mtu-discovery`, `down`, `ignore-client-bandwidth`, `jls-upstream`, `listen`, `listeners`, `max-datagram-frame-size`, `max-idle-time`, `name`, `password`, `port`, `proxy`, `quic-versions`, `rate-limit`, `recv-window`, `recv-window-conn`, `routing-mark`, `rule`, `sni`, `type`, `up`, `username`, `users`, `zero-rtt`.
Sections: users; users.username; users.password; jls-upstream; jls-upstream.addr; jls-upstream.sni; jls-upstream.proxy; jls-upstream.rate-limit; alpn; quic-versions; zero-rtt; congestion-controller; up/down; ignore-client-bandwidth; cwnd; bbr-profile; max-idle-time; max-datagram-frame-size; recv-window-conn; recv-window; disable-mtu-discovery.

### inbound/listeners/snell
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/snell/) · [Local guide](listeners.md)

Example field names: `dest`, `enable`, `handshake`, `host`, `jls-config`, `listen`, `listeners`, `mode`, `name`, `obfs-opts`, `password`, `port`, `proxy`, `psk`, `rate-limit`, `res-tls`, `routing-mark`, `rule`, `shadow-tls`, `type`, `udp`, `username`, `users`, `version`.

### inbound/listeners/socks
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/socks/) · [Local guide](listeners.md)

Example field names: `certificate`, `client-auth-cert`, `client-auth-type`, `ech-key`, `listen`, `listeners`, `name`, `password`, `port`, `private-key`, `routing-mark`, `type`, `udp`, `username`, `users`.
Sections: General Fields; Protocol Configuration; udp; User Authentication.

### inbound/listeners/ss
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/ss/) · [Local guide](listeners.md)

Example field names: `acknodelay`, `autoexpire`, `brutal`, `cipher`, `conn`, `crypt`, `datashard`, `dest`, `down`, `dscp`, `enable`, `enabled`, `framesize`, `handshake`, `interval`, `jls-config`, `kcp-tun`, `keepalive`, `key`, `listen`, `listeners`, `min-record-len`, `mode`, `mtu`, `mux-option`, `name`, `nocomp`, `nodelay`, `padding`, `parityshard`, `password`, `port`, `proxy`, `rate-limit`, `ratelimit`, `rcvwnd`, `res-tls`, `resend`, `restls-script`, `routing-mark`, `scavengettl`, `shadow-tls`, `simple-obfs`, `smuxbuf`, `smuxver`, `sndwnd`, `sockbuf`, `streambuf`, `type`, `udp`, `up`, `username`, `username1`, `username2`, `users`, `version`.
Sections: General Fields; Protocol Configuration; cipher; password; udp; users.

### inbound/listeners/sudoku
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/sudoku/) · [Local guide](listeners.md)

Example field names: `aead-method`, `brutal`, `custom-table`, `custom-tables`, `disable`, `disable-http-mask`, `down`, `enable-pure-downlink`, `enabled`, `fallback`, `handshake-timeout`, `http-mask-mode`, `httpmask`, `key`, `listen`, `listeners`, `mode`, `mux-option`, `name`, `padding`, `padding-max`, `padding-min`, `path-root`, `port`, `routing-mark`, `table-type`, `type`, `up`.

### inbound/listeners/tproxy
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/tproxy/) · [Local guide](listeners.md)

Example field names: `listen`, `listeners`, `name`, `port`, `type`, `udp`.
Sections: General Fields; Protocol Configuration; udp.

### inbound/listeners/trojan
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/trojan/) · [Local guide](listeners.md)

Example field names: `after-bytes`, `allow-insecure`, `brutal`, `burst-bytes-per-sec`, `bytes-per-sec`, `certificate`, `client-auth-cert`, `client-auth-type`, `dest`, `down`, `ech-key`, `enable`, `enabled`, `grpc-service-name`, `handshake`, `jls-config`, `limit-fallback-download`, `limit-fallback-upload`, `listen`, `listeners`, `method`, `mux-option`, `name`, `padding`, `password`, `port`, `private-key`, `proxy`, `reality-config`, `res-tls`, `routing-mark`, `rule`, `server-names`, `shadow-tls`, `short-id`, `ss-option`, `type`, `up`, `username`, `users`, `version`, `ws-path`.

### inbound/listeners/trusttunnel
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/trusttunnel/) · [Local guide](listeners.md)

Example field names: `bbr-profile`, `certificate`, `client-auth-cert`, `client-auth-type`, `congestion-controller`, `ech-key`, `listen`, `listeners`, `name`, `network`, `password`, `port`, `private-key`, `proxy`, `routing-mark`, `rule`, `type`, `username`, `users`.
Sections: network; congestion-controller.

### inbound/listeners/tuic-v4
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/tuic-v4/) · [Local guide](listeners.md)

Example field names: `alpn`, `authentication-timeout`, `bbr-profile`, `brutal`, `certificate`, `client-auth-cert`, `client-auth-type`, `congestion-controller`, `down`, `ech-key`, `enabled`, `listen`, `listeners`, `max-idle-time`, `max-udp-relay-packet-size`, `mux-option`, `name`, `padding`, `port`, `private-key`, `routing-mark`, `token`, `type`, `up`.

### inbound/listeners/tuic-v5
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/tuic-v5/) · [Local guide](listeners.md)

Example field names: `alpn`, `authentication-timeout`, `bbr-profile`, `brutal`, `certificate`, `client-auth-cert`, `client-auth-type`, `congestion-controller`, `down`, `ech-key`, `enabled`, `listen`, `listeners`, `max-idle-time`, `max-udp-relay-packet-size`, `mux-option`, `name`, `padding`, `port`, `private-key`, `routing-mark`, `type`, `up`, `users`.

### inbound/listeners/tun
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/tun/) · [Local guide](listeners.md)

Example field names: `auto-detect-interface`, `auto-route`, `congestion-controller`, `dns-hijack`, `dns-mode`, `endpoint-independent-nat`, `exclude-mac-address`, `exclude-package`, `exclude-uid`, `exclude-uid-range`, `fdfe`, `include-android-user`, `include-mac-address`, `include-package`, `include-uid`, `include-uid-range`, `inet4-address`, `inet4-route-address`, `inet6-address`, `inet6-route-address`, `listeners`, `mtu`, `name`, `stack`, `strict-route`, `type`.
Sections: dns-mode.

### inbound/listeners/tunnel
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/tunnel/) · [Local guide](listeners.md)

Example field names: `listen`, `listeners`, `name`, `network`, `port`, `routing-mark`, `target`, `type`.

### inbound/listeners/vless
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/vless/) · [Local guide](listeners.md)

Example field names: `after-bytes`, `allow-insecure`, `brutal`, `burst-bytes-per-sec`, `bytes-per-sec`, `certificate`, `client-auth-cert`, `client-auth-type`, `decryption`, `dest`, `down`, `ech-key`, `enable`, `enabled`, `flow`, `grpc-service-name`, `handshake`, `host`, `jls-config`, `limit-fallback-download`, `limit-fallback-upload`, `listen`, `listeners`, `max-time-difference`, `mode`, `mux-option`, `name`, `no-sse-header`, `padding`, `password`, `path`, `port`, `private-key`, `proxy`, `reality-config`, `res-tls`, `routing-mark`, `rule`, `sc-max-buffered-posts`, `sc-max-each-post-bytes`, `sc-stream-up-server-secs`, `seq-key`, `seq-placement`, `server-names`, `session-key`, `session-length`, `session-placement`, `session-table`, `shadow-tls`, `short-id`, `type`, `up`, `uplink-chunk-size`, `uplink-data-key`, `uplink-data-placement`, `uplink-http-method`, `username`, `users`, `uuid`, `version`, `ws-path`, `x-padding-bytes`, `x-padding-header`, `x-padding-key`, `x-padding-method`, `x-padding-obfs-mode`, `x-padding-placement`, `xhttp-config`.

### inbound/listeners/vmess
[Official reference](https://wiki.metacubex.one/en/config/inbound/listeners/vmess/) · [Local guide](listeners.md)

Example field names: `after-bytes`, `base-nanoseconds`, `brutal`, `burst-bytes-per-sec`, `bytes-per-sec`, `certificate`, `client-auth-cert`, `client-auth-type`, `congestion`, `connection-enrolment`, `defer-instance-derived-write-time`, `dest`, `down`, `downlink-capacity`, `ech-key`, `enable`, `enabled`, `explicit-nonce-ciphersuites`, `grpc-service-name`, `handshake`, `header`, `jls-config`, `kcp`, `limit-fallback-download`, `limit-fallback-upload`, `listen`, `listeners`, `max-simultaneous-write-connection`, `max-write-duration-ms`, `max-write-size`, `mekya-config`, `mkcp-config`, `mtu`, `mux-option`, `name`, `packet-writing-buffer`, `padding`, `password`, `port`, `primary-ingress-outbound`, `primary-key`, `private-key`, `proxy`, `read-buffer`, `reality-config`, `res-tls`, `routing-mark`, `rule`, `seed`, `sequence-watermarking-enabled`, `server-names`, `shadow-tls`, `short-id`, `tlsmirror-config`, `transport-layer-padding`, `tti`, `type`, `uniform-random-multiplier-nanoseconds`, `up`, `uplink-capacity`, `username`, `users`, `uuid`, `version`, `write-buffer`, `ws-path`.

### inbound/port
[Official reference](https://wiki.metacubex.one/en/config/inbound/port/) · [Local guide](network-modes.md)

Example field names: `mixed-port`, `port`, `redir-port`, `socks-port`, `tproxy-port`.
Sections: HTTP(S) Proxy Port; SOCKS4/4a/5 Proxy Port; Mixed Port; Transparent Proxy Port.

### inbound/tun
[Official reference](https://wiki.metacubex.one/en/config/inbound/tun/) · [Local guide](network-modes.md)

Example field names: `any`, `auto-detect-interface`, `auto-redirect`, `auto-route`, `device`, `dns-hijack`, `dns-mode`, `enable`, `endpoint-independent-nat`, `exclude-interface`, `exclude-mac-address`, `exclude-package`, `exclude-uid`, `exclude-uid-range`, `fc00`, `gso`, `gso-max-size`, `include-android-user`, `include-interface`, `include-mac-address`, `include-package`, `include-uid`, `include-uid-range`, `inet4-route-address`, `inet4-route-exclude-address`, `inet6-address`, `inet6-route-address`, `inet6-route-exclude-address`, `iproute2-rule-index`, `iproute2-table-index`, `mtu`, `route-address`, `route-address-set`, `route-exclude-address`, `route-exclude-address-set`, `stack`, `strict-route`, `tcp`, `tun`, `udp-timeout`.
Sections: Legacy Syntax; enable; stack; device; auto-route; auto-redirect; auto-detect-interface; dns-mode; dns-hijack; strict-route; mtu; gso; gso-max-size; inet6-address; udp-timeout; iproute2-table-index; iproute2-rule-index; endpoint-independent-nat; congestion-controller; route-address-set; route-exclude-address-set; route-address; route-exclude-address; include-interface; exclude-interface; include-uid; include-uid-range; exclude-uid; exclude-uid-range; include-mac-address; exclude-mac-address; include-android-user; include-package; exclude-package; Legacy Syntax, Deprecated Soon; inet4-route-address; inet6-route-address; inet4-route-exclude-address; inet6-route-exclude-address; Network Loopback Test for TUN Protocol Stacks.

### index
[Official reference](https://wiki.metacubex.one/en/config/) · [Local guide](config-schema.md)

Navigation/overview page; detailed fields are in the linked protocol/feature pages.

### ntp
[Official reference](https://wiki.metacubex.one/en/config/ntp/) · [Local guide](config-schema.md)

Example field names: `dialer-proxy`, `enable`, `interval`, `ntp`, `port`, `server`, `write-to-system`.
Sections: enable; write-to-system; server; port; interval; dialer-proxy.

### proxies/anytls
[Official reference](https://wiki.metacubex.one/en/config/proxies/anytls/) · [Local guide](protocols.md)

Example field names: `alpn`, `client-fingerprint`, `client-metadata`, `idle-session-check-interval`, `idle-session-timeout`, `jls-opts`, `min-idle-session`, `name`, `name-cert-verify`, `password`, `port`, `proxies`, `restls-opts`, `server`, `shadow-tls-opts`, `skip-cert-verify`, `sni`, `type`, `udp`, `username`, `version`, `version-hint`.
Sections: client-metadata; idle-session-check-interval; idle-session-timeout; min-idle-session.

### proxies/built-in
[Official reference](https://wiki.metacubex.one/en/config/proxies/built-in/) · [Local guide](protocols.md)

Sections: DIRECT; REJECT; REJECT-DROP; PASS; PASS-RULE; COMPATIBLE.

### proxies/dialer-proxy
[Official reference](https://wiki.metacubex.one/en/config/proxies/dialer-proxy/) · [Local guide](protocols.md)

Example field names: `dialer-proxy`, `name`, `override`, `payload`, `provider1`, `proxies`, `proxy-groups`, `proxy-providers`, `rules`, `type`, `url`, `use`.
Sections: Common examples; Relay your own VPS through a subscription node; Use a specific SOCKS connection for subscription nodes; relay migration; relay contains multiple select groups.

### proxies/direct
[Official reference](https://wiki.metacubex.one/en/config/proxies/direct/) · [Local guide](protocols.md)

Example field names: `interface-name`, `ip-version`, `name`, `proxies`, `routing-mark`, `type`, `udp`.

### proxies/dns
[Official reference](https://wiki.metacubex.one/en/config/proxies/dns/) · [Local guide](protocols.md)

Example field names: `name`, `proxies`, `type`.

### proxies/easytier
[Official reference](https://wiki.metacubex.one/en/config/proxies/easytier/) · [Local guide](protocols.md)

Example field names: `accept-dns`, `dhcp`, `dialer-proxy`, `disable-kcp-input`, `disable-p2p`, `disable-quic-input`, `enable-encryption`, `enable-exit-node`, `enable-kcp-proxy`, `enable-quic-proxy`, `encryption-algorithm`, `exit-nodes`, `hostname`, `instance-name`, `interface-name`, `ip-version`, `ipv4`, `latency-first`, `listeners`, `local-private-key`, `local-public-key`, `mapped-listeners`, `mtu`, `name`, `network-name`, `network-secret`, `no-listener`, `peers`, `private-mode`, `proxies`, `proxy-networks`, `routing-mark`, `secure-mode`, `state-dir`, `tcp`, `tld-dns-zone`, `type`, `udp`.
Sections: name; type; network-name; network-secret; hostname; ipv4; dhcp; peers; secure-mode; local-private-key; local-public-key; listeners; no-listener; mapped-listeners; exit-nodes; proxy-networks; instance-name; state-dir; udp; accept-dns; enable-exit-node; enable-encryption; encryption-algorithm; private-mode; latency-first; disable-p2p; enable-kcp-proxy; disable-kcp-input; enable-quic-proxy; disable-quic-input; mtu; tld-dns-zone; dialer-proxy; interface-name; routing-mark; ip-version.

### proxies/http
[Official reference](https://wiki.metacubex.one/en/config/proxies/http/) · [Local guide](protocols.md)

Example field names: `fingerprint`, `headers`, `ip-version`, `name`, `name-cert-verify`, `password`, `port`, `proxies`, `server`, `skip-cert-verify`, `sni`, `tls`, `type`, `username`.

### proxies/hysteria
[Official reference](https://wiki.metacubex.one/en/config/proxies/hysteria/) · [Local guide](protocols.md)

Example field names: `alpn`, `auth-str`, `down`, `fast-open`, `fingerprint`, `name`, `name-cert-verify`, `obfs`, `port`, `ports`, `protocol`, `proxies`, `recv-window`, `recv-window-conn`, `server`, `skip-cert-verify`, `sni`, `type`, `up`.

### proxies/hysteria2
[Official reference](https://wiki.metacubex.one/en/config/proxies/hysteria2/) · [Local guide](protocols.md)

Example field names: `alpn`, `bbr-profile`, `down`, `enable`, `fingerprint`, `handshake-timeout`, `hop-interval`, `name`, `name-cert-verify`, `obfs`, `obfs-max-packet-size`, `obfs-min-packet-size`, `obfs-password`, `password`, `port`, `ports`, `proxies`, `realm-id`, `realm-opts`, `server`, `server-url`, `skip-cert-verify`, `sni`, `stun-servers`, `token`, `type`, `up`.
Sections: ports; hop-interval; password; up/down; obfs; obfs-password; obfs-min-packet-size; obfs-max-packet-size; realm-opts; handshake-timeout.

### proxies
[Official reference](https://wiki.metacubex.one/en/config/proxies/) · [Local guide](protocols.md)

Example field names: `brutal-opts`, `dialer-proxy`, `down`, `enabled`, `interface-name`, `ip-version`, `max-connections`, `max-streams`, `min-streams`, `mptcp`, `name`, `only-tcp`, `padding`, `port`, `protocol`, `proxies`, `routing-mark`, `server`, `smux`, `statistic`, `tfo`, `type`, `udp`, `up`.
Sections: name; type; server; port; ip-version; udp; interface-name; routing-mark; tfo; mptcp; dialer-proxy; smux; smux.enabled; smux.protocol; smux.max-connections; smux.min-streams; smux.max-streams; smux.statistic; smux.only-tcp; smux.padding; smux.brutal-opts.

### proxies/masque
[Official reference](https://wiki.metacubex.one/en/config/proxies/masque/) · [Local guide](protocols.md)

Example field names: `bbr-profile`, `congestion-controller`, `dialer-proxy`, `dns`, `handshake-timeout`, `ip`, `ip-stack`, `ipv6`, `mode`, `mtu`, `name`, `network`, `port`, `private-key`, `proxies`, `public-key`, `remote-dns-resolve`, `server`, `sni`, `type`, `udp`.
Sections: Get MASQUE configuration; private-key; public-key; ip; ipv6; mtu; udp; ip-stack; ip-stack.mode; ip-stack.congestion-controller; remote-dns-resolve; dns; congestion-controller; network; handshake-timeout.

### proxies/mieru
[Official reference](https://wiki.metacubex.one/en/config/proxies/mieru/) · [Local guide](protocols.md)

Example field names: `handshake-mode`, `multiplexing`, `name`, `password`, `port`, `port-range`, `proxies`, `server`, `traffic-pattern`, `transport`, `type`, `username`.
Sections: port-range; transport; multiplexing; handshake-mode; traffic-pattern.

### proxies/openvpn
[Official reference](https://wiki.metacubex.one/en/config/proxies/openvpn/) · [Local guide](protocols.md)

Example field names: `auth`, `ca`, `cert`, `cipher`, `comp-lzo`, `congestion-controller`, `data-ciphers`, `data-ciphers-fallback`, `dev`, `dialer-proxy`, `dns`, `handshake-timeout`, `ip-stack`, `key`, `key-direction`, `mode`, `mtu`, `name`, `password`, `peer-info`, `ping`, `ping-restart`, `port`, `proto`, `proxies`, `remote-dns-resolve`, `server`, `tls-auth`, `tls-crypt`, `tls-crypt-v2`, `tran-window`, `type`, `udp`, `username`.
Sections: server; port; proto; username / password; ca; cert; key; tls-auth; key-direction; tls-crypt; tls-crypt-v2; ping; ping-restart; peer-info; tran-window; handshake-timeout; dev; cipher; data-ciphers; data-ciphers-fallback; auth; comp-lzo; udp; mtu; ip-stack; ip-stack.mode; ip-stack.congestion-controller; dialer-proxy; remote-dns-resolve; dns.

### proxies/rematch
[Official reference](https://wiki.metacubex.one/en/config/proxies/rematch/) · [Local guide](protocols.md)

Example field names: `ai-rules`, `name`, `proxies`, `proxy-groups`, `rules`, `sub-rules`, `target-rematch-name`, `target-sub-rule`, `type`.
Sections: target-rematch-name; target-sub-rule; Usage Examples; Mark and Continue Matching Main Rules; Jump to a Sub-Rule.

### proxies/shadowquic
[Official reference](https://wiki.metacubex.one/en/config/proxies/shadowquic/) · [Local guide](protocols.md)

Example field names: `alpn`, `bbr-profile`, `congestion-controller`, `cwnd`, `disable-mtu-discovery`, `down`, `keep-alive-interval`, `max-datagram-frame-size`, `max-open-streams`, `name`, `password`, `port`, `proxies`, `quic-versions`, `recv-window`, `recv-window-conn`, `server`, `sni`, `type`, `udp-over-stream`, `up`, `username`, `zero-rtt`.
Sections: username; password; sni; alpn; quic-versions; udp-over-stream; zero-rtt; keep-alive-interval; congestion-controller; up; down; cwnd; bbr-profile; max-datagram-frame-size; max-open-streams; recv-window-conn; recv-window; disable-mtu-discovery.

### proxies/snell
[Official reference](https://wiki.metacubex.one/en/config/proxies/snell/) · [Local guide](protocols.md)

Example field names: `alpn`, `client-fingerprint`, `host`, `mode`, `name`, `obfs-opts`, `password`, `port`, `proxies`, `psk`, `reuse`, `server`, `type`, `udp`, `userkey`, `username`, `version`, `version-hint`.
Sections: psk; userkey; version; reuse; mode; client-fingerprint; obfs-opts; obfs-opts.mode; obfs-opts.host; obfs-opts.password; obfs-opts.version; obfs-opts.alpn; obfs-opts.username; obfs-opts.version-hint; obfs-opts.restls-script.

### proxies/socks
[Official reference](https://wiki.metacubex.one/en/config/proxies/socks/) · [Local guide](protocols.md)

Example field names: `fingerprint`, `ip-version`, `name`, `name-cert-verify`, `password`, `port`, `proxies`, `server`, `skip-cert-verify`, `tls`, `type`, `udp`, `username`.

### proxies/ss
[Official reference](https://wiki.metacubex.one/en/config/proxies/ss/) · [Local guide](protocols.md)

Example field names: `acknodelay`, `alpn`, `autoexpire`, `cipher`, `client-fingerprint`, `conn`, `crypt`, `custom`, `datashard`, `dscp`, `enabled`, `fingerprint`, `framesize`, `headers`, `host`, `interval`, `ip-version`, `keepalive`, `key`, `mode`, `mtu`, `mux`, `name`, `name-cert-verify`, `nocomp`, `nodelay`, `parityshard`, `password`, `path`, `plugin`, `plugin-opts`, `port`, `proxies`, `ratelimit`, `rcvwnd`, `resend`, `restls-script`, `scavengettl`, `server`, `skip-cert-verify`, `smux`, `smuxbuf`, `smuxver`, `sndwnd`, `sockbuf`, `streambuf`, `tls`, `type`, `udp`, `udp-over-tcp`, `udp-over-tcp-version`, `username`, `v2ray-http-upgrade`, `version`, `version-hint`.
Sections: Cipher; password; udp-over-tcp; udp-over-tcp-version; Plugin; plugin; plugin-opts.

### proxies/ssh
[Official reference](https://wiki.metacubex.one/en/config/proxies/ssh/) · [Local guide](protocols.md)

Example field names: `host-key`, `host-key-algorithms`, `name`, `password`, `port`, `private-key`, `private-key-passphrase`, `proxies`, `server`, `type`, `username`.
Sections: username; password; private-key; private_key_passphrase; host-key; host-key-algorithms.

### proxies/ssr
[Official reference](https://wiki.metacubex.one/en/config/proxies/ssr/) · [Local guide](protocols.md)

Example field names: `cipher`, `name`, `obfs`, `obfs-param`, `password`, `port`, `protocol`, `protocol-param`, `proxies`, `server`, `type`, `udp`.

### proxies/sudoku
[Official reference](https://wiki.metacubex.one/en/config/proxies/sudoku/) · [Local guide](protocols.md)

Example field names: `aead-method`, `custom-table`, `custom-tables`, `disable`, `enable-pure-downlink`, `host`, `httpmask`, `key`, `mode`, `multiplex`, `name`, `padding-max`, `padding-min`, `path-root`, `port`, `proxies`, `server`, `table-type`, `tls`, `type`.
Sections: key; aead-method; padding-min; padding-max; table-type; custom-table; custom-tables; multiplex; httpmask.disable; httpmask.mode; httpmask.tls; httpmask.host; httpmask.path-root; httpmask.multiplex; enable-pure-downlink.

### proxies/tailscale
[Official reference](https://wiki.metacubex.one/en/config/proxies/tailscale/) · [Local guide](protocols.md)

Example field names: `accept-routes`, `auth-key`, `control-url`, `dialer-proxy`, `ephemeral`, `exit-node`, `exit-node-allow-lan-access`, `hostname`, `interface-name`, `ip-version`, `name`, `proxies`, `routing-mark`, `state-dir`, `type`, `udp`.
Sections: name; type; hostname; auth-key; control-url; state-dir; ephemeral; udp; accept-routes; exit-node; exit-node-allow-lan-access; dialer-proxy; interface-name; routing-mark; ip-version.

### proxies/tls
[Official reference](https://wiki.metacubex.one/en/config/proxies/tls/) · [Local guide](transports-tls.md)

Example field names: `alpn`, `base-nanoseconds`, `certificate`, `client-fingerprint`, `config`, `connection-enrolment`, `connection-ready`, `connection-recall-exit`, `defer-instance-derived-write-time`, `ech-opts`, `embedded-traffic-generator`, `enable`, `enabled`, `explicit-nonce-ciphersuites`, `fingerprint`, `goto-location`, `h2-do-not-wait-for-download-finish`, `headers`, `host`, `jls-opts`, `method`, `name`, `name-cert-verify`, `next-step`, `password`, `path`, `primary-egress-outbound`, `primary-key`, `private-key`, `proxies`, `public-key`, `query-server-name`, `reality-opts`, `restls-opts`, `sequence-watermarking-enabled`, `servername`, `shadow-tls-opts`, `short-id`, `skip-cert-verify`, `sni`, `steps`, `support-x25519mlkem768`, `tls`, `tlsmirror-opts`, `transport-layer-padding`, `uniform-random-multiplier-nanoseconds`, `username`, `value`, `values`, `version`, `version-hint`, `wait-time`, `weight`.
Sections: tls; sni/servername; fingerprint; alpn; skip-cert-verify; name-cert-verify; certificate; private-key; client-fingerprint; reality-opts; reality-opts.public-key; reality-opts.short-id; reality-opts.support-x25519mlkem768; ech-opts; ech-opts.enable; ech-opts.config; ech-opts.query-server-name; shadow-tls-opts; shadow-tls-opts.version; shadow-tls-opts.password; restls-opts; restls-opts.password; restls-opts.version-hint; restls-opts.restls-script; jls-opts; jls-opts.username; jls-opts.password; tlsmirror-opts; tlsmirror-opts.primary-key; tlsmirror-opts.explicit-nonce-ciphersuites; tlsmirror-opts.defer-instance-derived-write-time; tlsmirror-opts.transport-layer-padding; tlsmirror-opts.connection-enrolment; tlsmirror-opts.sequence-watermarking-enabled; tlsmirror-opts.embedded-traffic-generator.

### proxies/transport
[Official reference](https://wiki.metacubex.one/en/config/proxies/transport/) · [Local guide](transports-tls.md)

Example field names: `alpn`, `c-max-reuse-times`, `certificate`, `cipher`, `client-fingerprint`, `congestion`, `downlink-capacity`, `download-settings`, `early-data-header-name`, `ech-opts`, `encryption`, `fingerprint`, `grpc-opts`, `grpc-service-name`, `grpc-user-agent`, `h-keep-alive-period`, `h-max-request-times`, `h-max-reusable-secs`, `h2-opts`, `h2-pool-size`, `header`, `headers`, `host`, `http-opts`, `jls-opts`, `kcp`, `max-concurrency`, `max-connections`, `max-early-data`, `max-receive-buffer-per-stream`, `max-request-size`, `max-streams`, `max-write-delay`, `mekya-opts`, `method`, `min-streams`, `mkcp-opts`, `mode`, `mtu`, `name`, `name-cert-verify`, `network`, `no-grpc-header`, `path`, `ping-interval`, `polling-interval-initial`, `port`, `private-key`, `proxies`, `read-buffer`, `reality-opts`, `restls-opts`, `reuse-settings`, `sc-max-each-post-bytes`, `sc-min-posts-interval-ms`, `seed`, `seq-key`, `seq-placement`, `server`, `servername`, `session-key`, `session-length`, `session-placement`, `session-table`, `shadow-tls-opts`, `skip-cert-verify`, `tls`, `tti`, `type`, `udp`, `uplink-capacity`, `uplink-chunk-size`, `uplink-data-key`, `uplink-data-placement`, `uplink-http-method`, `url`, `uuid`, `v2ray-http-upgrade`, `v2ray-http-upgrade-fast-open`, `write-buffer`, `ws-opts`, `x-padding-bytes`, `x-padding-header`, `x-padding-key`, `x-padding-method`, `x-padding-obfs-mode`, `x-padding-placement`, `xhttp-opts`.
Sections: http-opts; http-opts.method; http-opts.path; http-opts.headers; h2-opts; h2-opts.host; h2-opts.path; grpc-opts; grpc-opts.grpc-service-name; grpc-opts.grpc-user-agent; grpc-opts.ping-interval; grpc-opts.max-connections; grpc-opts.min-streams; grpc-opts.max-streams; ws-opts; ws-opts.path; ws-opts.headers; ws-opts.max-early-data; ws-opts.early-data-header-name; ws-opts.v2ray-http-upgrade; ws-opts.v2ray-http-upgrade-fast-open; mkcp-opts; mkcp-opts.mtu; mkcp-opts.tti; mkcp-opts.uplink-capacity; mkcp-opts.downlink-capacity; mkcp-opts.congestion; mkcp-opts.write-buffer; mkcp-opts.read-buffer; mkcp-opts.seed; mkcp-opts.header; mekya-opts; mekya-opts.url; mekya-opts.max-write-delay; mekya-opts.max-request-size; mekya-opts.polling-interval-initial; mekya-opts.h2-pool-size; mekya-opts.kcp; xhttp-opts; xhttp-opts.path; xhttp-opts.host; xhttp-opts.mode; xhttp-opts.headers; xhttp-opts.no-grpc-header; xhttp-opts.x-padding-bytes; xhttp-opts.x-padding-obfs-mode; xhttp-opts.x-padding-key; xhttp-opts.x-padding-header; xhttp-opts.x-padding-placement; xhttp-opts.x-padding-method; xhttp-opts.uplink-http-method; xhttp-opts.session-placement; xhttp-opts.session-key; xhttp-opts.session-table; xhttp-opts.session-length; xhttp-opts.seq-placement; xhttp-opts.seq-key; xhttp-opts.uplink-data-placement; xhttp-opts.uplink-data-key; xhttp-opts.uplink-chunk-size; xhttp-opts.sc-max-each-post-bytes; xhttp-opts.sc-min-posts-interval-ms; xhttp-opts.max-receive-buffer-per-stream; xhttp-opts.reuse-settings; xhttp-opts.reuse-settings.max-concurrency; xhttp-opts.reuse-settings.max-connections; xhttp-opts.reuse-settings.c-max-reuse-times; xhttp-opts.reuse-settings.h-max-request-times; xhttp-opts.reuse-settings.h-max-reusable-secs; xhttp-opts.reuse-settings.h-keep-alive-period; xhttp-opts.download-settings.

### proxies/trojan
[Official reference](https://wiki.metacubex.one/en/config/proxies/trojan/) · [Local guide](protocols.md)

Example field names: `alpn`, `client-fingerprint`, `enabled`, `fingerprint`, `jls-opts`, `method`, `name`, `name-cert-verify`, `network`, `password`, `port`, `proxies`, `public-key`, `reality-opts`, `restls-opts`, `server`, `shadow-tls-opts`, `short-id`, `skip-cert-verify`, `smux`, `sni`, `ss-opts`, `type`, `udp`, `username`, `version`, `version-hint`.
Sections: password; ss-opts; ss-opfs.enabled; ss-opfs.method; ss-opfs.password; network.

### proxies/trusttunnel
[Official reference](https://wiki.metacubex.one/en/config/proxies/trusttunnel/) · [Local guide](protocols.md)

Example field names: `alpn`, `bbr-profile`, `client-fingerprint`, `congestion-controller`, `health-check`, `max-connections`, `max-streams`, `min-streams`, `name`, `name-cert-verify`, `password`, `port`, `proxies`, `quic`, `server`, `skip-cert-verify`, `sni`, `type`, `udp`, `username`.
Sections: quic; congestion-controller; max-connections; min-streams; max-streams.

### proxies/tuic
[Official reference](https://wiki.metacubex.one/en/config/proxies/tuic/) · [Local guide](protocols.md)

Example field names: `alpn`, `bbr-profile`, `congestion-controller`, `disable-sni`, `fast-open`, `heartbeat-interval`, `ip`, `max-open-streams`, `max-udp-relay-packet-size`, `name`, `name-cert-verify`, `password`, `port`, `proxies`, `reduce-rtt`, `request-timeout`, `server`, `skip-cert-verify`, `sni`, `token`, `type`, `udp-relay-mode`, `uuid`.
Sections: token; uuid; password; ip; heartbeat-interval; disable-sni; reduce-rtt; request-timeout; udp-relay-mode; congestion-controller; max-udp-relay-packet-size; fast-open; max-open-streams.

### proxies/vless
[Official reference](https://wiki.metacubex.one/en/config/proxies/vless/) · [Local guide](protocols.md)

Example field names: `alpn`, `client-fingerprint`, `enabled`, `encryption`, `fingerprint`, `flow`, `jls-opts`, `name`, `name-cert-verify`, `network`, `packet-encoding`, `password`, `port`, `proxies`, `public-key`, `reality-opts`, `restls-opts`, `server`, `servername`, `shadow-tls-opts`, `short-id`, `skip-cert-verify`, `smux`, `tls`, `type`, `udp`, `username`, `uuid`, `version`, `version-hint`.
Sections: uuid; flow; packet-encoding; encryption; network.

### proxies/vmess
[Official reference](https://wiki.metacubex.one/en/config/proxies/vmess/) · [Local guide](protocols.md)

Example field names: `alpn`, `authenticated-length`, `cipher`, `client-fingerprint`, `enabled`, `fingerprint`, `global-padding`, `jls-opts`, `name`, `name-cert-verify`, `network`, `packet-encoding`, `password`, `port`, `primary-key`, `proxies`, `public-key`, `reality-opts`, `restls-opts`, `server`, `servername`, `shadow-tls-opts`, `short-id`, `skip-cert-verify`, `smux`, `tls`, `tlsmirror-opts`, `type`, `udp`, `username`, `uuid`, `version`, `version-hint`.
Sections: uuid; alterId; cipher; packet-encoding; global-padding; authenticated-length; network.

### proxies/wg
[Official reference](https://wiki.metacubex.one/en/config/proxies/wg/) · [Local guide](protocols.md)

Example field names: `allowed-ips`, `amnezia-wg-option`, `congestion-controller`, `content-padding-addition`, `dialer-proxy`, `disable-cookies`, `dns`, `h1`, `h2`, `h3`, `h4`, `header-protection-key`, `i1`, `i2`, `i3`, `i4`, `i5`, `ip`, `ip-stack`, `ipv6`, `itime`, `j1`, `j2`, `j3`, `jc`, `jmax`, `jmin`, `keepalive-timeout`, `max-handshake-attempts`, `mode`, `mtu`, `name`, `peers`, `persistent-keepalive`, `port`, `pre-shared-key`, `private-key`, `proxies`, `public-key`, `random-trailers`, `reject-after-time`, `rekey-after-time`, `rekey-timeout`, `remote-dns-resolve`, `reserved`, `s1`, `s2`, `s3`, `s4`, `server`, `type`, `udp`, `version`.
Sections: Simplified syntax; Full syntax; ip; ipv6; private-key; public-key; allowed-ips; pre-shared-key; reserved; persistent-keepalive; ip-stack; mtu; remote-dns-resolve; dns; Translating from a standard WireGuard configuration file.

### proxies/zerotier
[Official reference](https://wiki.metacubex.one/en/config/proxies/zerotier/) · [Local guide](protocols.md)

Example field names: `congestion-controller`, `dialer-proxy`, `dns`, `encrypted-hello`, `identity-secret`, `interface-name`, `ip-stack`, `ip-version`, `low-bandwidth`, `mode`, `mtu`, `name`, `network`, `orbit`, `physical-mtu`, `planet`, `primary-port`, `proxies`, `remote-dns-resolve`, `remote-trace-level`, `remote-trace-target`, `routing-mark`, `secondary-port`, `seed`, `state-dir`, `tcp-fallback-mode`, `tcp-fallback-relay`, `type`, `udp`, `world`.
Sections: network; state-dir; identity-secret; planet; mtu; physical-mtu; ip-stack; ip-stack.mode; ip-stack.congestion-controller; primary-port; secondary-port; tcp-fallback-mode; tcp-fallback-relay; remote-trace-target; remote-trace-level; low-bandwidth; encrypted-hello; orbit; orbit.world; orbit.seed; udp; remote-dns-resolve; dns; dialer-proxy; interface-name; routing-mark; ip-version.

### proxy-groups/built-in
[Official reference](https://wiki.metacubex.one/en/config/proxy-groups/built-in/) · [Local guide](providers-groups.md)

Sections: GLOBAL.

### proxy-groups/fallback
[Official reference](https://wiki.metacubex.one/en/config/proxy-groups/fallback/) · [Local guide](providers-groups.md)

Example field names: `interval`, `lazy`, `name`, `proxies`, `proxy-groups`, `type`, `url`.
Sections: Common Fields.

### proxy-groups
[Official reference](https://wiki.metacubex.one/en/config/proxy-groups/) · [Local guide](providers-groups.md)

Example field names: `default-selected`, `disable-udp`, `empty-fallback`, `exclude-filter`, `exclude-type`, `expected-status`, `filter`, `hidden`, `icon`, `include-all`, `include-all-providers`, `include-all-proxies`, `interface-name`, `interval`, `lazy`, `max-failed-times`, `name`, `proxies`, `proxy-groups`, `routing-mark`, `timeout`, `type`, `url`, `use`.
Sections: name; type; proxies; use; url; interval; lazy; default-selected; empty-fallback; timeout; max-failed-times; disable-udp; interface-name; routing-mark; include-all; include-all-proxies; include-all-providers; filter; exclude-filter; exclude-type; expected-status; syntax; hidden; icon.

### proxy-groups/load-balance
[Official reference](https://wiki.metacubex.one/en/config/proxy-groups/load-balance/) · [Local guide](providers-groups.md)

Example field names: `hash-key`, `interval`, `lazy`, `name`, `proxies`, `proxy-groups`, `strategy`, `type`, `url`.
Sections: Common Fields; strategy; hash-key.

### proxy-groups/relay
[Official reference](https://wiki.metacubex.one/en/config/proxy-groups/relay/) · [Local guide](providers-groups.md)

Example field names: `name`, `proxies`, `type`.
Sections: About UDP.

### proxy-groups/select
[Official reference](https://wiki.metacubex.one/en/config/proxy-groups/select/) · [Local guide](providers-groups.md)

Example field names: `default-selected`, `disable-udp`, `name`, `proxies`, `proxy-groups`, `type`.
Sections: Common Fields.

### proxy-groups/url-test
[Official reference](https://wiki.metacubex.one/en/config/proxy-groups/url-test/) · [Local guide](providers-groups.md)

Example field names: `interval`, `lazy`, `name`, `proxies`, `proxy-groups`, `tolerance`, `type`, `url`.
Sections: Common Fields; tolerance.

### proxy-providers/content
[Official reference](https://wiki.metacubex.one/en/config/proxy-providers/content/) · [Local guide](providers-groups.md)

Example field names: `cipher`, `name`, `password`, `port`, `proxies`, `server`, `ss`, `type`, `vmess`.

### proxy-providers
[Official reference](https://wiki.metacubex.one/en/config/proxy-providers/) · [Local guide](providers-groups.md)

Example field names: `additional-prefix`, `additional-suffix`, `age-secret-key`, `cipher`, `dialer-proxy`, `down`, `enable`, `exclude-filter`, `exclude-type`, `expected-status`, `filter`, `header`, `health-check`, `https`, `interface-name`, `interval`, `ip-version`, `lazy`, `mptcp`, `name`, `name-cert-verify`, `override`, `override-expr`, `password`, `path`, `pattern`, `payload`, `port`, `provider1`, `proxy`, `proxy-name`, `proxy-providers`, `routing-mark`, `server`, `size-limit`, `skip-cert-verify`, `target`, `tfo`, `timeout`, `type`, `udp`, `udp-over-tcp`, `up`, `url`.
Sections: name; type; url; path; interval; proxy; size-limit; age-secret-key; header; health-check; health-check.enable; health-check.url; health-check.interval; health-check.timeout; health-check.lazy; health-check.expected-status; override; override.additional-prefix; override.additional-suffix; override.proxy-name; override.Other Configurations; override.override-expr; filter; exclude-filter; exclude-type; payload.

### rule-providers/content
[Official reference](https://wiki.metacubex.one/en/config/rule-providers/content/) · [Local guide](rule-sets.md)

Example field names: `payload`.
Sections: classical; domain; ipcidr.

### rule-providers
[Official reference](https://wiki.metacubex.one/en/config/rule-providers/) · [Local guide](rule-sets.md)

Example field names: `behavior`, `format`, `google`, `header`, `interval`, `path`, `path-in-bundle`, `payload`, `proxy`, `rule-providers`, `size-limit`, `type`, `url`.
Sections: name; type; url; path; interval; proxy; behavior; format; path-in-bundle; size-limit; header; payload.

### rules
[Official reference](https://wiki.metacubex.one/en/config/rules/) · [Local guide](routing.md)

Example field names: `rules`.
Sections: Priority; DOMAIN; DOMAIN-SUFFIX; DOMAIN-KEYWORD; DOMAIN-WILDCARD; DOMAIN-REGEX; GEOSITE; IP-CIDR & IP-CIDR6; IP-SUFFIX; IP-ASN; GEOIP; SRC-GEOIP; SRC-IP-ASN; SRC-IP-CIDR; SRC-IP-SUFFIX; DST-PORT; SRC-PORT; IN-PORT; IN-TYPE; IN-USER; IN-NAME; REMATCH-NAME; PROCESS-PATH; PROCESS-PATH-WILDCARD; PROCESS-PATH-REGEX; PROCESS-NAME; PROCESS-NAME-WILDCARD; PROCESS-NAME-REGEX; UID; NETWORK; DSCP; RULE-SET; AND & OR & NOT; SUB-RULE; MATCH; Additional Parameters; no-resolve; src.

### sniff
[Official reference](https://wiki.metacubex.one/en/config/sniff/) · [Local guide](dns-routing.md)

Example field names: `enable`, `force-dns-mapping`, `force-domain`, `override-destination`, `parse-pure-ip`, `ports`, `skip-domain`, `skip-dst-address`, `skip-src-address`, `sniff`, `sniffer`.
Sections: enable; force-dns-mapping; parse-pure-ip; override-destination; sniff; force-domain; skip-domain; skip-src-address; skip-dst-address.

### tunnels
[Official reference](https://wiki.metacubex.one/en/config/tunnels/) · [Local guide](config-schema.md)

Example field names: `address`, `network`, `proxy`, `target`, `tunnels`.
Sections: Single Line; Multiple Lines; network; address; target; proxy.

### sub-rule
[Official reference](https://wiki.metacubex.one/en/config/sub-rule/) · [Local guide](routing.md)

Example field names: `rule1`, `sub-rule2`, `sub-rules`.

## Related official material

- [API](https://wiki.metacubex.one/en/api/) → [cookbook](cookbook.md).
- [YAML, wildcards, port ranges](https://wiki.metacubex.one/en/handbook/syntax/) → [schema](config-schema.md), [DNS](dns-routing.md), [routing](routing.md).
- [Fixed stable complete example](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/docs/config.yaml) and [outbound parser](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/adapter/parser.go): additional stable types such as `gost-relay` may exist without a dedicated wiki page.
- [Installation/CLI](https://wiki.metacubex.one/en/startup/) and [clients](https://wiki.metacubex.one/en/startup/client/client/) → [workflow](workflow.md), [network modes](network-modes.md).

Coverage means every configuration page is mapped to a local technical reference and upstream source. Runtime testing is deliberately narrower: bundled templates and specified regression cases. Rare protocols require the matching server and platform to verify connectivity.
