function divisaoLonga(A, B)
    local resto = 0
    for i = 1, #A do
        local digit = tonumber(string.sub(A, i, i))
        resto = (resto * 10 + digit) % B
    end
    return resto
end

local A = io.read()
local B = tonumber(io.read())

local resto = divisaoLonga(A, B)

print(resto)

--time limit exceeded
