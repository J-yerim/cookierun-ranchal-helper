;; 그림 비교에서 가장 오래 걸리는 두 계산. fast.js 가 불러 쓰고, 안 되는 브라우저에서는 rank.js, find.js 의 같은 계산을 쓴다.
;; 고친 뒤: npx -p wabt wat2wasm fast.wat -o fast.wasm
(module
  (memory (export "mem") 64)
  ;; A 그림(RGBA), W H 크기, at 점 좌표(int16 x,y), v 점 색(float 3개씩), n 점 개수, off 자리표를 적을 곳, sw sh 조각 크기,
  ;; x0..y1 훑을 범위, st 간격, q v의 제곱합, m0..m2 조각의 평균색. 0에 점수, 8과 12에 자리를 적는다
  (func (export "scan") (param $A i32) (param $W i32) (param $H i32) (param $at i32) (param $v i32) (param $n i32) (param $off i32)
    (param $sw i32) (param $sh i32) (param $x0 i32) (param $x1 i32) (param $y0 i32) (param $y1 i32) (param $st i32)
    (param $q f64) (param $m0 f64) (param $m1 f64) (param $m2 f64)
    (local $i i32) (local $x i32) (local $y i32) (local $b i32) (local $pv i32) (local $po i32) (local $end i32)
    (local $M v128) (local $B v128) (local $C v128) (local $p v128) (local $f v128)
    (local $n3 f64) (local $a f64) (local $vr f64) (local $c f64) (local $best f64) (local $r0 f64) (local $r1 f64) (local $r2 f64)
    (local.set $best (f64.const -1)) (i32.store (i32.const 8) (i32.const -99999)) (i32.store (i32.const 12) (i32.const -99999))
    (local.set $n3 (f64.convert_i32_s (i32.mul (local.get $n) (i32.const 3))))
    (block $d0 (loop $l0 (br_if $d0 (i32.ge_s (local.get $i) (local.get $n)))
      (i32.store (i32.add (local.get $off) (i32.shl (local.get $i) (i32.const 2)))
        (i32.shl (i32.add (i32.mul (i32.load16_s offset=2 (i32.add (local.get $at) (i32.shl (local.get $i) (i32.const 2)))) (local.get $W))
          (i32.load16_s (i32.add (local.get $at) (i32.shl (local.get $i) (i32.const 2))))) (i32.const 2)))
      (local.set $i (i32.add (local.get $i) (i32.const 1))) (br $l0)))
    (local.set $end (i32.add (local.get $off) (i32.shl (local.get $n) (i32.const 2))))
    (local.set $y (local.get $y0))
    (block $dy (loop $ly (br_if $dy (i32.gt_s (local.get $y) (local.get $y1)))
      (if (i32.and (i32.ge_s (local.get $y) (i32.const 0)) (i32.le_s (i32.add (local.get $y) (local.get $sh)) (local.get $H))) (then
      (local.set $x (local.get $x0))
      (block $dx (loop $lx (br_if $dx (i32.gt_s (local.get $x) (local.get $x1)))
        (if (i32.and (i32.ge_s (local.get $x) (i32.const 0)) (i32.le_s (i32.add (local.get $x) (local.get $sw)) (local.get $W))) (then
          (local.set $b (i32.add (local.get $A) (i32.shl (i32.add (i32.mul (local.get $y) (local.get $W)) (local.get $x)) (i32.const 2))))
          (local.set $M (v128.const i32x4 0 0 0 0)) (local.set $B (v128.const i32x4 0 0 0 0)) (local.set $C (v128.const i32x4 0 0 0 0))
          (local.set $pv (local.get $v)) (local.set $po (local.get $off))
          (loop $lp
            (local.set $p (i32x4.extend_low_i16x8_u (i16x8.extend_low_i8x16_u (v128.load32_zero (i32.add (local.get $b) (i32.load (local.get $po)))))))
            (local.set $M (i32x4.add (local.get $M) (local.get $p)))
            (local.set $B (i32x4.add (local.get $B) (i32x4.mul (local.get $p) (local.get $p))))
            (local.set $C (f32x4.add (local.get $C) (f32x4.mul (f32x4.convert_i32x4_s (local.get $p)) (v128.load align=4 (local.get $pv)))))
            (local.set $pv (i32.add (local.get $pv) (i32.const 12)))
            (br_if $lp (i32.lt_s (local.tee $po (i32.add (local.get $po) (i32.const 4))) (local.get $end))))
          (local.set $r0 (f64.convert_i32_s (i32x4.extract_lane 0 (local.get $M))))
          (local.set $r1 (f64.convert_i32_s (i32x4.extract_lane 1 (local.get $M))))
          (local.set $r2 (f64.convert_i32_s (i32x4.extract_lane 2 (local.get $M))))
          (local.set $a (f64.add (f64.add (local.get $r0) (local.get $r1)) (local.get $r2)))
          (local.set $vr (f64.sub (f64.add (f64.add (f64.convert_i32_u (i32x4.extract_lane 0 (local.get $B))) (f64.convert_i32_u (i32x4.extract_lane 1 (local.get $B)))) (f64.convert_i32_u (i32x4.extract_lane 2 (local.get $B))))
            (f64.div (f64.mul (local.get $a) (local.get $a)) (local.get $n3))))
          (if (f64.gt (local.get $vr) (f64.const 0)) (then
            (local.set $c (f64.sub
              (f64.div (f64.add (f64.add (f64.promote_f32 (f32x4.extract_lane 0 (local.get $C))) (f64.promote_f32 (f32x4.extract_lane 1 (local.get $C)))) (f64.promote_f32 (f32x4.extract_lane 2 (local.get $C))))
                (f64.sqrt (f64.mul (local.get $vr) (local.get $q))))
              (f64.div (f64.add (f64.add
                (f64.abs (f64.sub (f64.div (f64.mul (local.get $r0) (f64.const 3)) (local.get $n3)) (local.get $m0)))
                (f64.abs (f64.sub (f64.div (f64.mul (local.get $r1) (f64.const 3)) (local.get $n3)) (local.get $m1))))
                (f64.abs (f64.sub (f64.div (f64.mul (local.get $r2) (f64.const 3)) (local.get $n3)) (local.get $m2)))) (f64.const 765))))
            (if (f64.gt (local.get $c) (local.get $best)) (then (local.set $best (local.get $c)) (i32.store (i32.const 8) (local.get $x)) (i32.store (i32.const 12) (local.get $y))))))))
        (local.set $x (i32.add (local.get $x) (local.get $st))) (br $lx)))))
      (local.set $y (i32.add (local.get $y) (local.get $st))) (br $ly)))
    (f64.store (i32.const 0) (local.get $best)))
  ;; f 하나와 r에 늘어선 k개(각각 len 바이트)를 견줘 가장 작은 차이의 합
  (func (export "near") (param $f i32) (param $r i32) (param $k i32) (param $len i32) (result f64)
    (local $i i32) (local $S v128) (local $d f32) (local $b f32)
    (local.set $b (f32.const 1e9))
    (loop $lk
      (local.set $S (v128.const i32x4 0 0 0 0)) (local.set $i (i32.const 0))
      (loop $li
        (local.set $S (f32x4.add (local.get $S) (f32x4.abs (f32x4.sub (v128.load (i32.add (local.get $f) (local.get $i))) (v128.load (i32.add (local.get $r) (local.get $i)))))))
        (br_if $li (i32.lt_s (local.tee $i (i32.add (local.get $i) (i32.const 16))) (local.get $len))))
      (local.set $d (f32.add (f32.add (f32x4.extract_lane 0 (local.get $S)) (f32x4.extract_lane 1 (local.get $S))) (f32.add (f32x4.extract_lane 2 (local.get $S)) (f32x4.extract_lane 3 (local.get $S)))))
      (if (f32.lt (local.get $d) (local.get $b)) (then (local.set $b (local.get $d))))
      (local.set $r (i32.add (local.get $r) (local.get $len)))
      (br_if $lk (local.tee $k (i32.sub (local.get $k) (i32.const 1)))))
    (f64.promote_f32 (local.get $b))))
