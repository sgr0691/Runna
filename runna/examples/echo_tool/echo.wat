(module
  (import "env" "memory" (memory 1))
  (import "env" "log" (func $log (param i32 i32)))
  
  ;; Memory layout:
  ;; 0-3: input length (little-endian 32-bit)
  ;; 4-(4+N): input bytes (UTF-8)
  ;; 65536-65539: output length (little-endian 32-bit)
  ;; 65540-(65540+M): output bytes (UTF-8)
  
  (func $run (export "run") (local $idx i32)
    ;; Get input length from memory offset 0
    i32.const 0
    i32.load
    ;; Store input length to output length position (echo)
    i32.const 65536
    i32.store
    
    ;; If input length is 0, we're done
    i32.const 0
    i32.load
    i32.eqz
    if
      ;; Return early for empty input
      return
    end
    
    ;; Copy input bytes to output
    ;; Input starts at offset 4, output starts at offset 65540
    ;; We'll use a simple approach: copy byte by byte
    i32.const 0        ;; index = 0
    local.set $idx
    
    loop               ;; loop label
      ;; Load input byte at offset 4 + index
      i32.const 4
      local.get $idx
      i32.add
      i32.load8_u
      ;; Store output byte at offset 65540 + index
      i32.const 65540
      local.get $idx
      i32.add
      i32.store8
      
      ;; Increment index
      local.get $idx
      i32.const 1
      i32.add
      local.set $idx
      
      ;; Continue if index < input length
      local.get $idx
      i32.const 0
      i32.load
      i32.lt_s
      br_if 0          ;; br_if to loop label
    end
  )
)